---
title: Docker Engine 的 Linux 安装后步骤
description: 查找针对 Linux 用户的推荐 Docker Engine 安装后步骤，包括如何以非 root 用户身份运行 Docker 等内容。
---

# Docker Engine 的 Linux 安装后步骤

这些可选的安装后步骤描述了如何配置您的 Linux 主机以更好地使用 Docker。

## 以非 root 用户身份管理 Docker

Docker 守护进程绑定到 Unix 套接字，而不是 TCP 端口。默认情况下，Unix 套接字由 `root` 用户拥有，其他用户只能使用 `sudo` 来访问它。Docker 守护进程始终以 `root` 用户身份运行。

当 Docker 守护进程启动时，它会创建一个可由 `docker` 组成员访问的 Unix 套接字。
在某些 Linux 发行版上，当使用包管理器安装 Docker Engine 时，系统会自动创建此组。
在这种情况下，您无需手动创建该组。

有两种方法可以在 Docker 守护进程以 `root` 身份运行时不使用 `sudo` 来运行 `docker` 命令：

- [将您的用户添加到 `docker` 组](#add-your-user-to-the-docker-group)以在整个登录会话中获得访问权限。
- [按需访问 `docker` 组](#access-the-docker-group-on-demand)，通过输入受密码保护的、启用 Docker 的 shell。

<!-- prettier-ignore -->
> [!WARNING]
>
> `docker` 组授予用户 root 级别的权限。有关这如何影响系统安全性的详细信息，请参阅
> [Docker 守护进程攻击面](/engine/security/#docker-daemon-attack-surface)。

> [!NOTE]
>
> 要在没有 root 权限的情况下运行 Docker，请参阅
> [以非 root 用户身份运行 Docker 守护进程（Rootless 模式）](/engine/security/rootless/)。

### 将您的用户添加到 `docker` 组

创建 `docker` 组并添加您的用户：

1. 创建 `docker` 组。

   ```console
   $ sudo groupadd docker
   ```

2. 将您的用户添加到 `docker` 组。

   ```console
   $ sudo usermod -aG docker $USER
   ```

3. 注销并重新登录，以便重新评估您的组成员资格。

   > 如果您在虚拟机中运行 Linux，可能需要重新启动虚拟机才能使更改生效。

   您也可以运行以下命令来激活对组的更改：

   ```console
   $ newgrp docker
   ```

4. 验证您可以在不使用 `sudo` 的情况下运行 `docker` 命令。

   ```console
   $ docker run hello-world
   ```

   此命令下载一个测试镜像并在容器中运行它。当容器运行时，它会打印一条消息然后退出。

   如果您在将用户添加到 `docker` 组之前最初使用 `sudo` 运行 Docker CLI 命令，您可能会看到以下错误：

   ```text
   WARNING: Error loading config file: /home/user/.docker/config.json -
   stat /home/user/.docker/config.json: permission denied
   ```

   此错误表示 `~/.docker/` 目录的权限设置不正确，这是由于之前使用了 `sudo` 命令。

   要解决此问题，可以删除 `~/.docker/` 目录（它会自动重新创建，但任何自定义设置都会丢失），或使用以下命令更改其所有权和权限：

   ```console
   $ sudo chown "$USER":"$USER" /home/"$USER"/.docker -R
   $ sudo chmod g+rwx "$HOME/.docker" -R
   ```

### 按需访问 `docker` 组

组密码是一种传统的 Unix 访问控制机制，但它们对于在单用户工作站上控制 Docker 访问很有用。
与 `sudo` 类似，此方法在获得特权访问之前添加了一个明确的密码步骤。
与运行 `sudo docker` 不同，`newgrp` 使 Docker CLI 在您的用户 ID 下运行，并通过 shell 的主组授予访问权限，因此 CLI 不会以 `root` 身份访问其配置。

`docker` 组的永久成员资格使您登录会话中的每个进程都可以访问 Docker 套接字。
启用 Docker 的 shell 及其子进程会继承对 Docker 套接字的访问权限。
这减少了在登录会话中其他地方运行的应用程序的环境访问。
要配置此访问权限，请将您的用户保留在组之外，设置组密码，并使用 `newgrp` 启动启用 Docker 的 shell。

> [!WARNING]
>
> 组密码减少了对 Docker 套接字的环境访问，但它不会减少访问授权后授予的 root 级别权限。
> 组密码也是共享密钥，不提供每个用户的责任制。
> 此方法不是针对以您的用户身份运行的恶意代码的安全边界。
> 此类代码可以修改用户可写的 shell 配置、命令或脚本，您稍后从启用 Docker 的 shell 使用这些脚本，并在您进行身份验证后获得 Docker 访问权限。
> 不要依赖组密码来包含不受信任的代码或保护受损的登录会话。
> 此配置最适合单用户工作站。
> 为了更强的隔离，请使用 [Rootless 模式](/engine/security/rootless/) 或在虚拟机中运行 Docker。

此过程需要 `gpasswd` 和 `newgrp`。
这些命令的包名称因 Linux 发行版而异。
验证两个命令都可用：

```console
$ command -v gpasswd newgrp
/usr/bin/gpasswd
/usr/bin/newgrp
```

要求 Docker 访问需要密码：

1. 如果 `docker` 组不存在，则创建它：

   ```console
   $ sudo groupadd --force docker
   ```

   `--force` 选项使命令在组已存在时成功。

2. 如果您的用户是 `docker` 组的成员，则删除成员资格：

   ```console
   $ sudo gpasswd --delete "$USER" docker
   ```

   完全注销桌面或 SSH 会话，然后重新登录。
   组成员资格保留在现有进程的凭据中，因此打开新终端是不够的。

   在继续之前，验证 `docker` 不在组列表中：

   ```console
   $ id -nG
   user wheel
   ```

   您的组列表因系统而异，但它不得包含 `docker`。

3. 为 `docker` 组设置专用密码：

   ```console
   $ sudo gpasswd docker
   Changing the password for group docker
   New Password:
   Re-enter new password:
   ```

   不要将您的用户重新添加到组中。
   配置为组成员的用户可以使用 `newgrp` 而无需输入组密码。

4. 启动一个以 `docker` 作为其主组的子 shell：

   ```console
   $ newgrp docker
   Password:
   ```

   验证 shell 仍然使用您的用户 ID 并将 `docker` 作为其主组，然后测试 Docker 访问：

   ```console
   $ id -un
   user
   $ id -gn
   docker
   $ docker run --rm hello-world
   ```

   从此 shell 启动的命令和应用程序继承对 Docker 套接字的访问权限。
   已经在 shell 外部运行的应用程序不会获得访问权限。

   > [!CAUTION]
   >
   > 从此 shell 创建的文件和目录通常将 `docker` 作为其组所有者。
   > 仅将此 shell 用于与 Docker 相关的命令，或验证您创建的文件的组所有权。

5. 完成后退出启用 Docker 的 shell：

   ```console
   $ exit
   ```

   验证 `docker` 不再在原始 shell 的组列表中：

   ```console
   $ id -nG
   user wheel
   ```

> [!CAUTION]
>
> 退出 shell 不会撤销从其中启动的后台、分离或守护进程的访问权限。
> 这些进程保留 `docker` 组，直到它们退出。

要更改组密码，请再次运行 `sudo gpasswd docker`。

#### 禁用基于密码的进入

要停止使用共享密码并要求配置的组成员资格，请运行：

```console
$ sudo gpasswd --restrict docker
```

这会反转受密码控制的设置。
之后，只有配置为 `docker` 组成员的用户才能进入该组。
更改会影响新的授权尝试；它不会终止现有的启用 Docker 的 shell 或其子进程。

`gpasswd` 管理本地 `/etc/group` 和 `/etc/gshadow` 文件。
使用 LDAP、NIS 或其他身份服务的系统需要该服务的组管理机制。

## 配置 Docker 在启动时使用 systemd 自动启动

许多现代 Linux 发行版使用 [systemd](https://systemd.io/) 来管理系统启动时启动哪些服务。在 Debian 和 Ubuntu 上，Docker 服务默认在启动时启动。要在使用 systemd 的其他 Linux 发行版上自动启动 Docker 和 containerd，请运行以下命令：

```console
$ sudo systemctl enable docker.service
$ sudo systemctl enable containerd.service
```

要停止此行为，请使用 `disable`。

```console
$ sudo systemctl disable docker.service
$ sudo systemctl disable containerd.service
```

您可以使用 systemd 单元文件在启动时配置 Docker 服务，例如添加 HTTP 代理、为 Docker 运行时文件设置不同的目录或分区，或其他自定义。有关示例，请参阅[配置守护进程使用代理](/engine/daemon/proxy#systemd-unit-file)。

## 配置默认日志驱动程序

Docker 提供[日志驱动程序](/engine/logging/)用于从主机上运行的所有容器收集和查看日志数据。默认日志驱动程序 `json-file` 将日志数据写入主机文件系统上的 JSON 格式文件。随着时间的推移，这些日志文件的大小会扩大，可能导致磁盘资源耗尽。

为避免日志数据过度使用磁盘的问题，请考虑以下选项之一：

- 配置 `json-file` 日志驱动程序以启用[日志轮转](/engine/logging/drivers/json-file)。
- 使用[替代日志驱动程序](/engine/logging/configure#configure-the-default-logging-driver)，例如默认执行日志轮转的 ["local" 日志驱动程序](/engine/logging/drivers/local)。
- 使用将日志发送到远程日志聚合器的日志驱动程序。

## 下一步

- 查看 [Docker 入门](https://docs.docker.com/learn/paths/get-started-with-docker-containers/) 了解如何构建镜像并将其作为容器化应用程序运行。
