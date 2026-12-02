---
title: Docker Compose 的历史与发展
description: 探索 Docker Compose 从 v1 到 v5 的演变，包括 CLI 变化、YAML 版本控制和 Compose 规范。
---

# Docker Compose 的历史与发展

本页提供：
 - Docker Compose CLI 开发的简要历史
 - 构成 Compose v1、v2 和 v5 的主要版本和文件格式的清晰说明
 - Compose v1、v2 和 v5 之间的主要区别

## 简介

![显示 Compose v1、Compose v2 和 Compose v5 之间主要区别的图像](/assets/compose/images/v1-versus-v2-versus-v5.png)

上图突出显示了 Docker Compose v1、v2 和 v5 之间的关键区别。如今，支持的 Docker Compose CLI 版本是 Compose v2 和 Compose v5，两者都由 [Compose 规范](/reference/compose-file/)定义。

该图提供了文件格式、命令行语法和支持的顶层元素的高级比较。以下部分将更详细地介绍这些内容。

### Docker Compose CLI 版本控制

Compose v1 于 2014 年首次发布。它使用 Python 编写，并通过 `docker-compose` 调用。
通常，Compose v1 项目在 `compose.yaml` 文件中包含一个顶层 `version` 元素，其值范围从 `2.0` 到 `3.8`，这些值指的是特定的[文件格式](#compose-file-format-versioning)。

Compose v2 于 2020 年宣布，使用 Go 编写，并通过 `docker compose` 调用。
与 v1 不同，Compose v2 忽略 `compose.yaml` 文件中的 `version` 顶层元素，完全依赖 Compose 规范来解释文件。

Compose v5 于 2025 年发布，在功能上与 Compose v2 相同。其主要区别是引入了官方 [Go SDK](/compose/compose-sdk)。这个 SDK 提供了一个全面的 API，让你可以直接在应用程序中集成 Compose 功能，允许你加载、验证和管理多容器环境，而无需依赖 Compose CLI。为了避免与标记为"v2"和"v3"的旧版 Compose 文件格式混淆，版本编号直接跳到了 v5。

### Compose 文件格式版本控制

Docker Compose CLI 由特定的文件格式定义。

Compose v1 发布了三个主要版本的 Compose 文件格式：
- 2014 年 Compose 1.0.0 发布了 Compose 文件格式 1
- 2016 年 Compose 1.6.0 发布了 Compose 文件格式 2.x
- 2017 年 Compose 1.10.0 发布了 Compose 文件格式 3.x

Compose 文件格式 1 与所有后续格式有很大不同，因为它缺少顶层 `services` 键。
它的使用是历史性的，以这种格式编写的文件无法在 Compose v2 或 v5 中运行。

Compose 文件格式 2.x 和 3.x 彼此非常相似，但后者引入了许多针对 Swarm 部署的新选项。

为了解决围绕 Compose CLI 版本控制、Compose 文件格式版本控制以及功能平等（取决于是否使用 Swarm 模式）的混淆，文件格式 2.x 和 3.x 被合并到 [Compose 规范](/reference/compose-file/)中。

Compose v2 和 v5 使用 Compose 规范进行项目定义。与之前的文件格式不同，Compose 规范是滚动更新的，并使 `version` 顶层元素成为可选的。Compose v2 和 v5 还使用可选规范 - [Deploy](/reference/compose-file/deploy)、[Develop](/reference/compose-file/develop) 和 [Build](/reference/compose-file/build)。

为了使迁移更容易，Compose v2 和 v5 对 Compose 文件格式 2.x/3.x 和 Compose 规范之间已弃用或更改的某些元素具有向后兼容性。

## 下一步？

- [Compose 工作原理](/compose/intro/compose-application-model)
- [Compose 规范参考](/reference/compose-file/)
