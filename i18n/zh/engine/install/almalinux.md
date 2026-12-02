---
title: 在 AlmaLinux 上安装 Docker Engine
description: 了解如何在 AlmaLinux 上安装 Docker Engine。这些说明涵盖了不同的安装方法、如何卸载以及后续步骤。
outline:
  - 2
  - 4
---

# 在 AlmaLinux 上安装 Docker Engine

要在 AlmaLinux 上开始使用 Docker Engine，请确保您
[满足先决条件](#prerequisites)，然后按照
[安装步骤](#installation-methods)进行操作。

## 先决条件 {#prerequisites}

### 操作系统要求

要安装 Docker Engine，您需要以下 AlmaLinux 版本之一的维护版本：

- AlmaLinux 8
- AlmaLinux 9
- AlmaLinux 10

### 卸载旧版本

在安装 Docker Engine 之前，您需要卸载任何冲突的软件包。

您的 Linux 发行版可能提供非官方的 Docker 软件包，这些软件包可能与 Docker 提供的官方软件包冲突。在安装官方版本的 Docker Engine 之前，您必须卸载这些软件包。

```console
$ sudo dnf remove docker \
                  docker-client \
                  docker-client-latest \
                  docker-common \
                  docker-latest \
                  docker-latest-logrotate \
                  docker-logrotate \
                  docker-engine \
                  podman \
                  runc
```

`dnf` 可能会报告您没有安装这些软件包中的任何一个。

存储在 `/var/lib/docker/` 中的镜像、容器、数据卷和网络在卸载 Docker 时不会自动删除。

## 安装方法 {#installation-methods}

您可以根据需要以不同的方式安装 Docker Engine：

- 您可以[设置 Docker 的仓库](#install-using-the-repository)并从中安装，以便于安装和升级任务。这是推荐的方法。

- 您可以下载 RPM 软件包，[手动安装](#install-from-a-package)，并完全手动管理升级。这在诸如在无法访问互联网的隔离系统上安装 Docker 等情况下很有用。

- 在测试和开发环境中，您可以使用自动化的[便捷脚本](#install-using-the-convenience-script)来安装 Docker。

Apache License, Version 2.0。请参阅 [LICENSE](https://github.com/moby/moby/blob/master/LICENSE) 获取完整许可证。

### 使用 rpm 仓库安装 {#install-using-the-repository}

在首次在新主机上安装 Docker Engine 之前，您需要设置 Docker 仓库。之后，您可以从仓库安装和更新 Docker。

#### 设置仓库

安装 `dnf-plugins-core` 软件包（它提供管理 DNF 仓库的命令）并设置仓库。

```console
$ sudo dnf -y install dnf-plugins-core
$ sudo dnf config-manager --add-repo https://download.docker.com/linux/alma/docker-ce.repo
```

#### 安装 Docker Engine

1. 安装 Docker 软件包。

   <Tabs :tabs="[{label:'最新版本',value:'Latest'},{label:'特定版本',value:'Specific version'}]">

   <TabItem value="Latest">

   要安装最新版本，请运行：

   ```console
   $ sudo dnf install docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin
   ```

   如果提示接受 GPG 密钥，请验证指纹是否匹配
   `060A 61C5 1B55 8A7F 742B 77AA C52F EB6B 621E 9F35`，如果匹配，则接受它。

   此命令会安装 Docker，但不会启动 Docker。它还会创建一个
   `docker` 组，但默认情况下不会向该组添加任何用户。

   </TabItem>

   <TabItem value="Specific version">

   要安装特定版本，首先列出仓库中可用的版本：

   ```console
   $ dnf list docker-ce --showduplicates | sort -r

   docker-ce.x86_64    3:29.10.1-1.el9    docker-ce-stable
   docker-ce.x86_64    3:29.10.0-1.el9    docker-ce-stable
   <...>
   ```

   返回的列表取决于启用了哪些仓库，并且特定于您的 AlmaLinux 版本（在此示例中由 `.el9` 后缀表示）。

   通过其完全限定的软件包名称安装特定版本，即软件包名称（`docker-ce`）加上版本字符串（第 2 列），用连字符（`-`）分隔。例如，`docker-ce-3:29.10.1-1.el9`。

   将 `<VERSION_STRING>` 替换为所需版本，然后运行以下命令进行安装：

   ```console
   $ sudo dnf install docker-ce-<VERSION_STRING> docker-ce-cli-<VERSION_STRING> containerd.io docker-buildx-plugin docker-compose-plugin
   ```

   此命令会安装 Docker，但不会启动 Docker。它还会创建一个
   `docker` 组，但默认情况下不会向该组添加任何用户。

   </TabItem>

   </Tabs>

2. 启动 Docker Engine。

   ```console
   $ sudo systemctl enable --now docker
   ```

   这将配置 Docker systemd 服务在系统启动时自动启动。如果您不希望 Docker 自动启动，请使用 `sudo
   systemctl start docker` 代替。

3. 通过运行 `hello-world` 镜像验证安装是否成功：

   ```console
   $ sudo docker run hello-world
   ```

   此命令会下载一个测试镜像并在容器中运行它。当容器运行时，它会打印一条确认消息并退出。

您现在已经成功安装并启动了 Docker Engine。

> [!TIP]
> 
> 尝试在没有 root 权限的情况下运行时收到错误？
>
> `docker` 用户组存在但不包含任何用户，这就是为什么您需要使用 `sudo` 来运行 Docker 命令。继续阅读 [Linux 后安装步骤](/engine/install/linux-postinstall) 
> 以允许非特权用户运行 Docker 命令以及其他可选的配置步骤。

#### 升级 Docker Engine

要升级 Docker Engine，请按照[安装说明](#install-using-the-repository)进行操作，选择您要安装的新版本。

### 从软件包安装 {#install-from-a-package}

如果您无法使用 Docker 的 `rpm` 仓库来安装 Docker Engine，则可以为您的发行版下载 `.rpm` 文件并手动安装。每次要升级 Docker Engine 时，都需要下载一个新文件。

<!-- markdownlint-disable-next-line -->
1. 访问 [https://download.docker.com/linux/alma/](https://download.docker.com/linux/alma/)。

2. 在列表中选择您的 AlmaLinux 版本。

3. 选择适用的架构（`x86_64` 或 `aarch64`），然后进入 `stable/Packages/`。

4. 下载 Docker Engine、CLI、containerd 和 Docker Compose 软件包的以下 `rpm` 文件：

   - `containerd.io-<version>.<arch>.rpm`
   - `docker-ce-<version>.<arch>.rpm`
   - `docker-ce-cli-<version>.<arch>.rpm`
   - `docker-buildx-plugin-<version>.<arch>.rpm`
   - `docker-compose-plugin-<version>.<arch>.rpm`

5. 安装 Docker Engine，将以下路径更改为您下载软件包的路径。

   ```console
   $ sudo dnf install ./containerd.io-<version>.<arch>.rpm \
     ./docker-ce-<version>.<arch>.rpm \
     ./docker-ce-cli-<version>.<arch>.rpm \
     ./docker-buildx-plugin-<version>.<arch>.rpm \
     ./docker-compose-plugin-<version>.<arch>.rpm
   ```

   Docker 已安装但未启动。已创建 `docker` 组，但未向该组添加任何用户。

6. 启动 Docker Engine。

   ```console
   $ sudo systemctl enable --now docker
   ```

   这将配置 Docker systemd 服务在系统启动时自动启动。如果您不希望 Docker 自动启动，请使用 `sudo
   systemctl start docker` 代替。

7. 通过运行 `hello-world` 镜像验证安装是否成功：

   ```console
   $ sudo docker run hello-world
   ```

   此命令会下载一个测试镜像并在容器中运行它。当容器运行时，它会打印一条确认消息并退出。

您现在已经成功安装并启动了 Docker Engine。

> [!TIP]
> 
> 尝试在没有 root 权限的情况下运行时收到错误？
>
> `docker` 用户组存在但不包含任何用户，这就是为什么您需要使用 `sudo` 来运行 Docker 命令。继续阅读 [Linux 后安装步骤](/engine/install/linux-postinstall) 
> 以允许非特权用户运行 Docker 命令以及其他可选的配置步骤。

#### 升级 Docker Engine

要升级 Docker Engine，请下载较新的软件包文件并重复[安装过程](#install-from-a-package)，使用 `dnf upgrade`
代替 `dnf install`，并指向新文件。

### 使用便捷脚本安装 {#install-using-the-convenience-script}

Docker 在 [https://get.docker.com/](https://get.docker.com/) 提供了一个便捷脚本，用于以非交互方式将 Docker 安装到开发环境中。不建议在生产环境中使用便捷脚本，但它对于创建根据您的需求定制的配置脚本很有用。另请参阅[使用仓库安装](#install-using-the-repository)步骤，以了解使用软件包仓库安装的步骤。该脚本的源代码是开源的，您可以在 GitHub 上的 [`docker-install` 仓库](https://github.com/docker/docker-install)中找到它。

<!-- prettier-ignore -->
在本地运行从互联网下载的脚本之前，请始终检查它们。在安装之前，请熟悉便捷脚本的潜在风险和限制：

- 脚本需要 `root` 或 `sudo` 权限才能运行。
- 脚本会尝试检测您的 Linux 发行版和版本，并为您配置软件包管理系统。
- 脚本不允许您自定义大多数安装参数。
- 脚本会在未经确认的情况下安装依赖项和建议。这可能会安装大量软件包，具体取决于主机的当前配置。
- 默认情况下，脚本会安装 Docker、containerd 和 runc 的最新稳定版本。使用此脚本配置机器时，这可能会导致 Docker 的意外主要版本升级。在部署到生产系统之前，始终在测试环境中测试升级。
- 脚本不是为升级现有 Docker 安装而设计的。使用脚本更新现有安装时，依赖项可能不会更新到预期版本，从而导致版本过时。

> [!TIP]
>
> 在运行前预览脚本步骤。您可以使用 `--dry-run` 选项运行脚本，以了解脚本在调用时将运行哪些步骤：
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

您现在已经成功安装并启动了 Docker Engine。`docker` 服务在基于 Debian 的发行版上自动启动。在基于 `RPM` 的发行版（如 CentOS、Fedora 或 RHEL）上，您需要使用适当的 `systemctl` 或 `service` 命令手动启动它。如消息所示，默认情况下非 root 用户无法运行 Docker 命令。

> **以非特权用户身份使用 Docker，还是以 rootless 模式安装？**
>
> 安装脚本需要 `root` 或 `sudo` 权限才能安装和使用 Docker。如果您想授予非 root 用户访问 Docker 的权限，请参阅 [Linux 后安装步骤](/engine/install/linux-postinstall#manage-docker-as-a-non-root-user)。您也可以在没有 `root` 权限的情况下安装 Docker，或配置为以 rootless 模式运行。有关以 rootless 模式运行 Docker 的说明，请参阅[以非 root 用户身份运行 Docker 守护进程（rootless 模式）](/engine/security/rootless/)。

#### 安装预发行版

Docker 还在 [https://test.docker.com/](https://test.docker.com/) 提供了一个便捷脚本，用于在 Linux 上安装 Docker 的预发行版。此脚本与 `get.docker.com` 上的脚本相同，但会配置您的软件包管理器以使用 Docker 软件包仓库的测试通道。测试通道包括 Docker 的稳定版本和预发行版（beta 版本、候选版本）。使用此脚本可以提前访问新版本，并在它们作为稳定版本发布之前在测试环境中对其进行评估。

要从测试通道在 Linux 上安装最新版本的 Docker，请运行：

```console
$ curl -fsSL https://test.docker.com -o test-docker.sh
$ sudo sh test-docker.sh
```

#### 使用便捷脚本后升级 Docker

如果您使用便捷脚本安装了 Docker，则应直接使用软件包管理器升级 Docker。重新运行便捷脚本没有任何好处。如果它尝试重新安装主机上已经存在的仓库，重新运行它可能会导致问题。

## 卸载 Docker Engine

1. 卸载 Docker Engine、CLI、containerd 和 Docker Compose 软件包：

   ```console
   $ sudo dnf remove docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin docker-ce-rootless-extras
   ```

2. 主机上的镜像、容器、数据卷或自定义配置文件不会自动删除。要删除所有镜像、容器和数据卷：

   ```console
   $ sudo rm -rf /var/lib/docker
   $ sudo rm -rf /var/lib/containerd
   ```

您必须手动删除任何已编辑的配置文件。

## 后续步骤

- 继续阅读 [Linux 后安装步骤](/engine/install/linux-postinstall)。
