---
title: 启动守护进程
description: 手动启动 Docker 守护进程
---

# 启动守护进程

本页面展示如何启动守护进程，可以手动启动或使用操作系统实用程序。

## 使用操作系统实用程序启动守护进程

在典型安装中，Docker 守护进程由系统实用程序启动，而不是由用户手动启动。
这使得在机器重启时更容易自动启动 Docker。

启动 Docker 的命令取决于你的操作系统。请查看[安装 Docker](/engine/install/) 下的正确页面。

### 使用 systemd 启动

在某些操作系统（如 Ubuntu 和 Debian）上，Docker 守护进程服务会自动启动。
使用以下命令手动启动它：

```console
$ sudo systemctl start docker
```

如果你想让 Docker 在启动时启动，请参见
[配置 Docker 在启动时启动](/engine/install/linux-postinstall#configure-docker-to-start-on-boot-with-systemd)。

## 手动启动守护进程

如果你不想使用系统实用程序来管理 Docker 守护进程，或者只是想测试一下，
你可以使用 `dockerd` 命令手动运行它。根据你的操作系统配置，你可能需要使用 `sudo`。

当你以这种方式启动 Docker 时，它在前台运行并将其日志直接发送到你的终端。

```console
$ dockerd

INFO[0000] +job init_networkdriver()
INFO[0000] +job serveapi(unix:///var/run/docker.sock)
INFO[0000] Listening for HTTP on unix (/var/run/docker.sock)
```

要在手动启动 Docker 时停止它，在你的终端中发出 `Ctrl+C`。
