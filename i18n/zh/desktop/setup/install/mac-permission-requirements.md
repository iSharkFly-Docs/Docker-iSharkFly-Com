---
title: 了解 Docker Desktop on Mac 的权限要求
description: 了解 Docker Desktop for Mac 的权限要求以及版本之间的差异
---

# 了解 Docker Desktop on Mac 的权限要求

本页包含有关在 Mac 上运行和安装 Docker Desktop 的权限要求的信息。

它还澄清了以 `root` 身份运行容器与在主机上拥有 `root` 访问权限之间的区别。

Mac 上的 Docker Desktop 在设计时考虑了安全性。仅在绝对必要时才需要管理员权限。

## 权限要求

Docker Desktop for Mac 以非特权用户身份运行。但是，Docker Desktop 需要某些功能来执行一组有限的特权配置，例如:
 - [安装符号链接](#installing-symlinks)在 `/usr/local/bin` 中。
 - [确保定义了 `localhost` 和 `kubernetes.docker.internal`](#ensuring-localhost-and-kubernetesdockerinternal-are-defined)在 `/etc/hosts` 中。一些旧的 macOS 安装在 `/etc/hosts` 中没有 `localhost`，这会导致 Docker 失败。定义 DNS 名称 `kubernetes.docker.internal` 允许 Docker 与容器共享 Kubernetes 上下文。
  - [绑定特权端口](#binding-privileged-ports)小于 1024 的端口。尽管特权端口（端口低于 1024）通常不用作安全边界，但操作系统仍然阻止非特权进程绑定到它们，这会破坏像 `docker run -p 127.0.0.1:80:80 docker/getting-started` 这样的命令。（适用于版本 4.88 及更早版本）。
  - 安全缓存注册表访问管理策略，该策略对开发人员是只读的。（适用于版本 4.88 及更早版本）。

在需要时，通过 **Settings** 中的 **Advanced** 页面授予特权访问。在版本 4.88 及更早版本中，这是在安装期间授予的。

从 **Advanced** 页面，你可以启用:
- Docker CLI 工具在系统或用户目录中的位置
- 默认 Docker 套接字

如果你在安全要求较高的环境中工作，例如禁止本地管理访问的地方，那么你可以将这些设置保留为默认值以避免授予特权访问。

根据你配置的高级设置，你必须输入密码进行确认。

### 安装符号链接

默认情况下，Docker 二进制文件安装在 `/Applications/Docker.app/Contents/Resources/bin` 中。默认情况下，Docker Desktop 在 `$HOME/.docker/bin` 中为二进制文件创建符号链接，该目录会自动添加到终端的 `PATH`。

你可以从 **Settings** 中的 **Advanced** 页面将符号链接位置更改为 `/usr/local/bin`。如果非特权用户无法写入 `/usr/local/bin`，Docker Desktop 需要授权以在那里创建 Docker 二进制文件的符号链接之前确认此选择。

你还可以从 **Settings** 中的 **Advanced** 页面选择启用 `/var/run/docker.sock` 符号链接的安装。创建此符号链接可确保依赖默认 Docker 套接字路径的各种 Docker 客户端无需额外更改即可工作。

由于 `/var/run` 作为 tmpfs 挂载，其内容在重新启动时会被删除，包括 Docker 套接字的符号链接。为了确保 Docker 套接字在重新启动后存在，Docker Desktop 设置了一个 `launchd` 启动任务，通过运行 `ln -s -f /Users/<user>/.docker/run/docker.sock /var/run/docker.sock` 来创建符号链接。这确保了你不会在每次启动时都被提示创建符号链接。如果你不启用此选项，则不会创建符号链接和启动任务，你可能需要在正在使用的客户端中显式设置 `DOCKER_HOST` 环境变量为 `/Users/<user>/.docker/run/docker.sock`。Docker CLI 依赖当前上下文来检索套接字路径，当前上下文在 Docker Desktop 启动时设置为 `desktop-linux`。

### 确保定义了 `localhost` 和 `kubernetes.docker.internal`

你有责任确保 localhost 解析为 `127.0.0.1`，如果使用 Kubernetes，则 `kubernetes.docker.internal` 解析为 `127.0.0.1`。

### 绑定特权端口

你可以选择在安装期间（版本 4.88.0 及更早版本）或安装后从 **Settings** 中的 **Advanced** 页面启用特权端口映射。Docker Desktop 需要授权以确认此选择。

在版本 4.97 及更高版本中，Docker Desktop 直接绑定特权端口，不需要授权。默认情况下，特权端口仅可通过回环地址访问，例如 `127.0.0.1`。在特定的非回环 IP 地址上发布特权端口，例如 `-p 192.168.1.10:80:80`，会失败并显示错误。

要将特权端口公开给本地网络上的其他机器，请转到 **Settings** > **Advanced** 并选择 **Allow privileged port forwarding to external machines**。

## 本地网络权限

为了让容器访问本地网络上的设备，Docker Desktop 需要 macOS **Local Network** 权限。你可以在 **System Settings** > **Privacy & Security** > **Local Network** 中检查它。请参阅[容器无法访问我本地网络上的设备](/desktop/troubleshoot-and-support/troubleshoot/topics#containers-cant-reach-devices-on-my-local-network)。

## 从命令行安装

在[安装命令](/desktop/setup/install/mac-install#install-from-the-command-line)上使用 `--user` 标志在安装期间应用特权配置。在这种情况下，你在 Docker Desktop 首次运行时不会被提示授予 root 权限。具体来说，`--user` 标志:
- 卸载之前的 `com.docker.vmnetd`（如果存在）
- 设置符号链接
- 确保 `localhost` 解析为 `127.0.0.1`

此方法的限制是 Docker Desktop 只能由每台机器的一个用户帐户运行，即在 `–user` 标志中指定的用户帐户。

## 特权助手（版本 4.88 及更早版本）

在需要特权助手的有限情况下，例如绑定特权端口或缓存注册表访问管理策略，特权助手由 `launchd` 启动并在后台运行，除非如前所述在运行时禁用它。Docker Desktop 后端通过 Unix 域套接字 `/var/run/com.docker.vmnetd.sock` 与特权助手通信。它执行的功能包括:
- 绑定小于 1024 的特权端口。
- 安全缓存注册表访问管理策略，该策略对开发人员是只读的。
- 卸载特权助手。

特权助手进程的删除与删除 `launchd` 进程的方式相同。

```console
$ ps aux | grep vmnetd
root             28739   0.0  0.0 34859128    228   ??  Ss    6:03PM   0:00.06 /Library/PrivilegedHelperTools/com.docker.vmnetd
user             32222   0.0  0.0 34122828    808 s000  R+   12:55PM   0:00.00 grep vmnetd

$ sudo launchctl unload -w /Library/LaunchDaemons/com.docker.vmnetd.plist
Password:

$ ps aux | grep vmnetd
user             32242   0.0  0.0 34122828    716 s000  R+   12:55PM   0:00.00 grep vmnetd

$ rm /Library/LaunchDaemons/com.docker.vmnetd.plist

$ rm /Library/PrivilegedHelperTools/com.docker.vmnetd
```

## 后端助手套接字

Docker Desktop 后端进程（`com.docker.backend`）使用内部助手套接字（`~/Library/Containers/com.docker.docker/Data/forkexecd.sock`）来分叉和执行助手进程，作为运行 Docker Desktop 的一部分。

此套接字不以 `root` 身份运行，也不授予提升的权限。它由运行 Docker Desktop 的同一 macOS 用户拥有，并且只有该用户可以访问，并且包含在 Docker Desktop 的应用程序容器中。

## 容器在 Linux VM 中以 root 身份运行

使用 Docker Desktop，Docker 守护程序和容器在 Docker 管理的轻量级 Linux VM 中运行。这意味着，尽管容器默认以 `root` 身份运行，但这不会授予对 Mac 主机的 `root` 访问权限。Linux VM 充当安全边界并限制可以从主机访问的资源。从主机绑定挂载到 Docker 容器中的任何目录仍然保留其原始权限。

## 增强容器隔离

此外，Docker Desktop 支持[增强容器隔离模式](/desktop/enterprise/hardened-desktop/enhanced-container-isolation/)（ECI），仅适用于 Business 客户，可在不影响开发人员工作流程的情况下进一步保护容器。

ECI 自动在 Linux 用户命名空间内运行所有容器，这样容器中的 root 就会映射到 Docker Desktop VM 内的非特权用户。ECI 使用这种和其他高级技术在 Docker Desktop Linux VM 中进一步保护容器，使它们与 Docker 守护程序和 VM 内运行的其他服务进一步隔离。
