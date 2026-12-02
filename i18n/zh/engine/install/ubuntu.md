---
title: 在 Ubuntu 上安装 Docker Engine
description: 使用 Docker Engine 在 Ubuntu 上快速启动您的客户端服务器应用程序。本指南详细说明了在 Ubuntu 上安装 Docker Engine 的先决条件和多种方法。
outline:
  - 2
  - 4
---

# 在 Ubuntu 上安装 Docker Engine

要在 Ubuntu 上开始使用 Docker Engine，请确保您
[满足先决条件](#prerequisites)，然后按照
[安装步骤](#installation-methods)进行操作。

## 先决条件 {#prerequisites}

### 防火墙限制

> [!WARNING]
>
> 在安装 Docker 之前，请确保您考虑以下
> 安全影响和防火墙不兼容性。

- 如果您使用 ufw 或 firewalld 管理防火墙设置，请注意
  当您使用 Docker 暴露容器端口时，这些端口会绕过您的
  防火墙规则。有关更多信息，请参阅
  [Docker 和 ufw](/engine/network/packet-filtering-firewalls#docker-and-ufw)。
- Docker 仅与 `iptables-nft` 和 `iptables-legacy` 兼容。
  在安装了 Docker 的系统上不支持使用 `nft` 创建的防火墙规则。
  请确保您使用的任何防火墙规则集都是使用 `iptables` 或 `ip6tables` 创建的，
  并且将它们添加到 `DOCKER-USER` 链，
  请参阅[数据包过滤和防火墙](/engine/network/packet-filtering-firewalls)。

### 操作系统要求

要安装 Docker Engine，您需要以下 Ubuntu 版本之一的 64 位版本：

- Ubuntu Stonking 26.10
- Ubuntu Resolute 26.04 (LTS)
- Ubuntu Noble 24.04 (LTS)
- Ubuntu Jammy 22.04 (LTS)

Ubuntu 的 Docker Engine 兼容 x86_64（或 amd64）、armhf、arm64、
s390x 和 ppc64le（ppc64el）架构。

> [!NOTE]
>
> 不正式支持在 Ubuntu 派生发行版（如 Linux Mint）上安装（尽管它可能有效）。

### 卸载旧版本

在安装 Docker Engine 之前，您需要卸载任何冲突的软件包。

您的 Linux 发行版可能提供非官方的 Docker 软件包，这些软件包可能与
Docker 提供的官方软件包冲突。在安装官方版本的 Docker Engine 之前，
您必须卸载这些软件包。

需要卸载的非官方软件包包括：

- `docker.io`
- `docker-compose`
- `docker-compose-v2`
- `docker-doc`
- `docker-buildx`
- `podman-docker`

此外，Docker Engine 依赖于 `containerd` 和 `runc`。Docker Engine
将这些依赖项打包为一个捆绑包：`containerd.io`。如果您之前
安装了 `containerd` 或 `runc`，请卸载它们以避免
与 Docker Engine 捆绑的版本发生冲突。

运行以下命令以卸载所有冲突的软件包：

```console
$ sudo apt remove $(dpkg --get-selections docker.io docker-compose docker-compose-v2 docker-doc docker-buildx podman-docker containerd runc | cut -f1)
```

`apt` 可能会报告您没有安装这些软件包。

存储在 `/var/lib/docker/` 中的镜像、容器、卷和网络在您
卸载 Docker 时不会自动删除。如果您想从全新安装开始，
并且希望清理任何现有数据，请阅读
[卸载 Docker Engine](#uninstall-docker-engine) 部分。

## 安装方法 {#installation-methods}

您可以根据需要以不同的方式安装 Docker Engine：

- Docker Engine 与
  [Docker Desktop for Linux](/desktop/setup/install/linux/) 捆绑在一起。这是
  开始使用的最简单和最快的方法。

- 从 Docker 的 [`apt` 仓库](#install-using-the-repository)设置并安装 Docker Engine。

- [手动安装](#install-from-a-package)并手动管理升级。

- 使用[便捷脚本](#install-using-the-convenience-script)。仅
  建议用于测试和开发环境。

Apache License, Version 2.0。请参阅 [LICENSE](https://github.com/moby/moby/blob/master/LICENSE) 获取完整许可证。

### 使用 `apt` 仓库安装 {#install-using-the-repository}

在首次在新主机上安装 Docker Engine 之前，您
需要设置 Docker `apt` 仓库。之后，您可以从仓库安装和更新 Docker。

1. 设置 Docker 的 `apt` 仓库。

   ```bash
   # 添加 Docker 的官方 GPG 密钥：
   sudo apt update
   sudo apt install ca-certificates curl
   sudo install -m 0755 -d /etc/apt/keyrings
   sudo curl -fsSL https://download.docker.com/linux/ubuntu/gpg -o /etc/apt/keyrings/docker.asc
   sudo chmod a+r /etc/apt/keyrings/docker.asc

   # 将仓库添加到 Apt 源：
   sudo tee /etc/apt/sources.list.d/docker.sources <<EOF
   Types: deb
   URIs: https://download.docker.com/linux/ubuntu
   Suites: $(. /etc/os-release && echo "${UBUNTU_CODENAME:-$VERSION_CODENAME}")
   Components: stable
   Architectures: $(dpkg --print-architecture)
   Signed-By: /etc/apt/keyrings/docker.asc
   EOF

   sudo apt update
   ```

2. 安装 Docker 软件包。

   <Tabs :tabs="[{label:'最新版本',value:'Latest'},{label:'特定版本',value:'Specific version'}]">

   <TabItem value="Latest">

   要安装最新版本，请运行：

   ```console
   $ sudo apt install docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin
   ```

   </TabItem>

   <TabItem value="Specific version">

   要安装特定版本的 Docker Engine，首先列出仓库中的
   可用版本：

   ```console
   $ apt list --all-versions docker-ce

   docker-ce/noble 5:29.10.1-1~ubuntu.24.04~noble <arch>
   docker-ce/noble 5:29.10.0-1~ubuntu.24.04~noble <arch>
   ...
   ```

   选择所需的版本并安装：

   ```console
   $ VERSION_STRING=5:29.10.1-1~ubuntu.24.04~noble
   $ sudo apt install docker-ce=$VERSION_STRING docker-ce-cli=$VERSION_STRING containerd.io docker-buildx-plugin docker-compose-plugin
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

   此命令下载测试镜像并在容器中运行它。当容器
   运行时，它会打印一条确认消息并退出。

您现在已成功安装并启动 Docker Engine。

> [!TIP]
> 
> 尝试在没有 root 权限的情况下运行时收到错误？
>
> `docker` 用户组存在但不包含任何用户，这就是为什么您需要
> 使用 `sudo` 来运行 Docker 命令。继续到 [Linux 安装后配置](/engine/install/linux-postinstall)
> 以允许非特权用户运行 Docker 命令以及其他可选配置步骤。

#### 升级 Docker Engine

要升级 Docker Engine，请按照
[安装说明](#install-using-the-repository)的第 2 步操作，
选择要安装的新版本。

### 从软件包安装 {#install-from-a-package}

如果您无法使用 Docker 的 `apt` 仓库安装 Docker Engine，您可以
为您的版本下载 `deb` 文件并手动安装。每次要升级 Docker Engine 时，
您都需要下载一个新文件。

<!-- markdownlint-disable-next-line -->
1. 访问 [`https://download.docker.com/linux/ubuntu/dists/`](https://download.docker.com/linux/ubuntu/dists/)。

2. 在列表中选择您的 Ubuntu 版本。

3. 转到 `pool/stable/` 并选择适用的架构（`amd64`、
   `armhf`、`arm64` 或 `s390x`）。

4. 下载以下用于 Docker Engine、CLI、containerd
   和 Docker Compose 软件包的 `deb` 文件：

   - `containerd.io_<version>_<arch>.deb`
   - `docker-ce_<version>_<arch>.deb`
   - `docker-ce-cli_<version>_<arch>.deb`
   - `docker-buildx-plugin_<version>_<arch>.deb`
   - `docker-compose-plugin_<version>_<arch>.deb`

5. 安装 `.deb` 软件包。将以下示例中的路径更新为
   您下载 Docker 软件包的位置。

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

   此命令下载测试镜像并在容器中运行它。当容器
   运行时，它会打印一条确认消息并退出。

您现在已成功安装并启动 Docker Engine。

> [!TIP]
> 
> 尝试在没有 root 权限的情况下运行时收到错误？
>
> `docker` 用户组存在但不包含任何用户，这就是为什么您需要
> 使用 `sudo` 来运行 Docker 命令。继续到 [Linux 安装后配置](/engine/install/linux-postinstall)
> 以允许非特权用户运行 Docker 命令以及其他可选配置步骤。

#### 升级 Docker Engine

要升级 Docker Engine，请下载较新的软件包文件并重复
[安装过程](#install-from-a-package)，指向新文件。

### 使用便捷脚本安装 {#install-using-the-convenience-script}

Docker 在
[https://get.docker.com/](https://get.docker.com/) 提供了一个便捷脚本，用于以非交互方式将 Docker 安装到
开发环境中。不建议在生产环境中使用便捷脚本，
但它对于创建根据您的需求定制的配置脚本很有用。另请参阅
[使用仓库安装](#install-using-the-repository)步骤，以了解
使用软件包仓库安装的安装步骤。该脚本的源代码
是开源的，您可以在 GitHub 上的
[`docker-install` 仓库](https://github.com/docker/docker-install)中找到它。

<!-- prettier-ignore -->
在本地运行从互联网下载的脚本之前，始终检查它们。
在安装之前，请熟悉便捷脚本的潜在风险和限制：

- 该脚本需要 `root` 或 `sudo` 权限才能运行。
- 该脚本会尝试检测您的 Linux 发行版和版本并为您
  配置包管理系统。
- 该脚本不允许您自定义大多数安装参数。
- 该脚本会在不要求确认的情况下安装依赖项和建议。
  这可能会安装大量软件包，具体取决于主机的
  当前配置。
- 默认情况下，该脚本会安装 Docker、
  containerd 和 runc 的最新稳定版本。使用此脚本配置机器时，这可能
  导致 Docker 的意外主要版本升级。在部署到生产系统之前，
  始终在测试环境中测试升级。
- 该脚本不是为升级现有的 Docker 安装而设计的。
  使用该脚本更新现有安装时，依赖项可能不会
  更新到预期版本，从而导致版本过时。

> [!TIP]
>
> 在运行之前预览脚本步骤。您可以使用 `--dry-run` 选项运行脚本，以了解脚本在调用时将运行哪些步骤：
>
> ```console
> $ curl -fsSL https://get.docker.com -o get-docker.sh
> $ sudo sh ./get-docker.sh --dry-run
> ```

此示例从
[https://get.docker.com/](https://get.docker.com/) 下载脚本并运行它以在 Linux 上安装
Docker 的最新稳定版本：

```console
$ curl -fsSL https://get.docker.com -o get-docker.sh
$ sudo sh get-docker.sh
Executing docker install script, commit: 7cae5f8b0decc17d6571f9f52eb840fbc13b2737
<...>
```

您现在已成功安装并启动 Docker Engine。`docker`
服务在基于 Debian 的发行版上自动启动。在基于 `RPM` 的
发行版（如 CentOS、Fedora 或 RHEL）上，您需要使用适当的 `systemctl` 或 `service` 命令
手动启动它。如消息
所示，非 root 用户默认无法运行 Docker 命令。

> **以非特权用户身份使用 Docker，还是在 rootless 模式下安装？**
>
> 安装脚本需要 `root` 或 `sudo` 权限来安装和
> 使用 Docker。如果要授予非 root 用户访问 Docker 的权限，请参阅
> [Linux 安装后步骤](/engine/install/linux-postinstall#manage-docker-as-a-non-root-user)。
> 您还可以在没有 `root` 权限的情况下安装 Docker，或配置为在
> rootless 模式下运行。有关在 rootless 模式下运行 Docker 的说明，请参阅
> [以非 root 用户身份运行 Docker 守护进程（rootless 模式）](/engine/security/rootless/)。

#### 安装预发布版本

Docker 还在
[https://test.docker.com/](https://test.docker.com/) 提供了一个便捷脚本，用于在 Linux 上安装 Docker 的
预发布版本。此脚本与 `get.docker.com` 上的脚本相同，但
配置您的包管理器使用 Docker 软件包仓库的测试通道。
测试通道包括 Docker 的稳定版本和预发布版本（beta
版本、候选发布版本）。使用此脚本可以提前访问
新版本，并在它们作为稳定版本发布之前在测试环境中对其进行评估。

要从测试通道在 Linux 上安装最新版本的 Docker，请运行：

```console
$ curl -fsSL https://test.docker.com -o test-docker.sh
$ sudo sh test-docker.sh
```

#### 使用便捷脚本后升级 Docker

如果您使用便捷脚本安装了 Docker，则应直接使用包管理器
升级 Docker。重新运行便捷脚本没有任何好处。
如果它尝试重新安装主机上已存在的仓库，
重新运行它可能会导致问题。

## 卸载 Docker Engine {#uninstall-docker-engine}

1. 卸载 Docker Engine、CLI、containerd 和 Docker Compose 软件包：

   ```console
   $ sudo apt purge docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin docker-ce-rootless-extras
   ```

2. 主机上的镜像、容器、卷或自定义配置文件
   不会自动删除。要删除所有镜像、容器和卷：

   ```console
   $ sudo rm -rf /var/lib/docker
   $ sudo rm -rf /var/lib/containerd
   ```

3. 删除源列表和密钥环

   ```console
   $ sudo rm /etc/apt/sources.list.d/docker.sources
   $ sudo rm /etc/apt/keyrings/docker.asc
   ```

您必须手动删除任何编辑过的配置文件。

## 下一步

- 继续到 [Linux 安装后步骤](/engine/install/linux-postinstall)。
