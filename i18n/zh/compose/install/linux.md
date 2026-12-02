---
title: 安装 Docker Compose 插件
description: 使用包仓库或手动方法在 Linux 上安装 Docker Compose 插件的分步说明。
outline:
  - 2
  - 3
---

# 安装 Docker Compose 插件

本页包含如何从命令行在 Linux 上安装 Docker Compose 插件的说明。

要在 Linux 上安装 Docker Compose 插件，您可以：
- [在您的 Linux 系统上设置 Docker 的仓库](#install-using-the-repository)。
- [手动安装](#install-the-plugin-manually)。

> [!NOTE]
>
> 这些说明假设您已经安装了 Docker Engine 和 Docker CLI，现在想要安装 Docker Compose 插件。

## 使用仓库安装

1. 设置仓库。在以下位置查找特定发行版的说明：

    [Ubuntu](/engine/install/ubuntu#install-using-the-repository) |
    [CentOS](/engine/install/centos#set-up-the-repository) |
    [Debian](/engine/install/debian#install-using-the-repository) |
    [Raspberry Pi OS](/engine/install/raspberry-pi-os#install-using-the-repository) |
    [Fedora](/engine/install/fedora#set-up-the-repository) |
    [RHEL](/engine/install/rhel#set-up-the-repository) |
    [AlmaLinux](/engine/install/almalinux#set-up-the-repository) |
    [Oracle Linux](/engine/install/oraclelinux#set-up-the-repository) |
    [Rocky Linux](/engine/install/rockylinux#set-up-the-repository)。

2. 更新包索引，并安装最新版本的 Docker Compose：

    * 对于 Ubuntu 和 Debian，运行：

        ```console
        $ sudo apt-get update
        $ sudo apt-get install docker-compose-plugin
        ```
    * 对于基于 RPM 的发行版，运行：

        ```console
        $ sudo yum update
        $ sudo yum install docker-compose-plugin
        ```

3. 通过检查版本来验证 Docker Compose 是否正确安装。

    ```console
    $ docker compose version
    ```

### 更新 Docker Compose

要更新 Docker Compose 插件，请运行以下命令：

* 对于 Ubuntu 和 Debian，运行：

    ```console
    $ sudo apt-get update
    $ sudo apt-get install docker-compose-plugin
    ```
* 对于基于 RPM 的发行版，运行：

    ```console
    $ sudo yum update
    $ sudo yum install docker-compose-plugin
    ```

## 手动安装插件

> [!WARNING]
>
> 手动安装不会自动更新。为了便于维护，请使用 Docker 仓库方法。

1. 要下载并安装 Docker Compose CLI 插件，运行：

    ```console
    $ DOCKER_CONFIG=${DOCKER_CONFIG:-$HOME/.docker}
    $ mkdir -p $DOCKER_CONFIG/cli-plugins
    $ curl -SL https://github.com/docker/compose/releases/download/v5.6.0/docker-compose-linux-x86_64 -o $DOCKER_CONFIG/cli-plugins/docker-compose
    ```

    此命令在 `$HOME` 目录下为活动用户下载并安装最新版本的 Docker Compose。

    要安装：
    - 为系统上的_所有用户_安装 Docker Compose，将 `~/.docker/cli-plugins` 替换为 `/usr/local/lib/docker/cli-plugins`。
    - 不同版本的 Compose，将 `v5.6.0` 替换为您想要使用的 Compose 版本。
    - 不同的架构，将 `x86_64` 替换为您想要的[架构](https://github.com/docker/compose/releases)。


2. 对二进制文件应用可执行权限：

    ```console
    $ chmod +x $DOCKER_CONFIG/cli-plugins/docker-compose
    ```
    或者，如果您选择为所有用户安装 Compose：

    ```console
    $ sudo chmod +x /usr/local/lib/docker/cli-plugins/docker-compose
    ```

3. 测试安装。

    ```console
    $ docker compose version
    ```

## 下一步？

- [了解 Compose 的工作原理](/compose/intro/compose-application-model)
- [尝试快速入门指南](/compose/gettingstarted)
