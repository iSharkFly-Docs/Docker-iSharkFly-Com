---
title: docker compose run
description: 在服务上运行一次性命令
---

# docker compose run

**描述：** 在服务上运行一次性命令

**用法：** `docker compose run [OPTIONS] SERVICE [COMMAND] [ARGS...]`

## 描述

针对服务运行一次性命令。

以下命令启动 `web` 服务并运行 `bash` 作为其命令：

```console
$ docker compose run web bash
```

您与 run 一起使用的命令会在新容器中启动，这些容器具有由该服务配置定义的配置，
包括卷、链接和其他详细信息。但是，有两个重要的区别：

首先，`run` 传递的命令会覆盖服务配置中定义的命令。例如，如果
`web` 服务配置以 `bash` 启动，那么 `docker compose run web python app.py` 会用
`python app.py` 覆盖它。

第二个区别是 `docker compose run` 命令不会创建服务配置中指定的任何端口。
这可以防止与已打开端口的端口冲突。如果您确实希望创建服务的端口并映射到主机，
请指定 `--service-ports`

```console
$ docker compose run --service-ports web python manage.py shell
```

或者，可以使用 `--publish` 或 `-p` 选项指定手动端口映射，就像使用 docker run 时一样：

```console
$ docker compose run --publish 8080:80 -p 2022:22 -p 127.0.0.1:2021:21 web python manage.py shell
```

如果您启动配置了链接的服务，run 命令首先检查链接的服务是否正在运行，
如果已停止则启动该服务。一旦所有链接的服务都在运行，run 就会执行您传递给它的命令。
例如，您可以运行：

```console
$ docker compose run db psql -h db -U docker
```

这将为链接的 `db` 容器打开一个交互式 PostgreSQL shell。

如果您不希望 run 命令启动链接的容器，请使用 `--no-deps` 标志：

```console
$ docker compose run --no-deps web python manage.py shell
```

如果您想在运行后删除容器，同时覆盖容器的重启策略，请使用 `--rm` 标志：

```console
$ docker compose run --rm web python manage.py db upgrade
```

这会运行数据库升级脚本，并在运行完成时删除容器，即使在服务配置中指定了重启策略。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--build` |  | 在启动容器之前构建镜像 |
| `--cap-add` |  | 添加 Linux 权能 |
| `--cap-drop` |  | 删除 Linux 权能 |
| `-d`, `--detach` |  | 在后台运行容器并打印容器 ID |
| `--entrypoint` |  | 覆盖镜像的入口点 |
| `-e`, `--env` |  | 设置环境变量 |
| `--env-from-file` |  | 从文件设置环境变量 |
| `-i`, `--interactive` | `true` | 即使未附加也保持 STDIN 打开 |
| `-l`, `--label` |  | 添加或覆盖标签 |
| `--name` |  | 为容器分配名称 |
| `--no-deps` |  | 不启动链接的服务 |
| `--no-recreate` |  | 如果依赖容器已经存在，不要重新创建它们，即使它们的配置发生了分歧 |
| `-T`, `--no-tty` | `true` | 禁用伪 TTY 分配（默认：自动检测） |
| `-p`, `--publish` |  | 将容器的端口发布到主机 |
| `--pull` | `policy` | 在运行前拉取镜像（"always"\|"missing"\|"never"） |
| `-q`, `--quiet` |  | 不向 STDOUT 打印任何内容 |
| `--quiet-build` |  | 抑制构建过程的进度输出 |
| `--quiet-pull` |  | 拉取时不打印进度信息 |
| `--remove-orphans` |  | 删除 Compose 文件中未定义的服务的容器 |
| `--rm` |  | 退出时自动删除容器 |
| `-P`, `--service-ports` |  | 启用所有服务端口并映射到主机 |
| `--use-aliases` |  | 在容器连接到的网络中使用服务的网络 useAliases |
| `-u`, `--user` |  | 以指定的用户名或 uid 运行 |
| `-v`, `--volume` |  | 绑定挂载卷 |
| `-w`, `--workdir` |  | 容器内的工作目录 |
