---
title: Compose Bridge 概述
description: 了解 Compose Bridge 如何将 Docker Compose 文件转换为 Kubernetes 清单，实现无缝平台迁移
---

# Compose Bridge 概述

> **要求：** Docker Desktop 4.43.0 及更高版本

Compose Bridge 将你的 Docker Compose 配置转换为特定平台的部署格式，例如 Kubernetes 清单。默认情况下，它会生成：

- Kubernetes 清单
- Kustomize 覆盖层

这些输出可以直接部署到启用了 [Kubernetes](/desktop/settings-and-maintenance/settings#kubernetes) 的 Docker Desktop 上。

Compose Bridge 帮助你弥合 Compose 和 Kubernetes 之间的差距，使你在保持 Compose 的简单性和效率的同时更容易采用 Kubernetes。

它是一个灵活的工具，让你可以利用[默认转换](/compose/bridge/usage)，或者[创建自定义转换](/compose/bridge/customize)以满足特定的项目需求和要求。

## 工作原理

Compose Bridge 使用转换功能将 Compose 模型转换为其他形式。

转换被打包为 Docker 镜像，它接收完全解析的 Compose 模型作为 `/in/compose.yaml`，并可以在 `/out` 目录下生成任何目标格式文件。

Compose Bridge 提供了自己的 Kubernetes 转换功能，使用 Go 模板，因此可以通过替换或追加你自己的模板来轻松扩展和自定义。

有关这些转换如何工作以及如何为项目自定义它们的更多详细信息，请参阅[自定义](/compose/bridge/customize)。

Compose Bridge 还支持通过 Docker Model Runner 使用 LLM 的应用程序。

有关更多详细信息，请参阅[使用 Model Runner](/compose/bridge/use-model-runner)。

## 大规模应用组织标准


Compose Bridge 支持自定义转换模板，这使得平台团队可以一次性编码组织标准，并在每次将 `compose.yaml` 文件转换为 Kubernetes 清单或其他格式时一致地应用它们。

开发人员继续编写标准的 Compose 文件。在转换过程中，Compose Bridge 运行你的自定义转换，并自动将所需的安全上下文、资源限制、标签和网络策略注入到输出清单中——无需开发人员了解或管理这些细节。

当你的需求发生变化时，只需在一个地方更新转换模板。每个团队在下次转换时都会获取这些更改，无需编辑单个 Compose 文件。

这种关注点分离使开发人员专注于应用程序配置，而平台团队通过转换层控制治理并执行策略。

要开始使用，请参阅[自定义 Compose Bridge](/compose/bridge/customize)。

## 下一步？

- [使用 Compose Bridge](/compose/bridge/usage)
- [探索如何自定义 Compose Bridge](/compose/bridge/customize)
