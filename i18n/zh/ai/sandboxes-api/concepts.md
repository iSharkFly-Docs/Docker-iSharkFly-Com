---
title: Docker Sandboxes API 概念
description: 了解 kit 和镜像如何定义云沙箱，如何连接到它，以及如何在其整个生命周期中管理资源。
---

# Docker Sandboxes API 概念

应用程序使用 Docker Sandboxes API 创建沙箱、连接到它们并跟踪其状态。为您的沙箱选择环境，然后了解如何在其整个生命周期中使用其资源。

## Kit 和沙箱镜像

沙箱 kit 为代理或工具定义环境，包括其镜像、设置、网络规则和凭据要求。SDK 捆绑了一个可以按名称启动的 kit 目录。使用其他来源的 kit 需要为 API 准备其内容。

您还可以从容器镜像创建沙箱。根据您想自己配置多少环境来选择来源：

| 来源 | 它提供什么 | 如何创建沙箱 |
| --- | --- | --- |
| [捆绑的 kit](#bundled-kits) | SDK 目录中包含的镜像引用和配置 | `client.kits.launch('shell')` |
| 自定义 kit | 由您单独获取的 kit 定义的环境 | 使用[准备好的 kit 工件](#supply-kit-artifacts)调用 `client.create()` |
| 仓库镜像 (`imageRef`) | 与您自己的沙箱设置一起使用的容器镜像 | `client.create({ imageRef: 'ubuntu:24.04', resources: 'small' })` |
| 镜像资源 (`image`) | 已为 Cloud Sandboxes 准备好的镜像，包括其计算设置 | `client.create({ image: 'images/<uid>' })` |

`imageRef` 值是仓库中的镜像名称。`image` 值是 Sandboxes API 返回的资源名称。当您使用 `image` 时，省略 `resources`，因为镜像资源提供其计算设置。

这些创建方法不会等待沙箱运行。在运行命令之前，请参阅[等待操作完成](#wait-for-an-action-to-finish)。

### 捆绑的 kit

npm 包包含以下 kit 定义和支持文件。通过其短名称（如 `shell`）启动捆绑的 kit：

| Kit 名称 | 环境 |
| --- | --- |
| `shell` | 用于运行您自己命令的 shell 环境 |
| `claude` | Claude Code |
| `codex` | Codex |
| `cursor` | Cursor |
| `devin` | Devin |
| `docker-agent` | Docker Agent |
| `gemini` | Gemini CLI |
| `opencode` | OpenCode |

例如，`client.kits.launchAndWait('shell')` 创建一个 shell 沙箱并等待它运行。kit 启动助手默认使用 `small` 计算，具有两个 CPU 和 4 GiB 内存。请参阅[计算规格](/ai/sandboxes-api/limits#compute-sizes)选择不同的规格。

捆绑的 kit 与 SDK 版本绑定。调用 `client.kits.list()` 查看您安装版本中的目录。kit 定义包含在 npm 包中，因此 SDK 不会从仓库下载它们。Cloud Sandboxes 会根据需要拉取其引用的容器镜像。

要运行 AI 代理，请提供其模型提供商的凭据，例如 Claude Code 的 Anthropic API 密钥。请参阅[验证代理](/ai/sandboxes-api/authentication#authenticate-agents)。`shell` kit 运行命令不需要提供商密钥。

## 资源名称

使用资源返回的 `name` 在后续请求中引用它。沙箱名称的形式为 `sandboxes/<uid>`。在读取或删除它时，传递完整的名称，包括 `sandboxes/` 前缀。

服务器分配名称，该名称在资源的整个生命周期内保持不变。可选的 `displayName` 是您可以更改的标签，而不会更改资源的身份。

## 等待操作完成

在向沙箱发送命令之前，等待它运行。在 SDK 中，`client.kits.launchAndWait()` 创建捆绑 kit 的沙箱并等待它运行。如果您使用 `client.create()` 或 `client.kits.launch()`，请在返回的沙箱上调用 `waitUntilRunning()` 并使用结果来运行命令。

对于直接 API 请求，HTTP 202 表示操作已被接受且仍在进行中。反复读取资源直到它达到您需要的状态。

沙箱创建可以在您的客户端停止等待后继续。再次读取沙箱以检查其状态，如果失败则检查其 `failure` 字段。请参阅[错误和重试](/ai/sandboxes-api/errors)了解如何恢复。

删除也可能需要时间。当沙箱正在被删除时 API 返回 HTTP 202，删除完成时返回 HTTP 204。删除后，授权的读取返回 `notFound`。

### 等待 kit 设置

`waitUntilRunning()` 和 `kits.launchAndWait()` 等待沙箱达到 `running` 状态。Kit 设置命令（如安装工具或克隆仓库）此时可能仍在运行。

SDK 不提供等待所有 kit 设置完成的助手。如果您的应用程序依赖于该设置，请在开始工作之前添加就绪检查。您检查什么取决于 kit 和任务——例如，仓库克隆完成后写入的完成标记，或服务的成功健康检查。

在检查之间添加延迟和超时进行轮询，以便在设置失败时应用程序停止等待。

## 管理和沙箱端点

创建沙箱和在其中运行命令使用不同的端点：

| 端点 | 用于 |
| --- | --- |
| `https://connect.docker.com/sandboxes` 的管理 API | 创建、检查和删除沙箱以及管理相关资源。 |
| 返回的 `core.endpoint.uri` 的沙箱 API | 在该沙箱内运行进程以及读取或写入文件。 |

SDK 从这些基础 URL 构建请求 URL。如果您直接发出 HTTP 请求，请将 `/v1` 路由附加到基础 URL，保留任何现有路径。例如，管理路由 `/v1/sandboxes` 变为 `https://connect.docker.com/sandboxes/v1/sandboxes`。

每个沙箱端点都需要一个授予该沙箱访问权限的令牌。当您使用沙箱的进程或文件方法时，SDK 会获取此令牌。有关详细信息，请参阅[身份验证和授权](/ai/sandboxes-api/authentication)。

当沙箱的运行时更改时，其端点可能会更改。在重新连接之前再次读取沙箱资源以获取其端点。

## 从列表中读取所有结果

列表请求一次返回一页结果。要检索下一页，请将响应的 `nextPageToken` 作为下一个请求的 `pageToken` 传递。保持相同的页面大小、过滤器和排序。继续直到 `nextPageToken` 为空，即使页面包含的项目少于您请求的数量。

Cloud 沙箱、镜像、快照、卷和密钥列表的默认页面大小为 25。您可以请求每页最多 100 个项目。

## 选择支持的云选项

Cloud 支持 kit、沙箱超时、存储的密钥和卷附件，取决于账户权限和功能可用性。例如，必须为您的账户启用卷访问。SDK 方法的存在并不保证您的账户可以使用它。

## 提供 kit 工件

要使用捆绑目录之外的 kit，您的应用程序必须在调用 `client.create()` 之前加载和准备其内容。npm SDK 不会从仓库获取 kit。其 `kits.launch()` 和 `kits.launchAndWait()` 助手仅接受捆绑的 kit 名称。

例如，[Hermes agent kit](https://hub.docker.com/r/sbx/hermes-agent-kit) 发布为 `docker.io/sbx/hermes-agent-kit:latest`。要通过 SDK 使用它，您需要 SDK 之外的代码，将 kit 定义及其支持文件加载到 API 接受的序列化 [v2 工件格式](https://github.com/docker/sbx-kits-contrib/blob/v0.17.0/spec/types.go)中。

这里描述的 kit 工件使用 v2 格式。`kits` 数组包含一个沙箱 kit 和任何向其添加配置的 mixin。有关详细信息，请参阅 [v2 kit 参考](/ai/sandboxes/customize/kits-v2)。捆绑的启动助手为其目录中的 kit 准备相同的输入。

将 kit 的源引用和准备好的工件字节传递给 `client.create()`：

```typescript
function createFromKit(reference: string, artifactBytes: Uint8Array) {
  return client.create({
    resources: 'small',
    kits: [
      {
        artifact: {
          ref: { ref: reference, kind: 'sandbox' },
          inline: artifactBytes,
        },
      },
    ],
  });
}
```

`ref` 标识 kit 的来源。它不会触发仓库拉取。`inline` 值包含序列化的工件作为 `Uint8Array`，包括 kit 的文件内容。原始的 `spec.yaml`、ZIP 文件和 OCI 清单不是此字段的有效输入。

要通过仓库引用启动公共 kit 而无需编写加载代码，请使用 [Docker Agentic Platform 控制台](/agentic-platform/kits#run-a-kit-by-reference)。
