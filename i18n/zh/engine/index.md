---
title: Docker Engine
description: Docker Engine 的全面概述，包括安装方法、存储详情、网络等内容
---

# Docker Engine

Docker Engine 是一种开源容器化技术，用于构建和容器化你的应用程序。Docker Engine 作为客户端-服务器应用程序运行，包含：

- 一个带有长时间运行守护进程 [`dockerd`](/reference/cli/dockerd) 的服务器
- 指定程序可用于与 Docker 守护进程通信和发送指令的 API 接口
- 命令行界面（CLI）客户端 [`docker`](/reference/cli/docker/)

CLI 使用 [Docker API](/reference/api/engine/) 通过脚本或直接 CLI 命令来控制 Docker 守护进程或与其交互。许多其他 Docker 应用程序也使用底层 API 和 CLI。守护进程创建和管理 Docker 对象，如镜像、容器、网络和卷。

## 探索文档

- [安装 Docker Engine](/engine/install/)：了解如何为你的发行版安装开源 Docker Engine
- [存储](https://docs.docker.com/storage)：在 Docker 容器中使用持久化数据
- [网络](https://docs.docker.com/network)：管理容器之间的网络连接
- [容器日志](https://docs.docker.com/config/containers/logging/)：了解如何查看和读取容器日志
- [清理](https://docs.docker.com/config/pruning)：清理未使用的资源
- [配置守护进程](https://docs.docker.com/config/daemon)：深入了解 Docker 守护进程的配置选项
- [Rootless 模式](/engine/security/rootless/)：无需 root 权限运行 Docker
- [已弃用功能](/engine/deprecated)：了解应停止使用的 Docker Engine 功能
- [发布说明](https://docs.docker.com/engine/release-notes)：阅读最新版本的发布说明
- [CLI 参考](/reference/cli/docker/)：查找用于管理镜像、容器、网络和卷的命令和选项
- [守护进程参考](/reference/cli/dockerd)：查找 `dockerd` 的启动选项和配置设置

## 许可

通过 Docker Desktop 获取的 Docker Engine 用于商业用途时，
对于大型企业（员工超过 250 人或年收入超过 1000 万美元），需要[付费订阅](https://www.docker.com/pricing?ref=Docs&refAction=DocsEngine)。
Apache License, Version 2.0。完整许可证请参阅 [LICENSE](https://github.com/moby/moby/blob/master/LICENSE)。
