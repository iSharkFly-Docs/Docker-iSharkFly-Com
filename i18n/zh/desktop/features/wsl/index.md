---
title: Windows 上的 Docker Desktop WSL 2 后端
description: 启用 Docker WSL 2 后端并使用最佳实践、GPU 支持等开始工作,这是一份全面的指南。
---

# Windows 上的 Docker Desktop WSL 2 后端

Windows Subsystem for Linux(WSL)2 是 Microsoft 构建的完整 Linux 内核,允许 Linux 发行版在无需管理虚拟机的情况下运行。Docker Desktop 在 WSL 2 上运行,用户可以利用 Linux 工作空间,避免同时维护 Linux 和 Windows 构建脚本。此外,WSL 2 还提供了文件系统共享的改进、更快的冷启动时间和动态资源分配。

由于 WSL 2 使用动态内存分配,Docker Desktop 仅请求它实际需要的 CPU 和内存 - 为系统的其余部分释放资源,同时仍然让内存密集型任务(例如多阶段镜像构建)以全速运行。

## 前提条件

在启用 Docker Desktop WSL 2 功能之前,请确保您:

- 至少使用 WSL 版本 2.1.5,但理想情况下使用最新版本的 WSL 以[避免 Docker Desktop 无法按预期工作](/desktop/features/wsl/best-practices)。
- 满足 Windows 版 Docker Desktop 的[系统要求](/desktop/setup/install/windows-install#system-requirements)。
- 在 Windows 上安装了 WSL 2 功能。有关详细说明,请参阅 [Microsoft 文档](https://docs.microsoft.com/en-us/windows/wsl/install-win10)。

> [!TIP]
>
> 考虑启用 WSL [autoMemoryReclaim](https://learn.microsoft.com/en-us/windows/wsl/wsl-config#experimental-settings) 设置,自 WSL 1.3.10 起可用(实验性)。
> 此设置允许 Windows 从 WSL 虚拟机回收未使用的内存,防止 Linux 内核的页面缓存在容器镜像构建完成后保留大量 RAM。结果是为主机上的其他应用程序提供更好的内存可用性。

## 启用 Docker Desktop WSL 2

在安装 Docker Desktop 之前,请卸载直接安装在 WSL Linux 发行版内的任何版本的 Docker Engine 或 Docker CLI。同时运行两者可能会导致冲突。

1. [安装 Windows 版 Docker Desktop](/desktop/setup/install/windows-install)。
2. 在安装过程中,Docker Desktop 可能会提示您启用 WSL 2。阅读屏幕上显示的信息并启用 WSL 2 功能以继续。
3. 从 **Windows 开始**菜单启动 Docker Desktop。
4. 导航到 **Settings**(设置)。
5. 从 **General**(常规)选项卡中,选择 **Use WSL 2 based engine**(使用基于 WSL 2 的引擎)。

    如果您在支持 WSL 2 的系统上安装了 Docker Desktop,则默认情况下此选项已启用,并且该设置不可见。
6. 选择 **Apply**(应用)。

现在可以使用 WSL 2 引擎从任何 Windows 终端使用 `docker` 命令。

> [!TIP]
>
> 默认情况下,Docker Desktop 将 WSL 2 引擎的数据存储在 `C:\Users\[USERNAME]\AppData\Local\Docker\wsl`。
> 如果要更改位置,请从 Docker 仪表板转到 `Settings -> Resources -> Advanced` 页面。
> 在[更改设置](/desktop/settings-and-maintenance/settings)中阅读有关此设置和其他 Windows 设置的更多信息

## 在 WSL 2 发行版中启用 Docker

WSL 2 允许多个 Linux 发行版在单个共享内核上并行运行。Docker Desktop 不需要安装特定的发行版,`docker` 命令可以在没有发行版的情况下从 Windows 工作。但是,为发行版启用 WSL 集成可让您直接从该发行版的终端访问 `docker` 命令 - 这对于 Linux 原生开发工作流程很有用。

> [!NOTE]
>
> 仅当 Docker Desktop 使用 WSL 2 引擎时,才提供完整的 WSL 集成。使用 Docker VMM 时,您的 WSL 2 发行版中仅提供 Docker CLI。有关更多信息,请参阅[使用 Docker VMM 从 WSL 发行版使用 Docker](#use-docker-from-wsl-distributions-with-docker-vmm)。

1. 确保发行版以 WSL 2 模式运行。WSL 可以在 v1 或 v2 模式下运行发行版。

    要检查 WSL 模式,请运行:

     ```console
     $ wsl.exe -l -v
     ```

    要将 Linux 发行版升级到 v2,请运行:

    ```console
    $ wsl.exe --set-version (distribution name) 2
    ```

    要将 v2 设置为未来安装的默认版本,请运行:

    ```console
    $ wsl.exe --set-default-version 2
    ```

2. 当 Docker Desktop 启动时,转到 **Settings** > **Resources** > **WSL Integration**。

    Docker-WSL 集成在默认 WSL 发行版上启用,该发行版是 [Ubuntu](https://learn.microsoft.com/en-us/windows/wsl/install)。要更改默认 WSL 发行版,请运行:
     ```console
    $ wsl.exe --set-default <distribution name>
    ```
   如果 **Resources**(资源)下没有 **WSL integrations**(WSL 集成),Docker 可能处于 Windows 容器模式。在任务栏中,选择 Docker 菜单,然后选择 **Switch to Linux containers**(切换到 Linux 容器)。

3. 选择 **Apply**(应用)。

## 使用 Docker VMM 从 WSL 发行版使用 Docker

当 Docker Desktop 使用 [Docker VMM](/desktop/features/vmm/) 时,您可以从 WSL 2 发行版使用 Docker CLI,但不能使用完整的 WSL 集成。`docker` 和 `docker compose` 无需任何设置即可工作,但发行版中没有 Docker 套接字,并且您只能绑定挂载存储在 Windows 驱动器上的文件。

在 WSL 2 发行版中,`docker` 和 `docker compose` 命令通过 WSL 互操作运行 Docker Desktop 附带的 Windows `docker.exe`。Docker Desktop 不会在您的发行版中安装任何内容。

### 要求

- Docker Desktop 使用 Docker VMM。
- 发行版以 WSL 2 模式运行。不支持 WSL 1 发行版。
- WSL 互操作已启用,并且发行版将 Windows `PATH` 添加到其自己的 `PATH`。WSL 默认情况下都执行这两项操作。

如果在安装 Docker Desktop 时 WSL 已经在运行,请运行 `wsl --shutdown`,以便您的发行版获取更新的 Windows `PATH`。

### 绑定挂载

您可以绑定挂载存储在 Windows 驱动器上的文件,使用发行版内的路径。例如,`/mnt/c/projects/app`。Docker Desktop 将路径转换为 Windows 路径 `C:\projects\app`。如果您使用 `/etc/wsl.conf` 的 `[automount]` 部分中的 `root` 设置更改了 Windows 驱动器的挂载位置,这也适用。第一次绑定挂载目录时,Docker Desktop 会询问您是否要共享它。

您不能绑定挂载存储在发行版内的文件,例如 `/home` 或 `/tmp` 下的路径。如果您尝试,命令将失败并显示如下错误:

```text
Mount denied: /home/user/app is inside the WSL distro "Ubuntu". With Docker VMM, only files on Windows drives (for example under /mnt/c) can be bind-mounted from WSL.
```

要使用绑定挂载,请将项目保留在 Windows 驱动器上。您仍然可以从发行版内的目录构建镜像,但 `docker.exe` 通过 WSL 文件共享读取构建上下文。这会更慢,并且文件权限可能与 Linux `docker` CLI 看到的不同。

### 限制

- 发行版内没有 Docker 套接字。直接连接到 Docker Engine API 的工具无法连接,例如 Docker SDK、Testcontainers 和 VS Code Dev Containers。您在发行版中安装的 Linux `docker` CLI 也无法连接。
- 使用 `kill` 或 `timeout` 停止 `docker run` 会停止 CLI,但容器会继续运行。请改用 `docker stop`。按 `Ctrl+C` 像往常一样工作。
- Docker Desktop 将这些环境变量从您的发行版传递到 `docker.exe`:`DOCKER_CONTEXT`、`DOCKER_BUILDKIT`、`DOCKER_DEFAULT_PLATFORM`、`BUILDKIT_PROGRESS`、`COMPOSE_PROJECT_NAME` 和 `COMPOSE_PROFILES`。它不传递 `DOCKER_HOST`、`DOCKER_CONFIG` 或 TLS 变量,因此 `docker.exe` 使用来自 Windows 的 Docker CLI 配置和上下文。

## Docker Desktop 中的 WSL 2 安全性

Docker Desktop 的 WSL 2 集成在 WSL 现有的安全模型内工作,不会引入超出标准 WSL 行为的安全风险。

Docker Desktop 在其自己的 `docker-desktop` WSL 发行版内运行,与其他发行版隔离,就像任何两个 WSL 发行版相互隔离一样。Docker Desktop 和其他发行版之间的交互仅在您为这些发行版明确启用 WSL 集成时发生。此功能允许从集成的发行版轻松访问 Docker CLI。

WSL 旨在帮助 Windows 和 Linux 环境之间的互操作性。其文件系统可以从 Windows 主机 `\\wsl$` 访问,这意味着 Windows 进程可以读取和修改 WSL 内的文件。这种行为并非特定于 Docker Desktop,而是 WSL 本身的核心方面。

对于需要更严格隔离的环境:

- 使用 Hyper-V 或 [Docker VMM](/desktop/features/vmm/) 而不是 WSL 2 运行 Docker Desktop,以完全避免共享内核模型。
- 启用[增强容器隔离](/desktop/enterprise/hardened-desktop/enhanced-container-isolation/)以在容器工作负载周围添加额外的保护层,无论后端如何。

## 其他资源

- [探索最佳实践](/desktop/features/wsl/best-practices)
- [了解如何使用 Docker 和 WSL 2 进行开发](/desktop/features/wsl/use-wsl)
- [了解 WSL 2 的 GPU 支持](/desktop/features/gpu)
- [WSL 上的自定义内核](/desktop/features/wsl/custom-kernels)
