---
title: 扩展 SDK 概述
description: Docker 扩展 SDK 文档的总体索引
---

# 扩展 SDK 概述

> [!IMPORTANT]
>
> Docker 在审查市场安全性期间暂停了向 Docker 扩展市场提交新内容。你仍然可以更新现有扩展，私有市场扩展不受影响。如果你有其他问题，请联系 extensions@docker.com。

本节中的资源帮助你创建自己的 Docker 扩展。

Docker CLI 工具提供了一组命令来帮助你构建和发布扩展，扩展被打包为特殊格式的 Docker 镜像。

在镜像文件系统的根目录是一个 `metadata.json` 文件，它描述了扩展的内容。这是 Docker 扩展的基本元素。

扩展可以包含 UI 部分和后端部分，后端部分可以在主机上运行，也可以在 Desktop 虚拟机中运行。
有关更多信息，请参阅[架构](/extensions/extensions-sdk/architecture/)。

你可以通过 Docker Hub 分发扩展。但是，你可以在本地开发它们，而无需将扩展推送到 Docker Hub。有关更多详细信息，请参阅[扩展分发](/extensions/extensions-sdk/extensions/DISTRIBUTION)。

> 已经构建了扩展？
>
> 使用[反馈表单](https://survey.alchemer.com/s3/7184948/Publishers-Feedback-Form)让我们了解你的体验。

- [构建和发布过程](/extensions/extensions-sdk/process)：了解构建和发布扩展的过程。
- [快速入门指南](/extensions/extensions-sdk/quickstart)：按照快速入门指南快速创建基本的 Docker 扩展。
- [查看设计指南](/extensions/extensions-sdk/design/design-guidelines)：确保你的扩展符合 Docker 的设计指南和原则。
- [发布你的扩展](/extensions/extensions-sdk/extensions/)：了解如何将扩展发布到市场。
- [与 Kubernetes 交互](/extensions/extensions-sdk/guides/kubernetes)：查找有关如何从 Docker 扩展间接与 Kubernetes 集群交互的信息。
- [多架构扩展](/extensions/extensions-sdk/extensions/multi-arch)：为多个架构构建扩展。
