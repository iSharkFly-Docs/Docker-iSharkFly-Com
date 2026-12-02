---
title: 技巧
description: Rootless 模式的技巧
---

# 技巧

## 高级用法

### 守护进程

<Tabs :tabs="[{label:'使用 systemd（强烈推荐）',value:'With systemd (Highly recommended)'},{label:'不使用 systemd',value:'Without systemd'}]">

<TabItem value="With systemd (Highly recommended)">

systemd 单元文件安装为 `~/.config/systemd/user/docker.service`。

使用 `systemctl --user` 管理守护进程的生命周期：

```console
$ systemctl --user start docker
```

要在系统启动时启动守护进程，请启用 systemd 服务和 lingering：

```console
$ systemctl --user enable docker
$ sudo loginctl enable-linger $(whoami)
```

不支持将 Rootless Docker 作为系统级服务启动（`/etc/systemd/system/docker.service`），即使使用 `User=` 指令也不行。

</TabItem>

<TabItem value="Without systemd">

要直接运行守护进程而不使用 systemd，您需要运行 `dockerd-rootless.sh` 而不是 `dockerd`。

必须设置以下环境变量：
- `$HOME`：家目录
- `$XDG_RUNTIME_DIR`：一个临时目录，只能由预期用户访问，例如 `~/.docker/run`。
  该目录应在每次主机关闭时删除。
  该目录可以在 tmpfs 上，但不应在 `/tmp` 下。
  将此目录放在 `/tmp` 下可能容易受到 TOCTOU 攻击。

</TabItem>

</Tabs>

关于目录路径，需要注意的是：

- 套接字路径默认设置为 `$XDG_RUNTIME_DIR/docker.sock`。
  `$XDG_RUNTIME_DIR` 通常设置为 `/run/user/$UID`。
- 数据目录默认设置为 `~/.local/share/docker`。
  数据目录不应在 NFS 上。
- 守护进程配置目录默认设置为 `~/.config/docker`。
  此目录与客户端使用的 `~/.docker` 不同。

### 客户端

从 Docker Engine v23.0 开始，`dockerd-rootless-setuptool.sh install` 会自动配置 `docker` CLI 使用 `rootless` 上下文。

在 Docker Engine v23.0 之前，用户必须明确指定套接字路径或 CLI 上下文。

使用 `$DOCKER_HOST` 指定套接字路径：

```console
$ export DOCKER_HOST=unix://$XDG_RUNTIME_DIR/docker.sock
$ docker run -d -p 8080:80 nginx
```

使用 `docker context` 指定 CLI 上下文：

```console
$ docker context use rootless
rootless
Current context is now "rootless"
$ docker run -d -p 8080:80 nginx
```

## 最佳实践

### Rootless Docker in Docker

要在"有 root 权限的" Docker 内运行 Rootless Docker，请使用 `docker:<version>-dind-rootless` 镜像而不是 `docker:<version>-dind`。

```console
$ docker run -d --name dind-rootless --privileged docker:25.0-dind-rootless
```

`docker:<version>-dind-rootless` 镜像以非 root 用户（UID 1000）运行。
但是，需要 `--privileged` 来禁用 seccomp、AppArmor 和挂载掩码。

### 通过 TCP 公开 Docker API 套接字

要通过 TCP 公开 Docker API 套接字，您需要使用 `DOCKERD_ROOTLESS_ROOTLESSKIT_FLAGS="-p 0.0.0.0:2376:2376/tcp"` 启动 `dockerd-rootless.sh`。

```console
$ DOCKERD_ROOTLESS_ROOTLESSKIT_FLAGS="-p 0.0.0.0:2376:2376/tcp" \
  dockerd-rootless.sh \
  -H tcp://0.0.0.0:2376 \
  --tlsverify --tlscacert=ca.pem --tlscert=cert.pem --tlskey=key.pem
```

### 通过 SSH 公开 Docker API 套接字

要通过 SSH 公开 Docker API 套接字，您需要确保在远程主机上设置了 `$DOCKER_HOST`。

```console
$ ssh -l <REMOTEUSER> <REMOTEHOST> 'echo $DOCKER_HOST'
unix:///run/user/1001/docker.sock
$ docker -H ssh://<REMOTEUSER>@<REMOTEHOST> run ...
```

### 路由 ping 数据包

在某些发行版上，`ping` 默认不起作用。

将 `net.ipv4.ping_group_range = 0   2147483647` 添加到 `/etc/sysctl.conf`（或 `/etc/sysctl.d`）并运行 `sudo sysctl --system` 以允许使用 `ping`。

### 公开特权端口

要公开特权端口（< 1024），请在 `rootlesskit` 二进制文件上设置 `CAP_NET_BIND_SERVICE` 并重启守护进程。

```console
$ sudo setcap cap_net_bind_service=ep $(which rootlesskit)
$ systemctl --user restart docker
```

或将 `net.ipv4.ip_unprivileged_port_start=0` 添加到 `/etc/sysctl.conf`（或 `/etc/sysctl.d`）并运行 `sudo sysctl --system`。

### 限制资源

仅在使用 cgroup v2 和 systemd 运行时，才支持使用与 cgroup 相关的 `docker run` 标志（如 `--cpus`、`--memory`、`--pids-limit`）来限制资源。
请参阅[更改 cgroup 版本](/engine/containers/runmetrics)以启用 cgroup v2。

如果 `docker info` 显示 `Cgroup Driver` 为 `none`，则不满足条件。
当不满足这些条件时，rootless 模式会忽略与 cgroup 相关的 `docker run` 标志。
请参阅[在没有 cgroup 的情况下限制资源](#limiting-resources-without-cgroup)以了解解决方法。

如果 `docker info` 显示 `Cgroup Driver` 为 `systemd`，则满足条件。
但是，通常默认情况下只有 `memory` 和 `pids` 控制器委托给非 root 用户。

```console
$ cat /sys/fs/cgroup/user.slice/user-$(id -u).slice/user@$(id -u).service/cgroup.controllers
memory pids
```

要允许委托所有控制器，请更改 systemd 配置：

```console
$ sudo mkdir -p /etc/systemd/system/user@.service.d
```

创建 `/etc/systemd/system/user@.service.d/delegate.conf`：

```ini
[Service]
Delegate=cpu cpuset io memory pids
```

然后重新加载 systemd：

```console
$ sudo systemctl daemon-reload
```

> [!NOTE]
>
> 委托 `cpuset` 需要 systemd 244 或更高版本。

#### 在没有 cgroup 的情况下限制资源

即使 cgroup 不可用，您仍然可以使用传统的 `ulimit` 和 [`cpulimit`](https://github.com/opsengine/cpulimit)，尽管它们在进程粒度而不是容器粒度上工作，并且可以被容器进程任意禁用。

例如：

- 要将 CPU 使用率限制为 0.5 个核心（类似于 `docker run --cpus 0.5`）：
  `docker run <IMAGE> cpulimit --limit=50 --include-children <COMMAND>`
- 要将最大 VSZ 限制为 64MiB（类似于 `docker run --memory 64m`）：
  `docker run <IMAGE> sh -c "ulimit -v 65536; <COMMAND>"`

- 要将命名空间 UID 2000 的最大进程数限制为 100
  （类似于 `docker run --pids-limit=100`）：
  `docker run --user 2000 --ulimit nproc=100 <IMAGE> <COMMAND>`
