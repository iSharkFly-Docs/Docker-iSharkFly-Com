---
title: 为扩展添加后端
description: 学习如何为扩展添加后端。
---

# 为扩展添加后端

您的扩展可以包含一个后端部分，前端可以与之交互。本页提供了有关为何以及如何添加后端的信息。

在开始之前，请确保您已安装最新版本的 [Docker Desktop](https://www.docker.com/products/docker-desktop/)。

> 提示
>
> 查看[快速入门指南](/extensions/extensions-sdk/quickstart)和 `docker extension init <my-extension>`。它们为您的扩展提供了更好的基础，因为它们更加最新并与您的 Docker Desktop 安装相关。

## 为什么要添加后端？

得益于 Docker Extensions SDK，大多数情况下您应该能够直接从[前端](/extensions/extensions-sdk/build/frontend-extension-tutorial#use-the-extension-apis-client)使用 Docker CLI 完成所需的操作。

尽管如此，在某些情况下，您可能需要为扩展添加后端。到目前为止，扩展构建者已经使用后端来：
- 在本地数据库中存储数据并通过 REST API 提供服务。
- 存储扩展状态，例如当按钮启动长时间运行的进程时，这样如果您离开扩展用户界面然后返回，前端可以继续之前的状态。

有关扩展后端的更多信息，请参阅[架构](/extensions/extensions-sdk/architecture/#the-backend)。

## 为扩展添加后端

如果您使用 `docker extension init` 命令创建扩展，则已经有了后端设置。否则，您必须首先创建一个包含代码的 `vm` 目录，并更新 Dockerfile 以容器化它。

以下是带有后端的扩展文件夹结构：

```bash
.
├── Dockerfile # (1)
├── Makefile
├── metadata.json
├── ui
    └── index.html
└── vm # (2)
    ├── go.mod
    └── main.go
```

1. 包含构建后端并将其复制到扩展容器文件系统所需的一切。
2. 包含扩展后端代码的源文件夹。

虽然您可以从空目录或从 `vm-ui extension` [示例](https://github.com/docker/extensions-sdk/tree/main/samples)开始，但强烈建议您从 `docker extension init` 命令开始，然后根据需要进行更改。

> [!TIP]
>
> `docker extension init` 生成 Go 后端。但您仍然可以将其用作自己扩展的起点，并使用任何其他语言，如 Node.js、Python、Java、.Net 或任何其他语言和框架。

在本教程中，后端服务只是公开一个返回 JSON 负载的路由，显示 "Hello"。

```json
{ "Message": "Hello" }
```

> [!IMPORTANT]
>
> 我们建议前端和后端通过套接字通信，在 Windows 上使用命名管道，而不是 HTTP。这可以防止与主机上运行的任何其他应用程序或容器发生端口冲突。此外，一些 Docker Desktop 用户在受限环境中运行，他们无法在机器上打开端口。在为后端选择语言和框架时，请确保它支持套接字连接。

<Tabs :tabs="[{label:'Go',value:'Go'},{label:'Node',value:'Node'},{label:'Python',value:'Python'},{label:'Java',value:'Java'},{label:'.NET',value:'.NET'}]" group-id="lang">

<TabItem value="Go">

```go
package main

import (
	"flag"
	"log"
	"net"
	"net/http"
	"os"

	"github.com/labstack/echo"
	"github.com/sirupsen/logrus"
)

func main() {
	var socketPath string
	flag.StringVar(&socketPath, "socket", "/run/guest/volumes-service.sock", "Unix domain socket to listen on")
	flag.Parse()

	os.RemoveAll(socketPath)

	logrus.New().Infof("Starting listening on %s\n", socketPath)
	router := echo.New()
	router.HideBanner = true

	startURL := ""

	ln, err := listen(socketPath)
	if err != nil {
		log.Fatal(err)
	}
	router.Listener = ln

	router.GET("/hello", hello)

	log.Fatal(router.Start(startURL))
}

func listen(path string) (net.Listener, error) {
	return net.Listen("unix", path)
}

func hello(ctx echo.Context) error {
	return ctx.JSON(http.StatusOK, HTTPMessageBody{Message: "hello world"})
}

type HTTPMessageBody struct {
	Message string
}
```

</TabItem>

<TabItem value="Node">

> [!IMPORTANT]
>
> 我们还没有 Node 的可用示例。[填写表单](https://docs.google.com/forms/d/e/1FAIpQLSdxJDGFJl5oJ06rG7uqtw1rsSBZpUhv_s9HHtw80cytkh2X-Q/viewform?usp=pp_url&entry.25798127=Node)
> 告诉我们您是否需要 Node 示例。

</TabItem>

<TabItem value="Python">

> [!IMPORTANT]
>
> 我们还没有 Python 的可用示例。[填写表单](https://docs.google.com/forms/d/e/1FAIpQLSdxJDGFJl5oJ06rG7uqtw1rsSBZpUhv_s9HHtw80cytkh2X-Q/viewform?usp=pp_url&entry.25798127=Python)
> 告诉我们您是否需要 Python 示例。

</TabItem>

<TabItem value="Java">

> [!IMPORTANT]
>
> 我们还没有 Java 的可用示例。[填写表单](https://docs.google.com/forms/d/e/1FAIpQLSdxJDGFJl5oJ06rG7uqtw1rsSBZpUhv_s9HHtw80cytkh2X-Q/viewform?usp=pp_url&entry.25798127=Java)
> 告诉我们您是否需要 Java 示例。

</TabItem>

<TabItem value=".NET">

> [!IMPORTANT]
>
> 我们还没有 .NET 的可用示例。[填写表单](https://docs.google.com/forms/d/e/1FAIpQLSdxJDGFJl5oJ06rG7uqtw1rsSBZpUhv_s9HHtw80cytkh2X-Q/viewform?usp=pp_url&entry.25798127=.Net)
> 告诉我们您是否需要 .NET 示例。

</TabItem>

</Tabs>

## 修改 Dockerfile

> [!NOTE]
>
> 使用 `docker extension init` 时，它会创建一个已经包含 Go 后端所需内容的 `Dockerfile`。

<Tabs :tabs="[{label:'Go',value:'Go'},{label:'Node',value:'Node'},{label:'Python',value:'Python'},{label:'Java',value:'Java'},{label:'.NET',value:'.NET'}]" group-id="lang">

<TabItem value="Go">

要在安装扩展时部署 Go 后端，您需要首先配置 `Dockerfile`，使其：
- 构建后端应用程序
- 将二进制文件复制到扩展的容器文件系统中
- 在容器启动时启动二进制文件，监听扩展套接字

> [!TIP]
> 
> 为了简化版本管理，您可以重用相同的镜像来构建前端、构建后端服务和打包扩展。

```dockerfile
# syntax=docker/dockerfile:1
FROM node:17.7-alpine3.14 AS client-builder
# ... build frontend application

# Build the Go backend
FROM golang:1.17-alpine AS builder
ENV CGO_ENABLED=0
WORKDIR /backend
RUN --mount=type=cache,target=/go/pkg/mod \
    --mount=type=cache,target=/root/.cache/go-build \
    --mount=type=bind,source=vm/.,target=. \
    go build -trimpath -ldflags="-s -w" -o bin/service

FROM alpine:3.15
# ... add labels and copy the frontend application

COPY --from=builder /backend/bin/service /
CMD /service -socket /run/guest-services/extension-allthethings-extension.sock
```

</TabItem>

<TabItem value="Node">

> [!IMPORTANT]
>
> 我们还没有 Node 的可用 Dockerfile。[填写表单](https://docs.google.com/forms/d/e/1FAIpQLSdxJDGFJl5oJ06rG7uqtw1rsSBZpUhv_s9HHtw80cytkh2X-Q/viewform?usp=pp_url&entry.25798127=Node)
> 告诉我们您是否需要 Node 的 Dockerfile。

</TabItem>

<TabItem value="Python">

> [!IMPORTANT]
>
> 我们还没有 Python 的可用 Dockerfile。[填写表单](https://docs.google.com/forms/d/e/1FAIpQLSdxJDGFJl5oJ06rG7uqtw1rsSBZpUhv_s9HHtw80cytkh2X-Q/viewform?usp=pp_url&entry.25798127=Python)
> 告诉我们您是否需要 Python 的 Dockerfile。

</TabItem>

<TabItem value="Java">

> [!IMPORTANT]
>
> 我们还没有 Java 的可用 Dockerfile。[填写表单](https://docs.google.com/forms/d/e/1FAIpQLSdxJDGFJl5oJ06rG7uqtw1rsSBZpUhv_s9HHtw80cytkh2X-Q/viewform?usp=pp_url&entry.25798127=Java)
> 告诉我们您是否需要 Java 的 Dockerfile。

</TabItem>

<TabItem value=".NET">

> [!IMPORTANT]
>
> 我们还没有 .Net 的可用 Dockerfile。[填写表单](https://docs.google.com/forms/d/e/1FAIpQLSdxJDGFJl5oJ06rG7uqtw1rsSBZpUhv_s9HHtw80cytkh2X-Q/viewform?usp=pp_url&entry.25798127=.Net)
> 告诉我们您是否需要 .Net 的 Dockerfile。

</TabItem>

</Tabs>

## 配置元数据文件

要在 Docker Desktop 的 VM 中启动扩展的后端服务，您必须在 `metadata.json` 文件的 `vm` 部分配置镜像名称。

```json
{
  "vm": {
    "image": "${DESKTOP_PLUGIN_IMAGE}"
  },
  "icon": "docker.svg",
  "ui": {
    ...
  }
}
```

有关 `metadata.json` 的 `vm` 部分的更多信息，请参阅[元数据](/extensions/extensions-sdk/architecture/metadata)。

> [!WARNING]
>
> 不要替换 `metadata.json` 文件中的 `${DESKTOP_PLUGIN_IMAGE}` 占位符。在安装扩展时，占位符会自动替换为正确的镜像名称。

## 从前端调用扩展后端

使用[高级前端扩展示例](/extensions/extensions-sdk/build/frontend-extension-tutorial)，我们可以调用扩展后端。

使用 Docker Desktop Client 对象，然后使用 `ddClient.extension.vm.service.get` 从后端服务调用 `/hello` 路由，该方法返回响应的主体。

<Tabs :tabs="[{label:'React',value:'React'},{label:'Vue',value:'Vue'},{label:'Angular',value:'Angular'},{label:'Svelte',value:'Svelte'}]" group-id="framework">

<TabItem value="React">

将 `ui/src/App.tsx` 文件替换为以下代码：

```tsx

// ui/src/App.tsx
import React, { useEffect, useState } from 'react';
import { createDockerDesktopClient } from "@docker/extension-api-client";

//obtain docker desktop extension client
const ddClient = createDockerDesktopClient();

export function App() {
  const [hello, setHello] = useState<string>();

  useEffect(() => {
    const getHello = async () => {
      const result = await ddClient.extension.vm?.service?.get('/hello');
      setHello(JSON.stringify(result));
    }
    getHello()
  }, []);

  return (
    <Typography>{hello}</Typography>
  );
}

```

</TabItem>

<TabItem value="Vue">

> [!IMPORTANT]
>
> 我们还没有 Vue 的示例。[填写表单](https://docs.google.com/forms/d/e/1FAIpQLSdxJDGFJl5oJ06rG7uqtw1rsSBZpUhv_s9HHtw80cytkh2X-Q/viewform?usp=pp_url&entry.1333218187=Vue)
> 告诉我们您是否需要 Vue 示例。

</TabItem>

<TabItem value="Angular">

> [!IMPORTANT]
>
> 我们还没有 Angular 的示例。[填写表单](https://docs.google.com/forms/d/e/1FAIpQLSdxJDGFJl5oJ06rG7uqtw1rsSBZpUhv_s9HHtw80cytkh2X-Q/viewform?usp=pp_url&entry.1333218187=Angular)
> 告诉我们您是否需要 Angular 示例。

</TabItem>

<TabItem value="Svelte">

> [!IMPORTANT]
>
> 我们还没有 Svelte 的示例。[填写表单](https://docs.google.com/forms/d/e/1FAIpQLSdxJDGFJl5oJ06rG7uqtw1rsSBZpUhv_s9HHtw80cytkh2X-Q/viewform?usp=pp_url&entry.1333218187=Svelte)
> 告诉我们您是否需要 Svelte 示例。

</TabItem>

</Tabs>

## 重新构建扩展并更新它

由于您已经修改了扩展的配置并在 Dockerfile 中添加了一个阶段，因此必须重新构建扩展。

```bash
docker build --tag=awesome-inc/my-extension:latest .
```

构建完成后，您需要更新它，如果还没有安装则需要安装它。

```bash
docker extension update awesome-inc/my-extension:latest
```

现在您可以在 Docker Desktop Dashboard 的**容器**视图中看到后端服务正在运行，并在需要调试时查看日志。

> [!TIP]
>
> 您可能需要在**设置**中打开**显示系统容器**选项才能看到后端容器正在运行。
> 有关更多信息，请参阅[显示扩展容器](/extensions/extensions-sdk/dev/test-debug#show-the-extension-containers)。

打开 Docker Desktop Dashboard 并选择**容器**选项卡。您应该看到显示来自后端服务调用的响应。

## 下一步？

- 学习如何[共享和发布您的扩展](/extensions/extensions-sdk/extensions/)。
- 了解更多关于扩展[架构](/extensions/extensions-sdk/architecture/)的信息。
