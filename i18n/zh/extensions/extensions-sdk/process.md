---
title: 构建和发布过程
description: 了解创建扩展的过程。
---

# 构建和发布过程

本文档的结构与你创建扩展时需要采取的步骤相匹配。

创建 Docker 扩展有两个主要部分：

1. 构建基础
2. 发布扩展

> [!NOTE]
>
> 你不需要付费来创建 Docker 扩展。[Docker 扩展 SDK](https://www.npmjs.com/package/@docker/extension-api-client) 根据 Apache 2.0 许可证授权，可以免费使用。任何人都可以创建新扩展并无约束地分享它们。
> 
> 对于每个扩展应如何授权也没有约束，这由你在创建新扩展时决定。

## 第一部分：构建基础

构建过程包括：

- 安装最新版本的 Docker Desktop。
- 设置包含文件的目录，包括扩展的源代码和所需的扩展特定文件。
- 创建 `Dockerfile` 以在 Docker Desktop 中构建、发布和运行你的扩展。
- 配置元数据文件，该文件在镜像文件系统的根目录中是必需的。
- 构建和安装扩展。

有关更多灵感，请参阅 [samples 文件夹](https://github.com/docker/extensions-sdk/tree/main/samples)中的其他示例。

> [!TIP]
>
> 在创建扩展时，请确保遵循[设计](/extensions/extensions-sdk/design/design-guidelines)和 [UI 样式](/extensions/extensions-sdk/design/)指南，以确保视觉一致性和[AA 级无障碍标准](https://www.w3.org/WAI/WCAG2AA-Conformance)。

## 第二部分：发布和分发你的扩展

> [!IMPORTANT]
>
> Docker 在审查市场安全性期间暂停了向 Docker 扩展市场提交新内容。你仍然可以更新现有扩展，私有市场扩展不受影响。如果你有其他问题，请联系 extensions@docker.com。

Docker Desktop 在扩展市场中显示已发布的扩展。扩展市场是一个精选空间，开发人员可以在这里发现扩展以改善他们的开发体验，并上传他们自己的扩展与世界分享。

如果你想在市场中发布你的扩展，请阅读[发布文档](/extensions/extensions-sdk/extensions/publish)。

> 已经构建了扩展？
>
> 使用[反馈表单](https://survey.alchemer.com/s3/7184948/Publishers-Feedback-Form)让我们了解你的体验。

## 下一步？

如果你想快速开始创建 Docker 扩展，请参阅[快速入门指南](/extensions/extensions-sdk/quickstart)。

或者，开始阅读"第一部分：构建"部分，以获取有关扩展创建过程每个步骤的更深入信息。
