---
title: Docker Hub 上的不可变标签
description: 了解不可变标签以及它们如何帮助在 Docker Hub 上维护镜像版本一致性。
---

# Docker Hub 上的不可变标签

> **可用性：** Beta

不可变标签提供了一种确保特定镜像版本在发布到 Docker Hub 后保持不变的方法。此功能通过防止重要镜像版本被意外覆盖，帮助维护容器部署的一致性和可靠性。

## 什么是不可变标签？

不可变标签是一旦推送到 Docker Hub 后就无法覆盖或删除的镜像标签。这确保了镜像的特定版本在其整个生命周期中保持完全相同，提供：

- 版本一致性
- 可重现的构建
- 防止意外覆盖
- 更好的安全性和合规性

## 启用不可变标签

要为您的存储库启用不可变标签：

1. 登录到 [Docker Hub](https://hub.docker.com)。
2. 选择 **My Hub** > **Repositories**。
3. 选择要启用不可变标签的存储库。
4. 转到 **Settings** > **General**。
5. 在 **Tag mutability settings** 下，选择以下选项之一：
   - **All tags are mutable (Default)**：  
     标签可以更改以引用不同的镜像。这使您可以重新定位标签而无需创建新标签。
   - **All tags are immutable**：  
     创建后，标签无法更新为指向不同的镜像。这确保了一致性并防止意外更改。这包括 `latest` 标签。
   - **Specific tags are immutable**：  
     使用正则表达式值定义创建后无法更新的特定标签。
6. 选择 **Save**。

启用后，所有标签都将锁定到其特定镜像，确保每个标签始终指向相同的镜像版本且无法修改。

> [!NOTE]
> 此正则表达式实现遵循 [Go regexp 包](https://pkg.go.dev/regexp)，该包基于 RE2 引擎。有关更多信息，请访问 [RE2 正则表达式语法](https://github.com/google/re2/wiki/Syntax)。

## 使用不可变标签

启用不可变标签后：

- 您无法使用相同的标签名称推送新镜像
- 您必须为每个新镜像版本使用新的标签名称

要推送镜像，请为更新的镜像创建新标签并将其推送到存储库。
