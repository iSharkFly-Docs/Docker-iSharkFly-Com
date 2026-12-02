---
title: 从二进制文件安装 Docker Engine
description: 了解如何以二进制方式安装 Docker。这些说明最适合用于测试目的。
---

# 从二进制文件安装 Docker Engine

> [!IMPORTANT]
>
> 本页面包含有关如何使用二进制文件安装 Docker 的信息。这些说明主要适合测试目的。我们不建议在生产环境中使用二进制文件安装 Docker，因为它们没有自动安全更新。本页面描述的 Linux 二进制文件是静态链接的，这意味着构建时依赖项中的漏洞不会通过 Linux 发行版的安全更新自动修补。
>
> 与使用软件包管理器或通过 Docker Desktop 安装的 Docker 软件包相比，更新二进制文件也稍微复杂一些，因为每当有新版本的 Docker 发布时，都需要（手动）更新已安装的版本。
>
> 此外，静态二进制文件可能不包含动态软件包提供的所有功能。
>
> 在 Windows 和 Mac 上，我们建议您改为安装 [Docker Desktop](/desktop/)。对于 Linux，我们建议您遵循特定于您的发行版的说明。

如果您想尝试 Docker 或在测试环境中使用它，但您不在受支持的平台上，可以尝试从静态二进制文件安装。如果可能，您应该使用为您的操作系统构建的软件包，并使用操作系统的软件包管理系统来管理 Docker 的安装和升级。

Docker 守护进程二进制文件的静态二进制文件仅适用于 Linux（作为 `dockerd`）和 Windows（作为 `dockerd.exe`）。
Docker 客户端的静态二进制文件适用于 Linux、Windows 和 macOS（作为 `docker`）。

本主题讨论 Linux、Windows 和 macOS 的二进制安装：

- [在 Linux 上安装守护进程和客户端二进制文件](#install-daemon-and-client-binaries-on-linux)
- [在 macOS 上安装客户端二进制文件](#install-client-binaries-on-macos)
- [在 Windows 上安装服务器和客户端二进制文件](#install-server-and-client-binaries-on-windows)

## 在 Linux 上安装守护进程和客户端二进制文件

### 前置要求

在尝试从二进制文件安装 Docker 之前，请确保您的主机满足前置要求：

- 64 位安装
- Linux 内核版本 3.10 或更高。建议使用适合您平台的最新版本内核。
- `iptables` 版本 1.4 或更高
- `git` 版本 1.7 或更高
- 一个 `ps` 可执行文件，通常由 `procps` 或类似软件包提供。
- [XZ Utils](https://tukaani.org/xz/) 4.9 或更高
- 一个[正确挂载的](https://github.com/tianon/cgroupfs-mount/blob/master/cgroupfs-mount) `cgroupfs` 层次结构；单个包罗万象的 `cgroup` 挂载点是不够的。请参阅 Github 问题 [#2683](https://github.com/moby/moby/issues/2683)、[#3485](https://github.com/moby/moby/issues/3485)、[#4568](https://github.com/moby/moby/issues/4568)）。

#### 尽可能保护您的环境安全

##### 操作系统注意事项

如果可能，启用 SELinux 或 AppArmor。

如果您的 Linux 发行版支持这两者中的任何一个，建议使用 AppArmor 或 SELinux。这有助于提高安全性并阻止某些类型的漏洞利用。请查看您的 Linux 发行版文档，了解启用和配置 AppArmor 或 SELinux 的说明。

> **安全警告**
>
> 如果启用了任何一种安全机制，请不要禁用它作为使 Docker 或其容器运行的解决方法。相反，正确配置它以解决任何问题。

##### Docker 守护进程注意事项

- 如果可能，启用 `seccomp` 安全配置文件。请参阅[为 Docker 启用 `seccomp`](/engine/security/seccomp)。

- 如果可能，启用用户命名空间。请参阅[守护进程用户命名空间选项](/reference/cli/dockerd#daemon-user-namespace-options)。

### 安装静态二进制文件

1.  下载静态二进制归档文件。访问 [https://download.docker.com/linux/static/stable/](https://download.docker.com/linux/static/stable/)，选择您的硬件平台，并下载与您要安装的 Docker Engine 版本相关的 `.tgz` 文件。

2.  使用 `tar` 工具提取归档文件。将提取 `dockerd` 和 `docker` 二进制文件。

    ```console
    $ tar xzvf /path/to/<FILE>.tar.gz
    ```

3.  **可选**：将二进制文件移动到可执行路径上的目录，例如 `/usr/bin/`。如果跳过此步骤，在调用 `docker` 或 `dockerd` 命令时必须提供可执行文件的路径。

    ```console
    $ sudo cp docker/* /usr/bin/
    ```

4.  启动 Docker 守护进程：

    ```console
    $ sudo dockerd &
    ```

    如果您需要使用其他选项启动守护进程，请相应地修改上述命令，或创建并编辑文件 `/etc/docker/daemon.json` 以添加自定义配置选项。

5.  通过运行 `hello-world` 镜像验证 Docker 是否正确安装。

    ```console
    $ sudo docker run hello-world
    ```

    此命令下载测试镜像并在容器中运行它。当容器运行时，它会打印一条消息并退出。

您现在已成功安装并启动 Docker Engine。

> [!TIP]
> 
> 尝试在没有 root 权限的情况下运行时收到错误？
>
> `docker` 用户组存在但不包含任何用户，这就是为什么您需要使用 `sudo` 来运行 Docker 命令。继续阅读 [Linux 安装后配置](/engine/install/linux-postinstall)以允许非特权用户运行 Docker 命令以及其他可选的配置步骤。

## 在 macOS 上安装客户端二进制文件

> [!NOTE]
>
> 以下说明主要适合测试目的。macOS 二进制文件仅包含 Docker 客户端。它不包含运行容器所需的 `dockerd` 守护进程。因此，我们建议您改为安装 [Docker Desktop](/desktop/)。

Mac 的二进制文件也不包含：

- 运行时环境。您必须在虚拟机中或远程 Linux 机器上设置功能性引擎。
- Docker 组件，如 `buildx` 和 `docker compose`。

要安装客户端二进制文件，请执行以下步骤：

1.  下载静态二进制归档文件。访问 [https://download.docker.com/mac/static/stable/](https://download.docker.com/mac/static/stable/) 并选择 `x86_64`（适用于 Intel 芯片的 Mac）或 `aarch64`（适用于 Apple 芯片的 Mac），然后下载与您要安装的 Docker Engine 版本相关的 `.tgz` 文件。

2.  使用 `tar` 工具提取归档文件。将提取 `docker` 二进制文件。

    ```console
    $ tar xzvf /path/to/<FILE>.tar.gz
    ```

3.  清除扩展属性以允许其运行。

    ```console
    $ sudo xattr -rc docker
    ```

    现在，当您运行以下命令时，您可以看到 Docker CLI 使用说明：

    ```console
    $ docker/docker
    ```

4.  **可选**：将二进制文件移动到可执行路径上的目录，例如 `/usr/local/bin/`。如果跳过此步骤，在调用 `docker` 或 `dockerd` 命令时必须提供可执行文件的路径。

    ```console
    $ sudo cp docker/docker /usr/local/bin/
    ```

5.  通过运行 `hello-world` 镜像验证 Docker 是否正确安装。`<hostname>` 的值是运行 Docker 守护进程并且客户端可访问的主机名或 IP 地址。

    ```console
    $ sudo docker -H <hostname> run hello-world
    ```

    此命令下载测试镜像并在容器中运行它。当容器运行时，它会打印一条消息并退出。

## 在 Windows 上安装服务器和客户端二进制文件

> [!NOTE]
>
> 以下部分描述了如何在 Windows Server 上安装 Docker 守护进程，这使您只能运行 Windows 容器。在 Windows Server 上安装 Docker 守护进程时，守护进程不包含 Docker 组件，如 `buildx` 和 `compose`。如果您运行的是 Windows 10 或 11，我们建议您改为安装 [Docker Desktop](/desktop/)。

Windows 上的二进制软件包包括 `dockerd.exe` 和 `docker.exe`。在 Windows 上，这些二进制文件仅提供运行本机 Windows 容器的能力（而不是 Linux 容器）。

要安装服务器和客户端二进制文件，请执行以下步骤：

1. 下载静态二进制归档文件。访问 [https://download.docker.com/win/static/stable/x86_64](https://download.docker.com/win/static/stable/x86_64) 并从列表中选择最新版本。

2. 运行以下 PowerShell 命令以安装并将归档文件提取到您的程序文件：

    ```powershell
    PS C:\> Expand-Archive /path/to/<FILE>.zip -DestinationPath $Env:ProgramFiles
    ```

3. 注册服务并启动 Docker Engine：

    ```powershell
    PS C:\> &$Env:ProgramFiles\Docker\dockerd --register-service
    PS C:\> Start-Service docker
    ```

4.  通过运行 `hello-world` 镜像验证 Docker 是否正确安装。

    ```powershell
    PS C:\> &$Env:ProgramFiles\Docker\docker run hello-world:nanoserver
    ```

    此命令下载测试镜像并在容器中运行它。当容器运行时，它会打印一条消息并退出。

## 升级静态二进制文件

要升级手动安装的 Docker Engine，首先停止本地运行的任何 `dockerd` 或 `dockerd.exe` 进程，然后按照常规安装步骤在现有版本之上安装新版本。

## 下一步

- 继续阅读 [Linux 安装后步骤](/engine/install/linux-postinstall)。
