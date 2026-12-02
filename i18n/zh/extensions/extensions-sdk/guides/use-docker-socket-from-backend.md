---
title: 从扩展后端使用 Docker socket
description: Docker 扩展元数据
---

# 从扩展后端使用 Docker socket

扩展可以使用 SDK 直接从前端调用 Docker 命令。

在某些情况下，从后端与 Docker Engine 交互也很有用。

扩展后端容器可以挂载 Docker socket 并使用它从扩展后端逻辑与 Docker Engine 交互。了解更多关于 [Docker Engine socket](/reference/cli/dockerd#examples) 的信息。

但是，当从位于 Desktop 虚拟机中的扩展容器挂载 Docker socket 时，你想要从 VM 内部挂载 Docker socket，而不是从主机文件系统挂载 `/var/run/docker.sock`（使用来自主机的 Docker socket 可能会导致容器中的权限问题）。

为了做到这一点，你可以使用 `/var/run/docker.sock.raw`。Docker Desktop 挂载位于 Desktop VM 中的 socket，而不是来自主机的。

```yaml
services:
  myExtension:
    image: ${DESKTOP_PLUGIN_IMAGE}
    volumes:
      - /var/run/docker.sock.raw:/var/run/docker.sock
```
