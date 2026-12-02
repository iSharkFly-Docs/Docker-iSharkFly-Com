---
title: 快速安装 Docker Engine
description: 使用便捷脚本在 Linux 上安装 Docker Engine 并运行测试容器。
---

# 快速安装 Docker Engine

Docker Engine 在 Linux 上运行容器，无需桌面应用程序。对于 Mac 或 Windows 计算机，请使用 [Docker Desktop](/get-docker/desktop)。

## 安装

在运行[受支持的 Linux 发行版](/engine/install/)的开发或测试机器上使用 Docker 的便捷脚本：

```console
$ curl -fsSL https://get.docker.com | sudo sh
```

该脚本会安装 Docker Engine 及其依赖项。对于生产系统，请改用针对您的发行版的软件包仓库安装说明。

## 检查安装

运行测试容器：

```console
$ sudo docker run hello-world
```

当安装成功时，容器会打印确认消息。

## 完整安装说明

- [**安装 Docker Engine**](/engine/install/)：选择 Linux 发行版以查看系统要求、软件包安装、版本选择和升级说明。

有关该脚本的详细信息，请参阅[使用便捷脚本安装](/engine/install/ubuntu#install-using-the-convenience-script)。
