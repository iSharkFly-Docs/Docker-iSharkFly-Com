---
title: 在 Linux 上安装 Docker Desktop
description: 使用我们的分步安装指南轻松在 Linux 上安装 Docker，涵盖系统要求、支持的平台以及下一步操作。
---

# 在 Linux 上安装 Docker Desktop

> **Docker Desktop 条款**
>
> 在大型企业（超过 250 名员工或年收入超过 1000 万美元）中商业使用 Docker Desktop 需要[付费订阅](https://www.docker.com/pricing?ref=Docs&refAction=DocsDesktopLinuxInstall)。

本页包含有关 Docker Desktop for Linux 的一般系统要求、支持的平台以及安装说明的信息。

> [!IMPORTANT]
>
> Linux 上的 Docker Desktop 运行一个虚拟机（VM），它在启动时创建并使用自定义 docker 上下文 `desktop-linux`。
>
> 这意味着在 Linux Docker 引擎上部署的镜像和容器（在安装之前）在 Docker Desktop for Linux 中不可用。

<details class="details custom-block">
<summary>Docker Desktop 与 Docker Engine: 有什么区别？</summary>

> [!IMPORTANT]
>
> 对于在大型企业（超过 250 名员工或年收入超过 1000 万美元）中通过 Docker Desktop 获得的 Docker Engine 的商业使用，需要[付费订阅](https://www.docker.com/pricing?ref=Docs&refAction=DocsDesktopLinuxInstall)。

Docker Desktop for Linux 提供了一个用户友好的图形界面，简化了容器和服务的管理。它包括 Docker Engine，因为这是支持 Docker 容器的核心技术。Docker Desktop for Linux 还附带了额外的功能，如 Docker Scout 和 Docker Extensions。

### 安装 Docker Desktop 和 Docker Engine

Docker Desktop for Linux 和 Docker Engine 可以在同一台机器上并排安装。Docker Desktop for Linux 在 VM 内的隔离存储位置中存储容器和镜像，并提供控制以限制[其资源](/desktop/settings-and-maintenance/settings#resources)。使用专用存储位置进行 Docker Desktop 可防止它干扰同一台机器上的 Docker Engine 安装。

虽然可以同时运行 Docker Desktop 和 Docker Engine，但在某些情况下同时运行两者可能会导致问题。例如，当为容器映射网络端口（`-p` / `--publish`）时，Docker Desktop 和 Docker Engine 都可能尝试在你的机器上保留相同的端口，这可能导致冲突（"端口已在使用"）。

我们通常建议在使用 Docker Desktop 时停止 Docker Engine，以防止 Docker Engine 消耗资源并防止如上所述的冲突。

使用以下命令停止 Docker Engine 服务:

```console
$ sudo systemctl stop docker docker.socket containerd
```

根据你的安装，Docker Engine 可能配置为在你的机器启动时作为系统服务自动启动。使用以下命令禁用 Docker Engine 服务，并防止它自动启动:

```console
$ sudo systemctl disable docker docker.socket containerd
```

### 在 Docker Desktop 和 Docker Engine 之间切换

Docker CLI 可用于与多个 Docker 引擎交互。例如，你可以使用相同的 Docker CLI 来控制本地 Docker Engine 和控制在云中运行的远程 Docker Engine 实例。[Docker Contexts](/engine/manage-resources/contexts) 允许你在 Docker 引擎实例之间切换。

在安装 Docker Desktop 时，会创建一个专用的 "desktop-linux" 上下文以与 Docker Desktop 交互。在启动时，Docker Desktop 会自动将其自己的上下文（`desktop-linux`）设置为当前上下文。这意味着后续的 Docker CLI 命令以 Docker Desktop 为目标。在关闭时，Docker Desktop 会将当前上下文重置为 `default` 上下文。

使用 `docker context ls` 命令查看你的机器上有哪些上下文可用。当前上下文用星号（`*`）表示。

```console
$ docker context ls
NAME            DESCRIPTION                               DOCKER ENDPOINT                                  ...
default *       Current DOCKER_HOST based configuration   unix:///var/run/docker.sock                      ...
desktop-linux                                             unix:///home/<user>/.docker/desktop/docker.sock  ...
```

如果你在同一台机器上同时安装了 Docker Desktop 和 Docker Engine，则可以运行 `docker context use` 命令在 Docker Desktop 和 Docker Engine 上下文之间切换。例如，使用 "default" 上下文与 Docker Engine 交互:

```console
$ docker context use default
default
Current context is now "default"
```

并使用 `desktop-linux` 上下文与 Docker Desktop 交互:

```console
$ docker context use desktop-linux
desktop-linux
Current context is now "desktop-linux"
```

有关更多详细信息，请参阅 [Docker Context 文档](/engine/manage-resources/contexts)。

</details>

## 支持的平台

Docker 为以下 Linux 发行版和架构提供 `.deb` 和 `.rpm` 包:

| 平台                                   | x86_64 / amd64 |
| :----------------------------------------- | :------------: |
| [Ubuntu](/desktop/setup/install/linux/ubuntu)                        |       ✅       |
| [Debian](/desktop/setup/install/linux/debian)                        |       ✅       |
| [Red Hat Enterprise Linux (RHEL)](/desktop/setup/install/linux/rhel) |       ✅       |
| [Fedora](/desktop/setup/install/linux/fedora)                        |       ✅       |

为基于 [Arch](/desktop/setup/install/linux/archlinux) 的发行版提供了实验性包。Docker 尚未测试或验证安装。

Docker 支持 Docker Desktop 在上述发行版的当前和以前的 LTS 版本上，以及最新版本。

## 一般系统要求

要成功安装 Docker Desktop，你的 Linux 主机必须满足以下一般要求:

- 64 位内核和 CPU 支持虚拟化。
- KVM 虚拟化支持。按照 [KVM 虚拟化支持说明](#kvm-virtualization-support)检查 KVM 内核模块是否已启用以及如何提供对 KVM 设备的访问。
- QEMU 必须是 5.2 或更高版本。我们建议升级到最新版本。
- systemd 初始化系统。
- 支持 GNOME、KDE 或 MATE 桌面环境，但其他环境可能也可以工作。
  - 对于许多 Linux 发行版，GNOME 环境不支持托盘图标。要添加对托盘图标的支持，你需要安装 GNOME 扩展。例如，[AppIndicator](https://extensions.gnome.org/extension/615/appindicator-support/)。
- 至少 4 GB 内存。
- 启用在用户命名空间中配置 ID 映射，请参阅[文件共享](/desktop/troubleshoot-and-support/faqs/linuxfaqs#how-do-i-enable-file-sharing)。请注意，对于 Docker Desktop 版本 4.35 及更高版本，不再需要这样做。
- [初始化 `pass`](#signing-in-with-docker-desktop-for-linux) 以进行凭据管理。

Docker Desktop for Linux 运行虚拟机（VM）。有关原因的更多信息，请参阅[为什么 Docker Desktop for Linux 运行 VM](/desktop/troubleshoot-and-support/faqs/linuxfaqs#why-does-docker-desktop-for-linux-run-a-vm)。

> [!NOTE]
>
> Docker 不支持在嵌套虚拟化场景中运行 Docker Desktop for Linux。我们建议你在支持的发行版上本地运行 Docker Desktop for Linux。

> [!NOTE]
>
> 在 Docker Desktop 4.98 及更高版本中，你可以使用 Docker VMM 而不是 QEMU。要切换，请在 **Settings** > **General** > **Virtual Machine Manager** 下选择 **Docker VMM**。Docker VMM 与 QEMU 具有相同的 KVM 要求。有关更多信息，请参阅[虚拟机管理器](/desktop/features/vmm/)。

### KVM 虚拟化支持

Docker Desktop 运行需要 [KVM 支持](https://www.linux-kvm.org)的 VM。

如果主机具有虚拟化支持，`kvm` 模块应自动加载。要手动加载模块，请运行:

```console
$ modprobe kvm
```

根据主机的处理器，必须加载相应的模块:

```console
$ modprobe kvm_intel  # Intel 处理器

$ modprobe kvm_amd    # AMD 处理器
```

如果上述命令失败，你可以通过运行以下命令查看诊断信息:

```console
$ kvm-ok
```

要检查 KVM 模块是否已启用，请运行:

```console
$ lsmod | grep kvm
kvm_amd               167936  0
ccp                   126976  1 kvm_amd
kvm                  1089536  1 kvm_amd
irqbypass              16384  1 kvm
```

#### 设置 KVM 设备用户权限

要检查 `/dev/kvm` 的所有权，请运行:

```console
$ ls -al /dev/kvm
```

将你的用户添加到 kvm 组以访问 kvm 设备:

```console
$ sudo usermod -aG kvm $USER
```

注销并重新登录，以便重新评估你的组成员资格。

## 使用 Docker Desktop for Linux 登录

Docker Desktop for Linux 依赖 [`pass`](https://www.passwordstore.org/) 在 GPG 加密的文件中存储凭据。在使用你的 [Docker ID](/accounts/individual/create-account) 登录 Docker Desktop 之前，你必须初始化 `pass`。如果未配置 `pass`，Docker Desktop 会显示警告。

1. 生成 GPG 密钥。你可以使用 gpg 密钥初始化 pass。要生成 gpg 密钥，请运行:

   ```console
   $ gpg --generate-key
   ``` 
2. 出现提示时输入你的姓名和电子邮件。

   确认后，GPG 会创建一个密钥对。查找包含你的 GPG ID 的 `pub` 行，例如:

   ```text
   ...
   pubrsa3072 2022-03-31 [SC] [expires: 2024-03-30]
    3ABCD1234EF56G78
   uid          Molly <molly@example.com>
   ```
3. 复制 GPG ID 并使用它来初始化 `pass`。例如

   ```console
   $ pass init 3ABCD1234EF56G78
   ``` 

   你应该看到类似以下的输出:

   ```text
   mkdir: created directory '/home/molly/.password-store/'
   Password store initialized for <generated_gpg-id_public_key>
   ```

初始化 `pass` 后，你可以登录并拉取你的私有镜像。当 Docker CLI 或 Docker Desktop 使用凭据时，可能会弹出用户提示，要求输入你在 GPG 密钥生成期间设置的密码。

```console
$ docker pull molly/privateimage
Using default tag: latest
latest: Pulling from molly/privateimage
3b9cc81c3203: Pull complete 
Digest: sha256:3c6b73ce467f04d4897d7a7439782721fd28ec9bf62ea2ad9e81a5fb7fb3ff96
Status: Downloaded newer image for molly/privateimage:latest
docker.io/molly/privateimage:latest
```

## 将 Docker SDK 与 Docker Desktop 一起使用

Docker Desktop for Linux 使用每用户套接字而不是系统范围的 `/var/run/docker.sock`。直接连接到 Docker 守护程序的 Docker SDK 和工具需要设置 `DOCKER_HOST` 环境变量以连接到 Docker Desktop。有关配置详细信息，请参阅[如何将 Docker SDK 与 Docker Desktop for Linux 一起使用？](/desktop/troubleshoot-and-support/faqs/linuxfaqs#how-do-i-use-docker-sdks-with-docker-desktop-for-linux)。

## 下一步

- 为你的特定 Linux 发行版安装 Docker Desktop for Linux:
  - [在 Ubuntu 上安装](/desktop/setup/install/linux/ubuntu)
  - [在 Debian 上安装](/desktop/setup/install/linux/debian)
  - [在 Red Hat Enterprise Linux (RHEL) 上安装](/desktop/setup/install/linux/rhel)
  - [在 Fedora 上安装](/desktop/setup/install/linux/fedora)
  - [在 Arch 上安装](/desktop/setup/install/linux/archlinux)
