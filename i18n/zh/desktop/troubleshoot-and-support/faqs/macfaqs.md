---
title: Mac 版 Docker Desktop 常见问题
description: Mac 版 Docker Desktop 常见问题解答
---

# Mac 版 Docker Desktop 常见问题

### 什么是 HyperKit？

HyperKit 是构建在 macOS 的 Hypervisor.framework 之上的传统虚拟机管理程序。早期版本的 Mac 版 Docker Desktop 使用 HyperKit 来运行 Linux 虚拟机。

当前版本的 Docker Desktop 默认使用 Apple Virtualization 框架。HyperKit 在此保留作为旧配置的历史背景。

### HyperKit 有什么好处？

当 HyperKit 作为默认虚拟机管理程序时，它提供了为 Docker 工作负载定制的轻量级虚拟化层，并消除了对第三方虚拟机产品（如 Oracle VirtualBox 或 VMware Fusion）的需求。

### Docker Desktop 将 Linux 容器和镜像存储在哪里？

Docker Desktop 在 Mac 文件系统中的单个大型"磁盘镜像"文件中存储 Linux 容器和镜像。这与 Linux 上的 Docker 不同，后者通常将容器和镜像存储在 `/var/lib/docker` 目录中。

#### 磁盘镜像文件在哪里？

要找到磁盘镜像文件，请从 Docker Desktop 仪表板中选择**设置**，然后从**资源**选项卡中选择**高级**。

**高级**选项卡显示磁盘镜像的位置。它还显示磁盘镜像的最大大小和磁盘镜像实际占用的空间。请注意，其他工具可能会根据最大文件大小而不是实际文件大小显示文件的空间使用情况。

#### 如果文件太大怎么办？

如果磁盘镜像文件太大，您可以：

- 将其移动到更大的驱动器
- 删除不必要的容器和镜像
- 减小文件的最大允许大小

##### 如何将文件移动到更大的驱动器？

要将磁盘镜像文件移动到不同位置：

1. 从**资源**选项卡中选择**设置**，然后选择**高级**。

2. 在**磁盘镜像位置**部分，选择**浏览**并为磁盘镜像选择新位置。

3. 选择**应用**以使更改生效。

> [!IMPORTANT]
>
> 不要直接在 Finder 中移动文件，因为这可能导致 Docker Desktop 无法跟踪该文件。

##### 如何删除不必要的容器和镜像？

检查您是否有任何不必要的容器和镜像。您可以通过运行以下命令查看详细的空间使用信息：

```console
$ docker system df -v
```

或者，要列出镜像，请运行：

```console
$ docker image ls
```

要列出容器，请运行：

```console
$ docker container ls -a
```

如果有许多冗余对象，请运行以下命令：

```console
$ docker system prune
```

此命令会删除所有已停止的容器、未使用的网络、悬空镜像和构建缓存。

在主机上回收空间可能需要几分钟。

只有在删除镜像时才会释放空间。在运行的容器内删除文件时不会自动释放空间。要在任何时候触发空间回收，请运行以下命令：

```console
$ docker run --privileged --pid=host docker/desktop-reclaim-space
```

请注意，许多工具报告的是最大文件大小，而不是实际文件大小。要从终端查询主机上文件的实际大小，请运行：

```console
$ cd ~/Library/Containers/com.docker.docker/Data/vms/0/data
$ ls -klsh Docker.raw
2333548 -rw-r--r--@ 1 username  staff    64G Dec 13 17:42 Docker.raw
```

在此示例中，磁盘的实际大小为 `2333548` KB，而磁盘的最大大小为 `64` GB。

##### 如何减小文件的最大大小？

要减小磁盘镜像文件的最大大小：

1. 从**资源**选项卡中选择**设置**，然后选择**高级**。

2. **磁盘镜像大小**部分包含一个滑块，允许您更改磁盘镜像的最大大小。调整滑块以设置较低的限制。

3. 选择**应用**。

当您减小最大大小时，当前磁盘镜像文件将被删除，因此所有容器和镜像都会丢失。

### 如何添加 TLS 证书？

您可以向 Docker 守护进程添加受信任的证书颁发机构（CA）（用于验证仓库服务器证书）和客户端证书（用于向仓库进行身份验证）。

#### 添加自定义 CA 证书（服务器端）

支持所有受信任的 CA（根证书或中间证书）。Docker Desktop 基于 Mac 钥匙串创建所有用户信任的 CA 的证书包，并将其附加到 Moby 信任的证书中。因此，如果企业 SSL 证书被主机上的用户信任，它也会被 Docker Desktop 信任。

要手动添加自定义的自签名证书，首先将证书添加到 macOS 钥匙串，Docker Desktop 会获取它。以下是一个示例：

```console
$ sudo security add-trusted-cert -d -r trustRoot -k /Library/Keychains/System.keychain ca.crt
```

或者，如果您希望仅将证书添加到您自己的本地钥匙串（而不是所有用户），请改为运行此命令：

```console
$ security add-trusted-cert -d -r trustRoot -k ~/Library/Keychains/login.keychain ca.crt
```

另请参阅[证书的目录结构](#directory-structures-for-certificates)。

> [!NOTE]
>
> 在对钥匙串或 `~/.docker/certs.d` 目录进行任何更改后，您需要重新启动 Docker Desktop 才能使更改生效。

有关如何执行此操作的完整说明，请参阅博客文章[向 Docker 和 Mac 版 Docker Desktop 添加自签名仓库证书](https://blog.container-solutions.com/adding-self-signed-registry-certs-docker-mac)。

#### 添加客户端证书

您可以将客户端证书放在 `~/.docker/certs.d/<MyRegistry>:<Port>/client.cert` 和 `~/.docker/certs.d/<MyRegistry>:<Port>/client.key` 中。

当 Docker Desktop 应用程序启动时，它会将 Mac 上的 `~/.docker/certs.d` 文件夹复制到 Docker Desktop Linux 虚拟机内的 `/etc/docker/certs.d` 目录。

> [!NOTE]
>
> * 在对钥匙串或 `~/.docker/certs.d` 目录进行任何更改后，您需要重新启动 Docker Desktop 才能使更改生效。
>
> * 仓库不能被列为不安全的仓库。Docker Desktop 会忽略不安全仓库下列出的证书，并且不会发送客户端证书。尝试从仓库拉取的命令（如 `docker run`）会在命令行和仓库上产生错误消息。

#### 证书的目录结构

如果您具有此目录结构，则无需手动将 CA 证书添加到您的 Mac OS 系统登录：

```text
/Users/<user>/.docker/certs.d/
└── <MyRegistry>:<Port>
   ├── ca.crt
   ├── client.cert
   └── client.key
```

以下进一步说明了带有自定义证书的配置：

```text
/etc/docker/certs.d/        <-- 证书目录
└── localhost:5000          <-- 主机名:端口
   ├── client.cert          <-- 客户端证书
   ├── client.key           <-- 客户端密钥
   └── ca.crt               <-- 签署仓库证书的证书颁发机构
```

您也可以具有此目录结构，只要 CA 证书也在您的钥匙串中。

```text
/Users/<user>/.docker/certs.d/
└── <MyRegistry>:<Port>
    ├── client.cert
    └── client.key
```

要了解更多关于如何为仓库安装 CA 根证书以及如何设置用于验证的客户端 TLS 证书的信息，请参阅 Docker Engine 主题中的[使用证书验证仓库客户端](/engine/security/certificates)。
