---
title: 创建简单扩展
description: 最小化前端扩展教程
---

# 创建简单扩展

要开始创建扩展，首先需要一个包含从扩展源代码到所需扩展特定文件等各种文件的目录。本页提供了有关如何设置基于纯 HTML 的最小化前端扩展的信息。

在开始之前，请确保您已安装最新版本的 [Docker Desktop](/desktop/release-notes)。

> 提示
>
> 如果您想为新扩展启动代码库，我们的[快速入门指南](/extensions/extensions-sdk/quickstart)和 `docker extension init <my-extension>` 为您的扩展提供了更好的基础。

## 扩展文件夹结构

在 `minimal-frontend` [示例文件夹](https://github.com/docker/extensions-sdk/tree/main/samples)中，您可以找到一个现成的示例，它代表基于 HTML 构建的 UI Extension。我们将在本教程中介绍此代码示例。

虽然您可以从空目录开始，但强烈建议您从下面的模板开始，然后根据需要进行相应的更改。

```bash
.
├── Dockerfile # (1)
├── metadata.json # (2)
└── ui # (3)
    └── index.html
```

1. 包含在 Docker Desktop 中构建和运行扩展所需的一切。
2. 提供有关扩展的信息（如名称、描述和版本）的文件。
3. 包含所有 HTML、CSS 和 JS 文件的源文件夹。还可以包含其他静态资产，如徽标和图标。有关构建 UI 的更多信息和指南，请参阅[设计和 UI 样式部分](/extensions/extensions-sdk/design/design-guidelines)。

## 创建 Dockerfile

至少，您的 Dockerfile 需要：

- [标签](/extensions/extensions-sdk/extensions/labels)，提供有关扩展、图标和截图的额外信息。
- 源代码，在本例中是位于 `ui` 文件夹中的 `index.html`。
- `metadata.json` 文件。

```Dockerfile
# syntax=docker/dockerfile:1
FROM scratch

LABEL org.opencontainers.image.title="Minimal frontend" \
    org.opencontainers.image.description="A sample extension to show how easy it's to get started with Desktop Extensions." \
    org.opencontainers.image.vendor="Awesome Inc." \
    com.docker.desktop.extension.api.version="0.3.3" \
    com.docker.desktop.extension.icon="https://www.docker.com/wp-content/uploads/2022/03/Moby-logo.png"

COPY ui ./ui
COPY metadata.json .
```

## 配置元数据文件

镜像文件系统的根目录需要一个 `metadata.json` 文件。

```json
{
  "ui": {
    "dashboard-tab": {
      "title": "Minimal frontend",
      "root": "/ui",
      "src": "index.html"
    }
  }
}
```

有关 `metadata.json` 的更多信息，请参阅[元数据](/extensions/extensions-sdk/architecture/metadata)。

## 构建扩展并安装它

现在您已经配置了扩展，您需要构建 Docker Desktop 将用于安装的扩展镜像。

```console
$ docker build --tag=awesome-inc/my-extension:latest .
```

这构建了一个标记为 `awesome-inc/my-extension:latest` 的镜像，您可以运行 `docker inspect awesome-inc/my-extension:latest` 来查看有关它的更多详细信息。

最后，您可以安装扩展并看到它出现在 Docker Desktop Dashboard 中。

```console
$ docker extension install awesome-inc/my-extension:latest
```

## 预览扩展

要在 Docker Desktop 中预览扩展，请在安装完成后关闭并重新打开 Docker Desktop Dashboard。

左侧菜单显示一个带有扩展名称的新选项卡。

## 下一步？

- 构建更[高级的前端](/extensions/extensions-sdk/build/frontend-extension-tutorial)扩展。
- 学习如何[测试和调试](/extensions/extensions-sdk/dev/test-debug)您的扩展。
- 学习如何[为您的扩展设置 CI](/extensions/extensions-sdk/dev/continuous-integration)。
- 了解更多关于扩展[架构](/extensions/extensions-sdk/architecture/)的信息。
