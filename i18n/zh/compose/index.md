---
title: Docker Compose
description: 通过这篇详细的介绍，了解如何使用 Docker Compose 定义和运行多容器应用程序。
---

# Docker Compose

Docker Compose 是一个用于定义和运行多容器应用程序的工具。
它是实现流畅高效的开发和部署体验的关键。

Compose 简化了对整个应用程序栈的控制，让你能够在单个 YAML 配置文件中轻松管理服务、网络和卷。然后，只需一条命令，即可从配置文件创建并启动所有服务。

Compose 适用于所有环境 - 生产、预发布、开发、测试以及 CI 工作流。它还提供了管理应用程序完整生命周期的命令：

 - 启动、停止和重建服务
 - 查看运行中服务的状态
 - 流式输出运行中服务的日志
 - 在服务上运行一次性命令

## 探索文档

- [为什么使用 Compose？](/compose/intro/features-uses)：了解 Docker Compose 的主要优势
- [Compose 如何工作](/compose/intro/compose-application-model)：了解 Compose 的工作原理
- [安装 Compose](/compose/install/)：按照说明安装 Docker Compose
- [快速入门](/compose/gettingstarted)：通过构建一个简单的 Python Web 应用程序学习 Docker Compose 的核心概念
- [查看发布说明](https://github.com/docker/compose/releases)：了解最新的增强功能和错误修复
- [探索 Compose 文件参考](/reference/compose-file/)：查找有关为 Docker 应用程序定义服务、网络和卷的信息
- [使用 Compose Bridge](/compose/bridge/)：将你的 Compose 配置文件转换为不同平台（如 Kubernetes）的配置文件
- [浏览常见问题](https://docs.docker.com/compose/faq)：探索常见问题并了解如何提供反馈
- [CLI 参考](/reference/cli/docker/compose/)：查找用于管理多容器应用程序的 Compose 命令和选项
