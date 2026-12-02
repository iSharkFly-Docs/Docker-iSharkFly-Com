---
title: 快速入门
description: 有关如何快速构建扩展的指南
---

# 快速入门

按照本指南开始创建基本的 Docker 扩展。快速入门指南会自动为你生成样板文件。

## 前提条件

- [Docker Desktop](/desktop/release-notes)
- [NodeJS](https://nodejs.org/)
- [Go](https://go.dev/dl/)

> [!NOTE]
>
> 只有当你按照快速入门指南创建扩展时才需要 NodeJS 和 Go。它使用 `docker extension init` 命令自动生成样板文件。此命令使用基于 ReactJS 和 Go 应用程序的模板。

在 Docker Desktop 设置中，确保你可以安装正在开发的扩展。你可能需要导航到 Docker Desktop 设置中的 **扩展** 选项卡，并取消选择 **仅允许通过 Docker 市场分发的扩展**。

## 步骤一：设置目录

要设置目录，请使用 `init` 子命令并为扩展提供名称。

```console
$ docker extension init <my-extension>
```

该命令会询问一系列关于你的扩展的问题，例如其名称、描述和 Hub 仓库的名称。这有助于 CLI 为你生成一组样板文件以开始使用。它将样板文件存储在 `my-extension` 目录中。

自动生成的扩展包含：

- `backend` 文件夹中的 Go 后端服务，它在套接字上监听。它有一个端点 `/hello`，返回 JSON 负载。
- `frontend` 文件夹中的 React 前端，可以调用后端并输出后端的响应。

有关构建 UI 的更多信息和指南，请参阅[设计和 UI 样式部分](/extensions/extensions-sdk/design/design-guidelines)。

## 步骤二：构建扩展

要构建扩展，请移动到新创建的目录并运行：

```console
$ docker build -t <name-of-your-extension> .
```

`docker build` 构建扩展并生成与所选 Hub 仓库同名的镜像。例如，如果你在以下问题中输入 `john/my-extension` 作为答案：

```console
? Hub repository (eg. namespace/repository on hub): john/my-extension`
```

`docker build` 生成名为 `john/my-extension` 的镜像。

## 步骤三：安装和预览扩展

要在 Docker Desktop 中安装扩展，请运行：

```console
$ docker extension install <name-of-your-extension>
```

要在 Docker Desktop 中预览扩展，安装完成后，你应该在 **扩展** 菜单下看到一个 **快速入门** 项。选择此项将打开扩展的前端。

> [!TIP]
>
> 在 UI 开发期间，使用热重载来测试你的更改而不重建整个扩展是很有帮助的。有关更多信息，请参阅[在开发 UI 时预览](/extensions/extensions-sdk/dev/test-debug#hot-reloading-whilst-developing-the-ui)。

你可能还想检查属于扩展的容器。默认情况下，扩展容器在 Docker 仪表板中是隐藏的。你可以在 **设置** 中更改此设置，有关更多信息，请参阅[如何显示扩展容器](/extensions/extensions-sdk/dev/test-debug#show-the-extension-containers)。

## 步骤四：提交并将扩展发布到市场

> [!IMPORTANT]
>
> Docker 在审查市场安全性期间暂停了向 Docker 扩展市场提交新内容。你仍然可以更新现有扩展，私有市场扩展不受影响。如果你有其他问题，请联系 extensions@docker.com。

如果你想让所有 Docker Desktop 用户都可以使用你的扩展，可以提交它以在市场中发布。有关更多信息，请参阅[发布](/extensions/extensions-sdk/extensions/)。

## 清理

要删除扩展，请运行：

```console
$ docker extension rm <name-of-your-extension>
```

## 下一步

- 为你的扩展构建更[高级的前端](/extensions/extensions-sdk/build/frontend-extension-tutorial)。
- 了解如何[测试和调试](/extensions/extensions-sdk/dev/test-debug)你的扩展。
- 了解如何[为扩展设置 CI](/extensions/extensions-sdk/dev/continuous-integration)。
- 了解有关扩展[架构](/extensions/extensions-sdk/architecture/)的更多信息。
- 了解有关[设计 UI](/extensions/extensions-sdk/design/design-guidelines) 的更多信息。
