---
title: Docker 守护进程配置概述
description: 配置 Docker 守护进程
---

# Docker 守护进程配置概述

本页面向你展示如何自定义 Docker 守护进程 `dockerd`。

> [!NOTE]
>
> 本页面适用于手动安装 Docker Engine 的用户。如果你使用的是 Docker Desktop，
> 请参考[设置页面](/desktop/settings-and-maintenance/settings#docker-engine)。

## 配置 Docker 守护进程

有两种方式配置 Docker 守护进程：

- 使用 JSON 配置文件。这是首选选项，因为它将所有配置保存在一个地方。
- 在启动 `dockerd` 时使用标志。

你可以同时使用这两个选项，只要不在标志和 JSON 文件中同时指定相同的选项。
如果发生这种情况，Docker 守护进程将不会启动并打印错误消息。

### 配置文件

下表显示了根据你的系统和守护进程运行方式，Docker 守护进程期望找到配置文件的默认位置。

| 操作系统和配置          | 文件位置                                   |
| ----------------------- | ----------------------------------------- |
| Linux，常规设置         | `/etc/docker/daemon.json`                 |
| Linux，rootless 模式    | `~/.config/docker/daemon.json`            |
| Windows                 | `C:\ProgramData\docker\config\daemon.json`|

对于 rootless 模式，守护进程遵循 `XDG_CONFIG_HOME` 变量。如果设置了该变量，
预期的文件位置是 `$XDG_CONFIG_HOME/docker/daemon.json`。

你也可以在启动时使用 `dockerd --config-file` 标志显式指定配置文件的位置。

在 [dockerd 参考文档](/reference/cli/dockerd#daemon-configuration-file)中了解可用的配置选项

### 使用标志配置

你也可以手动启动 Docker 守护进程并使用标志进行配置。
这对于排查问题很有用。

以下是如何手动启动 Docker 守护进程的示例，使用与之前 JSON 配置中显示的相同配置：

```console
$ dockerd --debug \
  --tls=true \
  --tlscert=/var/docker/server.pem \
  --tlskey=/var/docker/serverkey.pem \
  --host tcp://192.168.59.3:2376
```

#### 在 Windows 上监听 Unix 套接字

从 Docker Engine 29.5 开始，你可以在 Windows 上配置 `dockerd` 监听 Unix 套接字。
此设置是可选的。默认的 Windows 端点仍然是 `npipe` 命名管道。

从提升的 PowerShell 会话运行 `dockerd`：

```powershell
PS C:\> dockerd -H unix://C:/Users/<USER>/docker.sock --group docker-users
```

将 `<USER>` 替换为你的 Windows 用户配置文件目录的名称。
如果不使用 `--group`，只有 Administrators 组的成员和 `SYSTEM` 账户可以访问套接字。
使用逗号分隔的列表来授予多个用户或组访问权限。

在使用 `--group` 授予访问权限时使用用户配置文件中的路径。
直接在 `C:\` 下创建的套接字可能继承高完整性级别，从而阻止配置的用户和组的访问。

配置 Docker 客户端使用相同的套接字：

```powershell
PS C:\> docker -H unix://C:/Users/<USER>/docker.sock info
```

在 [dockerd 参考文档](/reference/cli/dockerd)中了解可用的配置选项，
或通过运行以下命令：

```console
$ dockerd --help
```

## 守护进程数据目录

Docker 守护进程将所有数据持久化在单个目录中。这会跟踪与 Docker 相关的所有内容，
包括容器、镜像、卷、服务定义和密钥。

默认情况下，守护进程将数据存储在：

- Linux 上的 `/var/lib/docker`
- Windows 上的 `C:\ProgramData\docker`

当使用 [containerd 镜像存储](/engine/storage/containerd)（Docker Engine 29.0 及更高版本全新安装的默认选项）时，
镜像内容和容器快照存储在 `/var/lib/containerd` 中。其他守护进程数据（卷、配置）仍保留在 `/var/lib/docker` 中。

当使用[经典存储驱动程序](/engine/storage/drivers/)（如 `overlay2`，升级安装的默认选项）时，
所有数据都存储在 `/var/lib/docker` 中。

### 配置数据目录位置

你可以使用 `data-root` 配置选项配置 Docker 守护进程使用不同的存储目录。

```json
{
  "data-root": "/mnt/docker-data"
}
```

当使用 containerd 镜像存储时，`data-root` 选项不会影响存储在 `/var/lib/containerd` 中的镜像和容器数据。
要更改 containerd 快照器的存储位置，请使用系统 containerd 配置文件：

```toml [/etc/containerd/config.toml]
version = 2
root = "/mnt/containerd-data"
```

确保为每个守护进程使用专用目录。如果两个守护进程共享同一个目录，例如 NFS 共享，
你会遇到难以排查的错误。

## 后续步骤

许多特定的配置选项在 Docker 文档中都有讨论。接下来可以去的一些地方包括：

- [自动启动容器](/engine/containers/start-containers-automatically)
- [在 Docker 守护进程中运行 containerd](/engine/daemon/embedded-containerd)
- [限制容器的资源](/engine/containers/resource_constraints)
- [配置存储驱动程序](/engine/storage/drivers/select-storage-driver)
- [容器安全](/engine/security/)
- [配置 Docker 守护进程使用代理](/engine/daemon/proxy)
