---
title: 在容器中运行多个进程
description: 了解如何在单个容器中运行多个进程
---

# 在容器中运行多个进程

容器的主运行进程是 `Dockerfile` 末尾的 `ENTRYPOINT` 和/或 `CMD`。最佳实践是通过为每个服务使用一个容器来分离关注点。该服务可能会派生多个进程(例如,Apache Web 服务器启动多个工作进程)。可以有多个进程,但为了充分利用 Docker 的优势,应避免一个容器负责应用程序的多个方面。您可以使用用户定义的网络和共享卷连接多个容器。

容器的主进程负责管理它启动的所有进程。在某些情况下,主进程设计不当,在容器退出时无法优雅地"回收"(停止)子进程。如果您的进程属于此类别,可以在运行容器时使用 `--init` 选项。`--init` 标志会将一个微小的 init 进程插入容器作为主进程,并在容器退出时处理所有进程的回收。以这种方式处理此类进程优于使用完整的 init 进程(如 `sysvinit` 或 `systemd`)来处理容器内的进程生命周期。

如果您需要在容器内运行多个服务,可以通过几种不同的方式实现。

## 使用包装脚本

将所有命令放在包装脚本中,包含测试和调试信息。将包装脚本作为您的 `CMD` 运行。以下是一个简单示例。首先是包装脚本:

```bash
#!/bin/bash

# 启动第一个进程
./my_first_process &

# 启动第二个进程
./my_second_process &

# 等待任何进程退出
wait -n

# 以首先退出的进程的状态退出
exit $?
```

接下来是 Dockerfile:

```dockerfile
# syntax=docker/dockerfile:1
FROM ubuntu:latest
COPY --chmod=755 my_first_process my_first_process
COPY --chmod=755 my_second_process my_second_process
COPY --chmod=755 my_wrapper_script.sh my_wrapper_script.sh
CMD ./my_wrapper_script.sh
```

这些示例使用 `COPY --chmod=755` 来确保包装脚本及其调用的程序是可执行的,无论它们在构建上下文中的权限如何。

## 使用 Bash 作业控制

如果您有一个需要首先启动并保持运行的主进程,但暂时需要运行一些其他进程(可能与主进程交互),那么可以使用 bash 的作业控制。首先是包装脚本:

```bash
#!/bin/bash

# 启用 bash 的作业控制
set -m

# 启动主进程并将其放到后台
./my_main_process &

# 启动辅助进程
./my_helper_process

# my_helper_process 可能需要知道如何等待
# 主进程启动,然后再执行其工作并返回


# 现在我们将主进程带回前台
# 并保持在那里
fg %1
```

```dockerfile
# syntax=docker/dockerfile:1
FROM ubuntu:latest
COPY --chmod=755 my_main_process my_main_process
COPY --chmod=755 my_helper_process my_helper_process
COPY --chmod=755 my_wrapper_script.sh my_wrapper_script.sh
CMD ./my_wrapper_script.sh
```

## 使用进程管理器

使用像 `supervisord` 这样的进程管理器。这比其他选项更复杂,因为它要求您将 `supervisord` 及其配置打包到镜像中(或将镜像基于包含 `supervisord` 的镜像),以及它管理的不同应用程序。然后启动 `supervisord`,它会为您管理进程。

以下 Dockerfile 示例展示了这种方法。该示例假设这些文件存在于构建上下文的根目录:

- `supervisord.conf`
- `my_first_process`
- `my_second_process`

```dockerfile
# syntax=docker/dockerfile:1
FROM ubuntu:latest
RUN apt-get update && apt-get install -y supervisor
RUN mkdir -p /var/log/supervisor
COPY supervisord.conf /etc/supervisor/conf.d/supervisord.conf
COPY my_first_process my_first_process
COPY my_second_process my_second_process
CMD ["/usr/bin/supervisord"]
```

如果您想确保两个进程都将其 `stdout` 和 `stderr` 输出到容器日志,可以在 `supervisord.conf` 文件中添加以下内容:

```ini
[supervisord]
nodaemon=true
logfile=/dev/null
logfile_maxbytes=0

[program:app]
stdout_logfile=/dev/fd/1
stdout_logfile_maxbytes=0
redirect_stderr=true
```
