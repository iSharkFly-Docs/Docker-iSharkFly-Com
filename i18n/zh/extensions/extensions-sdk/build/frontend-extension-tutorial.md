---
title: 创建高级前端扩展
description: 高级前端扩展教程
---

# 创建高级前端扩展

要开始创建扩展，首先需要一个包含从扩展源代码到所需扩展特定文件等各种文件的目录。本页提供了有关如何设置具有更高级前端的扩展的信息。

在开始之前，请确保您已安装最新版本的 [Docker Desktop](/desktop/release-notes)。

## 扩展文件夹结构

创建新扩展的最快方法是运行 `docker extension init my-extension`，如[快速入门](/extensions/extensions-sdk/quickstart)中所示。这将创建一个新目录 `my-extension`，其中包含一个完全功能的扩展。

> [!TIP]
>
> `docker extension init` 生成基于 React 的扩展。但您仍然可以将其用作自己扩展的起点，并使用任何其他前端框架，如 Vue、Angular、Svelte 等，甚至使用纯 JavaScript。

虽然您可以从空目录或从 `react-extension` [示例文件夹](https://github.com/docker/extensions-sdk/tree/main/samples)开始，但强烈建议您从 `docker extension init` 命令开始，然后根据需要进行更改。

```bash
.
├── Dockerfile # (1)
├── ui # (2)
│   ├── public # (3)
│   │   └── index.html
│   ├── src # (4)
│   │   ├── App.tsx
│   │   ├── index.tsx
│   ├── package.json
│   └── package-lock.lock
│   ├── tsconfig.json
├── docker.svg # (5)
└── metadata.json # (6)
```

1. 包含在 Docker Desktop 中构建和运行扩展所需的一切。
2. 包含前端应用程序源代码的高级文件夹。
3. 未编译或动态生成的资产存储在此处。这些可以是徽标或 robots.txt 文件等静态资产。
4. src 或源文件夹包含所有 React 组件、外部 CSS 文件以及导入到组件文件中的动态资产。
5. 在 Docker Desktop Dashboard 左侧菜单中显示的图标。
6. 提供有关扩展的信息（如名称、描述和版本）的文件。

## 修改 Dockerfile

> [!NOTE]
>
> 使用 `docker extension init` 时，它会创建一个已经包含 React 扩展所需内容的 `Dockerfile`。

创建扩展后，您需要配置 `Dockerfile` 以构建扩展并配置用于填充 Marketplace 中扩展卡片的标签。以下是 React 扩展的 `Dockerfile` 示例：

<Tabs :tabs="[{label:'React',value:'React'},{label:'Vue',value:'Vue'},{label:'Angular',value:'Angular'},{label:'Svelte',value:'Svelte'}]" group-id="framework">

<TabItem value="React">

```Dockerfile
# syntax=docker/dockerfile:1
FROM --platform=$BUILDPLATFORM node:18.9-alpine3.15 AS client-builder
WORKDIR /ui
# cache packages in layer
COPY ui/package.json /ui/package.json
COPY ui/package-lock.json /ui/package-lock.json
RUN --mount=type=cache,target=/usr/src/app/.npm \
    npm set cache /usr/src/app/.npm && \
    npm ci
# install
COPY ui /ui
RUN npm run build

FROM alpine
LABEL org.opencontainers.image.title="My extension" \
    org.opencontainers.image.description="Your Desktop Extension Description" \
    org.opencontainers.image.vendor="Awesome Inc." \
    com.docker.desktop.extension.api.version="0.3.3" \
    com.docker.desktop.extension.icon="https://www.docker.com/wp-content/uploads/2022/03/Moby-logo.png" \
    com.docker.extension.screenshots="" \
    com.docker.extension.detailed-description="" \
    com.docker.extension.publisher-url="" \
    com.docker.extension.additional-urls="" \
    com.docker.extension.changelog=""

COPY metadata.json .
COPY docker.svg .
COPY --from=client-builder /ui/build ui

```
> 注意
>
> 在示例 Dockerfile 中，您可以看到镜像标签 `com.docker.desktop.extension.icon` 设置为图标 URL。Extensions Marketplace 会在不安装扩展的情况下显示此图标。Dockerfile 还包含 `COPY docker.svg .` 以将图标文件复制到镜像中。这第二个图标文件用于在扩展安装后在 Dashboard 中显示扩展 UI。

</TabItem>

<TabItem value="Vue">

> [!IMPORTANT]
>
> 我们还没有 Vue 的可用 Dockerfile。[填写表单](https://docs.google.com/forms/d/e/1FAIpQLSdxJDGFJl5oJ06rG7uqtw1rsSBZpUhv_s9HHtw80cytkh2X-Q/viewform?usp=pp_url&entry.1333218187=Vue)
> 告诉我们您是否需要 Vue 的 Dockerfile。

</TabItem>

<TabItem value="Angular">

> [!IMPORTANT]
>
> 我们还没有 Angular 的可用 Dockerfile。[填写表单](https://docs.google.com/forms/d/e/1FAIpQLSdxJDGFJl5oJ06rG7uqtw1rsSBZpUhv_s9HHtw80cytkh2X-Q/viewform?usp=pp_url&entry.1333218187=Angular)
> 告诉我们您是否需要 Angular 的 Dockerfile。

</TabItem>

<TabItem value="Svelte">

> [!IMPORTANT]
>
> 我们还没有 Svelte 的可用 Dockerfile。[填写表单](https://docs.google.com/forms/d/e/1FAIpQLSdxJDGFJl5oJ06rG7uqtw1rsSBZpUhv_s9HHtw80cytkh2X-Q/viewform?usp=pp_url&entry.1333218187=Svelte)
> 告诉我们您是否需要 Svelte 的 Dockerfile。

</TabItem>

</Tabs>

## 配置元数据文件

为了在 Docker Desktop 中为扩展添加选项卡，您必须在扩展目录根目录的 `metadata.json` 文件中进行配置。

```json
{
  "icon": "docker.svg",
  "ui": {
    "dashboard-tab": {
      "title": "UI Extension",
      "root": "/ui",
      "src": "index.html"
    }
  }
}
```

`title` 属性是在 Docker Desktop Dashboard 左侧菜单中显示的扩展名称。
`root` 属性是系统用于在主机上部署的扩展容器文件系统中前端应用程序的路径。
`src` 属性是 `root` 文件夹中前端应用程序的 HTML 入口点的路径。

有关 `metadata.json` 的 `ui` 部分的更多信息，请参阅[元数据](/extensions/extensions-sdk/architecture/metadata#ui-section)。

## 构建扩展并安装它

现在您已经配置了扩展，您需要构建 Docker Desktop 将用于安装的扩展镜像。

```bash
docker build --tag=awesome-inc/my-extension:latest .
```

这构建了一个标记为 `awesome-inc/my-extension:latest` 的镜像，您可以运行 `docker inspect awesome-inc/my-extension:latest` 来查看有关它的更多详细信息。

最后，您可以安装扩展并看到它出现在 Docker Desktop Dashboard 中。

```bash
docker extension install awesome-inc/my-extension:latest
```

## 使用 Extension APIs 客户端

要使用 Extension APIs 并在 Docker Desktop 中执行操作，扩展必须首先导入 `@docker/extension-api-client` 库。要安装它，请运行以下命令：

```bash
npm install @docker/extension-api-client
```

然后调用 `createDockerDesktopClient` 函数创建一个客户端对象来调用 Extension APIs。

```js
import { createDockerDesktopClient } from '@docker/extension-api-client';

const ddClient = createDockerDesktopClient();
```

使用 Typescript 时，您还可以将 `@docker/extension-api-client-types` 安装为开发依赖项。这将为您提供 Extension APIs 的类型定义和 IDE 中的自动完成。

```bash
npm install @docker/extension-api-client-types --save-dev
```

例如，您可以使用 `docker.cli.exec` 函数通过 `docker ps --all` 命令获取所有容器的列表，并在表格中显示结果。

<Tabs :tabs="[{label:'React',value:'React'},{label:'Vue',value:'Vue'},{label:'Angular',value:'Angular'},{label:'Svelte',value:'Svelte'}]" group-id="framework">

<TabItem value="React">

将 `ui/src/App.tsx` 文件替换为以下代码：

```tsx

// ui/src/App.tsx
import React, { useEffect } from 'react';
import {
  Paper,
  Stack,
  Table,
  TableBody,
  TableCell,
  TableContainer,
  TableHead,
  TableRow,
  Typography
} from "@mui/material";
import { createDockerDesktopClient } from "@docker/extension-api-client";

//obtain docker desktop extension client
const ddClient = createDockerDesktopClient();

export function App() {
  const [containers, setContainers] = React.useState<any[]>([]);

  useEffect(() => {
    // List all containers
    ddClient.docker.cli.exec('ps', ['--all', '--format', '"{{json .}}"']).then((result) => {
      // result.parseJsonLines() parses the output of the command into an array of objects
      setContainers(result.parseJsonLines());
    });
  }, []);

  return (
    <Stack>
      <Typography data-testid="heading" variant="h3" role="title">
        Container list
      </Typography>
      <Typography
      data-testid="subheading"
      variant="body1"
      color="text.secondary"
      sx={{ mt: 2 }}
    >
      Simple list of containers using Docker Extensions SDK.
      </Typography>
      <TableContainer sx={{mt:2}}>
        <Table>
          <TableHead>
            <TableRow>
              <TableCell>Container id</TableCell>
              <TableCell>Image</TableCell>
              <TableCell>Command</TableCell>
              <TableCell>Created</TableCell>
              <TableCell>Status</TableCell>
            </TableRow>
          </TableHead>
          <TableBody>
            {containers.map((container) => (
              <TableRow
                key={container.ID}
                sx={{ '&:last-child td, &:last-child th': { border: 0 } }}
              >
                <TableCell>{container.ID}</TableCell>
                <TableCell>{container.Image}</TableCell>
                <TableCell>{container.Command}</TableCell>
                <TableCell>{container.CreatedAt}</TableCell>
                <TableCell>{container.Status}</TableCell>
              </TableRow>
            ))}
          </TableBody>
        </Table>
      </TableContainer>
    </Stack>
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

## 对前端代码强制执行的策略

扩展 UI 代码在单独的 electron 会话中渲染，没有初始化 node.js 环境，也无法直接访问 electron APIs。

这是为了限制对整个 Docker Dashboard 可能产生的意外副作用。

扩展 UI 代码无法执行特权任务，例如对系统进行更改或生成子进程，除非使用扩展框架提供的 SDK APIs。
扩展 UI 代码也只能通过扩展 SDK APIs 与 Docker Desktop 进行交互，例如导航到 Dashboard 中的各个位置。

扩展 UI 部分彼此隔离，扩展 UI 代码在每个扩展的自己的会话中运行。扩展无法访问其他扩展的会话数据。

`localStorage` 是浏览器 Web 存储的一种机制。它允许用户将数据以键值对的形式保存在浏览器中以供以后使用。`localStorage` 在浏览器（扩展窗格）关闭时不会清除数据。这使其非常适合在导航离开扩展到 Docker Desktop 的其他部分时持久化数据。

如果您的扩展使用 `localStorage` 存储数据，在 Docker Desktop 中运行的其他扩展无法访问您扩展的本地存储。扩展的本地存储即使在 Docker Desktop 停止或重新启动后也会保留。当扩展升级时，其本地存储会保留，而当卸载时，其本地存储会被完全删除。

## 重新构建扩展并更新它

由于您已经修改了扩展的代码，因此必须再次构建扩展。

```console
$ docker build --tag=awesome-inc/my-extension:latest .
```

构建完成后，您需要更新它。

```console
$ docker extension update awesome-inc/my-extension:latest
```

现在您可以在 Docker Desktop Dashboard 的容器选项卡中看到后端服务正在运行，并在需要调试时查看日志。

> [!TIP]
>
> 您可以启用[热重载](/extensions/extensions-sdk/dev/test-debug#hot-reloading-whilst-developing-the-ui)以避免每次更改时都需要重新构建扩展。

## 下一步？

- 为您的扩展添加[后端](/extensions/extensions-sdk/build/backend-extension-tutorial)。
- 学习如何[测试和调试](/extensions/extensions-sdk/dev/test-debug)您的扩展。
- 学习如何[为您的扩展设置 CI](/extensions/extensions-sdk/dev/continuous-integration)。
- 了解更多关于扩展[架构](/extensions/extensions-sdk/architecture/)的信息。
- 有关构建 UI 的更多信息和指南，请参阅[设计和 UI 样式部分](/extensions/extensions-sdk/design/design-guidelines)。
- 如果您想为扩展设置用户身份验证，请参阅[身份验证](/extensions/extensions-sdk/guides/oauth2-flow)。
