---
title: DMR 快速入门
description: 如何安装、启用和使用 Docker Model Runner 来管理和运行 AI 模型。
---

# DMR 快速入门

Docker Model Runner（DMR）让您可以使用 Docker 在本地运行和管理 AI 模型。本页面向您展示如何启用 DMR、拉取和运行模型、配置模型设置以及发布自定义模型。

## 启用 Docker Model Runner

您可以使用 Docker Desktop 或 Docker Engine 启用 DMR。根据您的设置按照以下说明操作。

### Docker Desktop

1. 在设置视图中，转到 **AI** 选项卡。
1. 选择 **Enable Docker Model Runner** 设置。
1. 如果您在 Windows 上使用支持的 NVIDIA GPU，您还会看到并可以选择 **Enable GPU-backed inference**。
1. 可选：要启用 TCP 支持，请选择 **Enable host-side TCP support**。
   1. 在 **Port** 字段中，输入您要使用的端口。
   1. 如果您从本地前端 Web 应用与 Model Runner 交互，请在 **CORS Allows Origins** 中选择 Model Runner 应接受请求的来源。来源是您的 Web 应用运行的 URL，例如 `http://localhost:3131`。

现在您可以在 CLI 中使用 `docker model` 命令，并在 Docker Desktop Dashboard 的 **Models** 选项卡中查看和与本地模型交互。

### Docker Engine

1. 确保您已安装 [Docker Engine](/engine/install/)。
1. Docker Model Runner 作为软件包提供。要安装它，请运行：

   <Tabs :tabs="[{label:'Ubuntu/Debian',value:'Ubuntu/Debian'},{label:'RPM-base distributions',value:'RPM-base distributions'}]">

   <TabItem value="Ubuntu/Debian">

   ```bash
   $ sudo apt-get update
   $ sudo apt-get install docker-model-plugin
   ```

   </TabItem>

   <TabItem value="RPM-base distributions">

   ```bash
   $ sudo dnf update
   $ sudo dnf install docker-model-plugin
   ```

   </TabItem>

   </Tabs>

1. 测试安装：

   ```bash
   $ docker model version
   $ docker model run ai/smollm2
   ```

> [!NOTE]
> 在 Docker Engine 上，TCP 支持默认在端口 `12434` 上启用。

### 在 Docker Engine 中更新 DMR

要在 Docker Engine 中更新 Docker Model Runner，请使用 [`docker model uninstall-runner`](/reference/cli/docker/model/uninstall-runner) 卸载它，然后重新安装：

```bash
docker model uninstall-runner --images && docker model install-runner
```
> [!NOTE]
> 使用上述命令，本地模型会被保留，只有 Docker Model Runner 镜像会被删除。
> 要在升级期间同时删除本地模型，请在 `uninstall-runner` 命令中添加 `--models` 选项。

## 拉取模型

模型会被缓存在本地。

> [!NOTE]
>
> 使用 Docker CLI 时，您也可以直接从 [HuggingFace](https://huggingface.co/) 拉取模型。

<Tabs :tabs="[{label:'从 Docker Desktop',value:'From Docker Desktop'},{label:'从 Docker CLI',value:'From the Docker CLI'}]" group-id="release">

<TabItem value="From Docker Desktop">

1. 选择 **Models** 并选择 **Docker Hub** 选项卡。
1. 找到您想要的模型并选择 **Pull**。

![显示 Docker Hub 视图的截图。](/assets/ai/model-runner/images/dmr-catalog.png)

</TabItem>

<TabItem value="From the Docker CLI">

使用 [`docker model pull` 命令](/reference/cli/docker/model/pull)。
例如：

```bash [从 Docker Hub 拉取]
docker model pull ai/smollm2:360M-Q4_K_M
```

```bash [从 HuggingFace 拉取]
docker model pull hf.co/bartowski/Llama-3.2-1B-Instruct-GGUF
```

</TabItem>

</Tabs>

## 运行模型

<Tabs :tabs="[{label:'从 Docker Desktop',value:'From Docker Desktop'},{label:'从 Docker CLI',value:'From the Docker CLI'}]" group-id="release">

<TabItem value="From Docker Desktop">

1. 选择 **Models** 并选择 **Local** 选项卡。
1. 选择播放按钮。交互式聊天屏幕将打开。

![显示 Local 视图的截图。](/assets/ai/model-runner/images/dmr-run.png)

</TabItem>

<TabItem value="From the Docker CLI">

使用 [`docker model run` 命令](/reference/cli/docker/model/run)。

</TabItem>

</Tabs>

## 配置模型

您可以使用 Docker Compose 配置模型，例如其最大 token 限制等。
请参阅 [Models and Compose - 模型配置选项](/ai/compose/models-and-compose#model-configuration-options)。

## 发布模型

> [!NOTE]
>
> 这适用于任何支持 OCI Artifacts 的容器镜像仓库，不仅仅是 Docker Hub。

您可以使用新名称标记现有模型，并在不同的命名空间和仓库下发布它们：

```bash
# 使用新名称标记已拉取的模型
$ docker model tag ai/smollm2 myorg/smollm2

# 推送到 Docker Hub
$ docker model push myorg/smollm2
```

有关更多详细信息，请参阅 [`docker model tag`](/reference/cli/docker/model/tag) 和 [`docker model push`](/reference/cli/docker/model/push) 命令文档。

您还可以将 GGUF 格式的模型文件打包为 OCI Artifact 并发布到 Docker Hub。

```bash
# 下载 GGUF 格式的模型文件，例如从 HuggingFace
$ curl -L -o model.gguf https://huggingface.co/TheBloke/Mistral-7B-v0.1-GGUF/resolve/main/mistral-7b-v0.1.Q4_K_M.gguf

# 将其打包为 OCI Artifact 并推送到 Docker Hub
$ docker model package --gguf "$(pwd)/model.gguf" --push myorg/mistral-7b-v0.1:Q4_K_M
```

有关更多详细信息，请参阅 [`docker model package`](/reference/cli/docker/model/package) 命令文档。

## 故障排除

### 显示日志

要排查问题，请显示日志：

<Tabs :tabs="[{label:'从 Docker Desktop',value:'From Docker Desktop'},{label:'从 Docker CLI',value:'From the Docker CLI'}]" group-id="release">

<TabItem value="From Docker Desktop">

选择 **Models** 并选择 **Logs** 选项卡。

![显示 Models 视图的截图。](/assets/ai/model-runner/images/dmr-logs.png)

</TabItem>

<TabItem value="From the Docker CLI">

使用 [`docker model logs` 命令](/reference/cli/docker/model/logs)。

</TabItem>

</Tabs>

### 检查请求和响应

检查请求和响应可帮助您诊断与模型相关的问题。例如，您可以评估上下文使用情况以验证您是否保持在模型的上下文窗口内，或者在使用框架开发时显示请求的完整正文以控制传递给模型的参数。

在 Docker Desktop 中，要检查每个模型的请求和响应：

1. 选择 **Models** 并选择 **Requests** 选项卡。此视图显示对所有模型的所有请求：
   - 请求发送的时间。
   - 模型名称和版本
   - 提示/请求
   - 上下文使用情况
   - 生成响应所花费的时间。
1. 选择其中一个请求以显示更多详细信息：
   - 在 **Overview** 选项卡中，查看 token 使用情况、响应元数据和生成速度，以及实际的提示和响应。
   - 在 **Request** 和 **Response** 选项卡中，查看请求和响应的完整 JSON 负载。

> [!NOTE]
> 当您选择一个模型然后选择 **Requests** 选项卡时，也可以显示特定模型的请求。

## 相关页面

- [API 参考](/ai/model-runner/api-reference) - OpenAI 和 Ollama 兼容的 API 文档
- [配置选项](/ai/model-runner/configuration) - 上下文大小和运行时参数
- [推理引擎](/ai/model-runner/inference-engines) - llama.cpp 和 vLLM 详情
- [IDE 集成](/ai/model-runner/ide-integrations) - 连接 Cline、Continue、Cursor 等
- [Open WebUI 集成](/ai/model-runner/openwebui-integration) - 设置 Web 聊天界面
- [Models and Compose](/ai/compose/models-and-compose) - 在 Compose 应用中使用模型
- [Docker Model Runner CLI 参考](/reference/cli/docker/model/) - 完整的 CLI 文档
