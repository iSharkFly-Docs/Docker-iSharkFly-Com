---
title: 在 Raspberry Pi OS（32 位 / armhf）上安装 Docker Engine
description: 了解如何在 32 位 Raspberry Pi OS 系统上安装 Docker Engine。这些说明涵盖了不同的安装方法、如何卸载以及后续步骤。请注意，Docker Engine v29 及更高版本将弃用 32 位支持。
outline:
  - 2
  - 4
---

# 在 Raspberry Pi OS（32 位 / armhf）上安装 Docker Engine

> [!WARNING]
>
> **Raspberry Pi OS 32 位（armhf）弃用通知**
>
> Docker Engine v28 将是支持 Raspberry Pi OS 32 位（armhf）的最后一个主要版本。
> 从 Docker Engine v29 开始，新的主要版本将不再为 Raspberry Pi OS 32 位（armhf）提供软件包。
>
> **迁移选项**
> - **64 位 ARM：** 安装 Debian `arm64` 软件包（完全支持）。请参阅 [Debian 安装说明](/engine/install/debian)。
> - **32 位 ARM（v7）：** 安装 Debian `armhf` 软件包（针对 ARMv7 CPU）。
>
> **注意：** 基于 ARMv6 架构的旧设备不再受官方软件包支持，包括：
> - Raspberry Pi 1（型号 A/B/A+/B+）
> - Raspberry Pi Zero 和 Zero W

要在 Raspberry Pi OS 上开始使用 Docker Engine，请确保您[满足先决条件](#prerequisites)，然后按照[安装步骤](#installation-methods)进行操作。

> [!IMPORTANT]
>
> 本安装说明针对 32 位（armhf）版本的 Raspberry Pi OS。如果您使用的是 64 位（arm64）版本，请按照 [Debian](/engine/install/debian) 的说明进行操作。

## 先决条件

### 防火墙限制

> [!WARNING]
>
> 在安装 Docker 之前，请确保您考虑以下安全影响和防火墙不兼容性。

- 如果您使用 ufw 或 firewalld 管理防火墙设置，请注意，当您使用 Docker 暴露容器端口时，这些端口会绕过您的防火墙规则。有关更多信息，请参阅 [Docker 和 ufw](/engine/network/packet-filtering-firewalls#docker-and-ufw)。
- Docker 仅与 `iptables-nft` 和 `iptables-legacy` 兼容。在安装了 Docker 的系统上，不支持使用 `nft` 创建的防火墙规则。请确保您使用的任何防火墙规则集都是使用 `iptables` 或 `ip6tables` 创建的，并且将它们添加到 `DOCKER-USER` 链中，请参阅[数据包过滤和防火墙](/engine/network/packet-filtering-firewalls)。

### 操作系统要求

要安装 Docker Engine，您需要以下操作系统版本之一：

- 32 位 Raspberry Pi OS Bookworm 12（stable）
- 32 位 Raspberry Pi OS Bullseye 11（oldstable）

> [!WARNING]
>
> Docker Engine v28 是支持 Raspberry Pi OS 32 位（armhf）的最后一个主要版本。从 v29 开始，将不再为 32 位 Raspberry Pi OS 提供新软件包。
>
> 迁移选项：
> - 64 位 ARM：使用 Debian `arm64` 软件包；请参阅 [Debian 安装说明](/engine/install/debian)。
> - 32 位 ARM（v7）：使用 Debian `armhf` 软件包（针对 ARMv7 CPU）。
>
> 注意：官方软件包不支持基于 ARMv6 的设备（Raspberry Pi 1 型号和 Raspberry Pi Zero/Zero W）。

### 卸载旧版本

在安装 Docker Engine 之前，您需要卸载任何冲突的软件包。

您的 Linux 发行版可能提供非官方的 Docker 软件包，这些软件包可能与 Docker 提供的官方软件包冲突。在安装官方版本的 Docker Engine 之前，您必须卸载这些软件包。

需要卸载的非官方软件包包括：

- `docker.io`
- `docker-compose`
- `docker-doc`
- `podman-docker`

此外，Docker Engine 依赖于 `containerd` 和 `runc`。Docker Engine 将这些依赖项打包为一个捆绑包：`containerd.io`。如果您之前安装了 `containerd` 或 `runc`，请卸载它们，以避免与 Docker Engine 捆绑的版本发生冲突。

运行以下命令卸载所有冲突的软件包：

```console
$ for pkg in docker.io docker-doc docker-compose podman-docker containerd runc; do sudo apt-get remove $pkg; done
```

`apt-get` 可能会报告您没有安装这些软件包。

存储在 `/var/lib/docker/` 中的镜像、容器、卷和网络在您卸载 Docker 时不会自动删除。如果您想从全新安装开始，并希望清理任何现有数据，请阅读[卸载 Docker Engine](#uninstall-docker-engine) 部分。

## 安装方法

您可以根据需要以不同的方式安装 Docker Engine：

- Docker Engine 与 [Docker Desktop for Linux](/desktop/setup/install/linux/) 捆绑在一起。这是最简单、最快速的入门方式。

- 从 [Docker 的 `apt` 仓库](#install-using-the-repository)设置并安装 Docker Engine。

- [手动安装](#install-from-a-package)并手动管理升级。

- 使用[便捷脚本](#install-using-the-convenience-script)。仅建议用于测试和开发环境。

Apache License, Version 2.0。完整许可证请参阅 [LICENSE](https://github.com/moby/moby/blob/master/LICENSE)。

### 使用 `apt` 仓库安装 {#install-using-the-repository}

在首次在新主机上安装 Docker Engine 之前，您需要设置 Docker `apt` 仓库。之后，您可以从仓库安装和更新 Docker。

1. 设置 Docker 的 `apt` 仓库。

   ```bash
   # 添加 Docker 的官方 GPG 密钥：
   sudo apt-get update
   sudo apt-get install ca-certificates curl
   sudo install -m 0755 -d /etc/apt/keyrings
   sudo curl -fsSL https://download.docker.com/linux/raspbian/gpg -o /etc/apt/keyrings/docker.asc
   sudo chmod a+r /etc/apt/keyrings/docker.asc

   # 将仓库添加到 Apt 源：
   echo \
     "deb [arch=$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/docker.asc] https://download.docker.com/linux/raspbian \
     $(. /etc/os-release && echo "$VERSION_CODENAME") stable" | \
     sudo tee /etc/apt/sources.list.d/docker.list > /dev/null
   sudo apt-get update
   ```

2. 安装 Docker 软件包。

   <Tabs :tabs="[{label:'最新版本',value:'Latest'},{label:'特定版本',value:'Specific version'}]">

   <TabItem value="Latest">

   要安装最新版本，请运行：

   ```console
   $ sudo apt-get install docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin
   ```

   </TabItem>

   <TabItem value="Specific version">

   要安装特定版本的 Docker Engine，首先列出仓库中的可用版本：

   ```console
   # 列出可用版本：
   $ apt-cache madison docker-ce | awk '{ print $3 }'

   5:29.10.1-1~raspbian.12~bookworm
   5:29.10.0-1~raspbian.12~bookworm
   ...
   ```

   选择所需版本并安装：

   ```console
   $ VERSION_STRING=5:29.10.1-1~raspbian.12~bookworm
   $ sudo apt-get install docker-ce=$VERSION_STRING docker-ce-cli=$VERSION_STRING containerd.io docker-buildx-plugin docker-compose-plugin
   ```

   </TabItem>

   </Tabs>

    > [!NOTE]
    >
    > 安装后，验证 Docker 是否正在运行：
    >
    > ```console
    > $ sudo systemctl status docker
    > ```
    >
    > 如果 Docker 未运行，请手动启动它：
    >
    > ```console
    > $ sudo systemctl start docker
    > ```

3. 通过运行 `hello-world` 镜像来验证安装是否成功：

   ```console
   $ sudo docker run hello-world
   ```

   此命令会下载一个测试镜像并在容器中运行它。当容器运行时，它会打印一条确认消息并退出。

您现在已成功安装并启动 Docker Engine。

> [!TIP]
> 
> 尝试在没有 root 权限的情况下运行时收到错误？
>
> `docker` 用户组存在但不包含任何用户，这就是为什么您需要使用 `sudo` 来运行 Docker 命令。继续阅读 [Linux 安装后步骤](/engine/install/linux-postinstall) 以允许非特权用户运行 Docker 命令以及其他可选配置步骤。

#### 升级 Docker Engine

要升级 Docker Engine，请按照[安装说明](#install-using-the-repository)的第 2 步进行操作，选择您要安装的新版本。

### 从软件包安装

如果您无法使用 Docker 的 `apt` 仓库安装 Docker Engine，可以为您的发行版下载 `deb` 文件并手动安装它。每次要升级 Docker Engine 时，都需要下载一个新文件。

<!-- markdownlint-disable-next-line -->
1. 访问 [`https://download.docker.com/linux/raspbian/dists/`](https://download.docker.com/linux/raspbian/dists/)。

2. 在列表中选择您的 Raspberry Pi OS 版本。

3. 转到 `pool/stable/` 并选择适用的架构（`amd64`、`armhf`、`arm64` 或 `s390x`）。

4. 为 Docker Engine、CLI、containerd 和 Docker Compose 软件包下载以下 `deb` 文件：

   - `containerd.io_<version>_<arch>.deb`
   - `docker-ce_<version>_<arch>.deb`
   - `docker-ce-cli_<version>_<arch>.deb`
   - `docker-buildx-plugin_<version>_<arch>.deb`
   - `docker-compose-plugin_<version>_<arch>.deb`

5. 安装 `.deb` 软件包。将以下示例中的路径更新为您下载 Docker 软件包的位置。

   ```console
   $ sudo dpkg -i ./containerd.io_<version>_<arch>.deb \
     ./docker-ce_<version>_<arch>.deb \
     ./docker-ce-cli_<version>_<arch>.deb \
     ./docker-buildx-plugin_<version>_<arch>.deb \
     ./docker-compose-plugin_<version>_<arch>.deb
   ```

    > [!NOTE]
    >
    > 安装后，验证 Docker 是否正在运行：
    >
    > ```console
    > $ sudo systemctl status docker
    > ```
    >
    > 如果 Docker 未运行，请手动启动它：
    >
    > ```console
    > $ sudo systemctl start docker
    > ```

6. 通过运行 `hello-world` 镜像来验证安装是否成功：

   ```console
   $ sudo docker run hello-world
   ```

   此命令会下载一个测试镜像并在容器中运行它。当容器运行时，它会打印一条确认消息并退出。

您现在已成功安装并启动 Docker Engine。

> [!TIP]
> 
> 尝试在没有 root 权限的情况下运行时收到错误？
>
> `docker` 用户组存在但不包含任何用户，这就是为什么您需要使用 `sudo` 来运行 Docker 命令。继续阅读 [Linux 安装后步骤](/engine/install/linux-postinstall) 以允许非特权用户运行 Docker 命令以及其他可选配置步骤。

#### 升级 Docker Engine

要升级 Docker Engine，请下载较新的软件包文件并重复[安装过程](#install-from-a-package)，指向新文件。

### 使用便捷脚本安装

Docker 在 [https://get.docker.com/](https://get.docker.com/) 提供了一个便捷脚本，用于以非交互方式将 Docker 安装到开发环境中。不建议在生产环境中使用便捷脚本，但它对于创建根据您的需求定制的配置脚本很有用。另请参阅[使用仓库安装](#install-using-the-repository)步骤，了解使用软件包仓库进行安装的步骤。该脚本的源代码是开源的，您可以在 [GitHub 上的 `docker-install` 仓库](https://github.com/docker/docker-install)中找到它。

<!-- prettier-ignore -->
在本地运行从互联网下载的脚本之前，请始终检查它们。
在安装之前，请熟悉便捷脚本的潜在风险和限制：

- 该脚本需要 `root` 或 `sudo` 权限才能运行。
- 该脚本会尝试检测您的 Linux 发行版和版本，并为您配置包管理系统。
- 该脚本不允许您自定义大多数安装参数。
- 该脚本会在不征求确认的情况下安装依赖项和建议。这可能会安装大量软件包，具体取决于主机的当前配置。
- 默认情况下，该脚本会安装 Docker、containerd 和 runc 的最新稳定版本。使用此脚本配置机器时，这可能会导致 Docker 的意外主要版本升级。在部署到生产系统之前，始终在测试环境中测试升级。
- 该脚本不是为升级现有的 Docker 安装而设计的。使用该脚本更新现有安装时，依赖项可能不会更新到预期版本，从而导致版本过时。

> [!TIP]
>
> 在运行之前预览脚本步骤。您可以使用 `--dry-run` 选项运行脚本，以了解脚本在调用时将运行哪些步骤：
>
> ```console
> $ curl -fsSL https://get.docker.com -o get-docker.sh
> $ sudo sh ./get-docker.sh --dry-run
> ```

此示例从 [https://get.docker.com/](https://get.docker.com/) 下载脚本并运行它以在 Linux 上安装 Docker 的最新稳定版本：

```console
$ curl -fsSL https://get.docker.com -o get-docker.sh
$ sudo sh get-docker.sh
Executing docker install script, commit: 7cae5f8b0decc17d6571f9f52eb840fbc13b2737
<...>
```

您现在已成功安装并启动 Docker Engine。`docker` 服务在基于 Debian 的发行版上自动启动。在基于 `RPM` 的发行版（如 CentOS、Fedora 或 RHEL）上，您需要使用适当的 `systemctl` 或 `service` 命令手动启动它。如消息所示，非 root 用户默认无法运行 Docker 命令。

> **以非特权用户身份使用 Docker，还是在 rootless 模式下安装？**
>
> 安装脚本需要 `root` 或 `sudo` 权限才能安装和使用 Docker。如果您想授予非 root 用户访问 Docker 的权限，请参阅 [Linux 安装后步骤](/engine/install/linux-postinstall#manage-docker-as-a-non-root-user)。您也可以在没有 `root` 权限的情况下安装 Docker，或配置为在 rootless 模式下运行。有关在 rootless 模式下运行 Docker 的说明，请参阅[以非 root 用户身份运行 Docker 守护进程（rootless 模式）](/engine/security/rootless/)。

#### 安装预发布版本

Docker 还在 [https://test.docker.com/](https://test.docker.com/) 提供了一个便捷脚本，用于在 Linux 上安装 Docker 的预发布版本。此脚本与 `get.docker.com` 上的脚本相同，但会配置您的包管理器使用 Docker 软件包仓库的测试通道。测试通道包括 Docker 的稳定版本和预发布版本（beta 版本、候选版本）。使用此脚本可以提前访问新版本，并在它们作为稳定版本发布之前在测试环境中对其进行评估。

要从测试通道在 Linux 上安装最新版本的 Docker，请运行：

```console
$ curl -fsSL https://test.docker.com -o test-docker.sh
$ sudo sh test-docker.sh
```

#### 使用便捷脚本后升级 Docker

如果您使用便捷脚本安装了 Docker，则应直接使用包管理器升级 Docker。重新运行便捷脚本没有任何优势。重新运行它可能会导致问题，如果它尝试重新安装主机上已存在的仓库。

## 卸载 Docker Engine

1. 卸载 Docker Engine、CLI、containerd 和 Docker Compose 软件包：

   ```console
   $ sudo apt-get purge docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin docker-ce-rootless-extras
   ```

2. 主机上的镜像、容器、卷或自定义配置文件不会自动删除。要删除所有镜像、容器和卷：

   ```console
   $ sudo rm -rf /var/lib/docker
   $ sudo rm -rf /var/lib/containerd
   ```

3. 删除源列表和密钥环

   ```console
   $ sudo rm /etc/apt/sources.list.d/docker.list
   $ sudo rm /etc/apt/keyrings/docker.asc
   ```

您必须手动删除任何已编辑的配置文件。

## 后续步骤

- 继续阅读 [Linux 安装后步骤](/engine/install/linux-postinstall)。
