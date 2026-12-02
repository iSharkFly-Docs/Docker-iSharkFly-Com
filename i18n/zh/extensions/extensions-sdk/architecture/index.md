---
title: 扩展架构
description: Docker 扩展架构
---

# 扩展架构

扩展是在 Docker Desktop 内部运行的应用程序。它们被打包为 Docker 镜像，通过 Docker Hub 分发，并由用户通过 Docker Desktop 仪表板中的市场或 Docker 扩展 CLI 安装。

扩展可以由三个（可选）组件组成：
- 前端（或用户界面）：在 Docker Desktop 仪表板的选项卡中显示的 Web 应用程序
- 后端：在 Docker Desktop 虚拟机中运行的一个或多个容器化服务
- 可执行文件：Docker Desktop 在安装扩展时复制到主机上的 Shell 脚本或二进制文件

![扩展的三个组件概述](/assets/extensions/extensions-sdk/architecture/images/extensions-architecture.png?w=600h=400)

扩展不一定需要具有所有这些组件，但至少需要其中一个，具体取决于扩展功能。
要配置和运行这些组件，Docker Desktop 使用 `metadata.json` 文件。有关更多详细信息，请参阅[元数据](/extensions/extensions-sdk/architecture/metadata)部分。

## 前端

前端基本上是由 HTML、Javascript 和 CSS 构成的 Web 应用程序。它可以使用简单的 HTML 文件、一些原生 Javascript 或任何前端框架（如 React 或 Vue.js）构建。

当 Docker Desktop 安装扩展时，它会从扩展镜像中提取 UI 文件夹，如 `metadata.json` 中的 `ui` 部分所定义。有关更多详细信息，请参阅 [ui 元数据部分](/extensions/extensions-sdk/architecture/metadata#ui-section)。

每次用户点击 **扩展** 选项卡时，Docker Desktop 都会初始化扩展的 UI，就像第一次一样。当他们离开选项卡时，UI 本身及其启动的所有子进程（如果有）都会被终止。

前端可以通过[扩展 SDK](https://www.npmjs.com/package/@docker/extension-api-client) 调用 `docker` 命令、与扩展后端通信或调用部署在主机上的扩展可执行文件。

> [!TIP]
>
> `docker extension init` 生成一个基于 React 的扩展。但你仍然可以将其用作自己扩展的起点，并使用任何其他前端框架，如 Vue、Angular、Svelte 等，甚至保持使用原生 Javascript。

了解有关为扩展[构建前端](/extensions/extensions-sdk/build/frontend-extension-tutorial)的更多信息。

## 后端

除了前端应用程序，扩展还可以包含一个或多个后端服务。在大多数情况下，扩展不需要后端，功能可以仅通过 SDK 调用 docker 命令来实现。但是，在某些情况下，扩展需要后端服务，例如：
- 运行必须比前端存活更长的长期运行进程
- 在本地数据库中存储数据并通过 REST API 提供服务
- 存储扩展状态，例如当按钮启动长期运行的进程时，这样如果你离开扩展并返回，前端可以从中断的地方继续
- 访问 Docker Desktop 虚拟机中的特定资源，例如通过在 compose 文件中挂载文件夹

> [!TIP]
>
> `docker extension init` 生成一个 Go 后端。但你仍然可以将其用作自己扩展的起点，并使用任何其他语言，如 Node.js、Python、Java、.Net 或任何其他语言和框架。

通常，后端由在 Docker Desktop 虚拟机中运行的一个容器组成。在内部，Docker Desktop 创建一个 Docker Compose 项目，从 `metadata.json` 的 `vm` 部分的 `image` 选项创建容器，并将其附加到 Compose 项目。有关更多详细信息，请参阅 [`vm` 元数据部分](/extensions/extensions-sdk/architecture/metadata#vm-section)。

在某些情况下，可以使用 `compose.yaml` 文件而不是 `image`。当后端容器需要更多特定选项时，这很有用，例如挂载卷或请求无法仅用 Docker 镜像表达的[能力](https://docs.docker.com/engine/reference/run/#runtime-privilege-and-linux-capabilities)。`compose.yaml` 文件还可用于添加扩展所需的多个容器，如数据库或消息代理。
请注意，如果 Compose 文件定义了多个服务，SDK 只能联系其中的第一个。

> [!NOTE]
>
> 在某些情况下，从后端与 Docker Engine 交互也很有用。
> 请参阅[如何从后端使用 Docker 套接字](/extensions/extensions-sdk/guides/use-docker-socket-from-backend)。

为了与后端通信，扩展 SDK 提供了[函数](/extensions/extensions-sdk/dev/api/backend#get)以从前端发出 `GET`、`POST`、`PUT`、`HEAD` 和 `DELETE` 请求。在底层，通信通过套接字或命名管道完成，具体取决于操作系统。如果后端正在监听端口，则很难防止与主机上或已在容器中运行的其他应用程序发生冲突。此外，一些用户在受限环境中运行 Docker Desktop，他们无法在其机器上打开端口。

![后端和前端通信](/assets/extensions/extensions-sdk/architecture/images/extensions-arch-2.png?w=500h=300)

最后，后端可以使用任何技术构建，只要它可以在容器中运行并在套接字上监听。

了解有关为扩展[添加后端](/extensions/extensions-sdk/build/backend-extension-tutorial)的更多信息。

## 可执行文件

除了前端和后端，扩展还可以包含可执行文件。可执行文件是在安装扩展时安装在主机上的二进制文件或 Shell 脚本。前端可以[使用扩展 SDK](/extensions/extensions-sdk/dev/api/backend#invoke-an-extension-binary-on-the-host) 调用它们。

当扩展需要与第三方 CLI 工具（如 AWS、`kubectl` 等）交互时，这些可执行文件很有用。
随扩展一起提供这些可执行文件可确保 CLI 工具始终以正确的版本在用户的机器上可用。

当 Docker Desktop 安装扩展时，它会将可执行文件复制到主机上，如 `metadata.json` 中的 `host` 部分所定义。有关更多详细信息，请参阅 [`host` 元数据部分](/extensions/extensions-sdk/architecture/metadata#host-section)。

![可执行文件和前端通信](/assets/extensions/extensions-sdk/architecture/images/extensions-arch-3.png?w=250h=300)

但是，由于它们在用户的机器上执行，因此它们必须可用于它们运行的平台。
例如，如果你想提供 `kubectl` 可执行文件，你需要为 Windows、Mac 和 Linux 提供不同的版本。多架构镜像还需要包含为正确架构（AMD / ARM）构建的二进制文件。


有关更多详细信息，请参阅 [host 元数据部分](/extensions/extensions-sdk/architecture/metadata#host-section)。

了解如何[调用主机二进制文件](/extensions/extensions-sdk/guides/invoke-host-binaries)。
