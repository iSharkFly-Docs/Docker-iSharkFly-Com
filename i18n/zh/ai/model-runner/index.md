---
title: Docker Model Runner
description: 了解如何使用 Docker Model Runner 管理和运行 AI 模型。
---

# Docker Model Runner

> **要求：** Docker Engine 或 Docker Desktop（Windows）4.41+ 或 Docker Desktop（MacOS）4.40+  
> **适用于：** 请参阅下方要求部分

Docker Model Runner（DMR）使用 Docker 轻松管理、运行和部署 AI 模型。Docker Model Runner 专为开发者设计，简化了从 Docker Hub、任何 OCI 兼容的镜像仓库或 [Hugging Face](https://huggingface.co/) 拉取、运行和提供大型语言模型（LLM）及其他 AI 模型的流程。

通过与 Docker Desktop 和 Docker Engine 的无缝集成，您可以通过 OpenAI 和 Ollama 兼容的 API 提供模型服务，将 GGUF 文件打包为 OCI Artifacts，并通过命令行和图形界面与模型进行交互。

无论您是在构建生成式 AI 应用、尝试机器学习工作流，还是将 AI 集成到软件开发生命周期中，Docker Model Runner 都提供了一种一致、安全且高效的方式来在本地使用 AI 模型。

## 主要特性

- [从 Docker Hub 或任何 OCI 兼容的镜像仓库拉取和推送模型](https://hub.docker.com/u/ai)
- [从 Hugging Face 拉取模型](https://huggingface.co/)
- 通过 [OpenAI 和 Ollama 兼容的 API](/ai/model-runner/api-reference) 提供模型服务，便于与现有应用集成
- 支持 [llama.cpp、vLLM 和 Diffusers 推理引擎](/ai/model-runner/inference-engines)（vLLM 和 Diffusers 仅支持 Linux 上的 NVIDIA GPU）
- 使用 Diffusers 后端的 Stable Diffusion 模型[从文本提示生成图像](/ai/model-runner/inference-engines#diffusers)
- 将 GGUF 和 Safetensors 文件打包为 OCI Artifacts 并发布到任何容器镜像仓库
- 直接从命令行或 Docker Desktop GUI 运行和与 AI 模型交互
- [连接到 AI 编程工具](/ai/model-runner/ide-integrations)，如 Cline、Continue、Cursor 和 Aider
- [配置上下文大小和模型参数](/ai/model-runner/configuration)以调整性能
- [设置 Open WebUI](/ai/model-runner/openwebui-integration) 获得类似 ChatGPT 的 Web 界面
- 管理本地模型并显示日志
- 显示提示和响应详情
- 支持多轮对话的会话上下文

## 要求

Docker Model Runner 支持以下平台：

<Tabs :tabs="[{label:'Windows',value:'Windows'},{label:'MacOS',value:'MacOS'},{label:'Linux',value:'Linux'}]">

<TabItem value="Windows">

Windows (amd64)：
-  NVIDIA GPU
-  NVIDIA 驱动程序 576.57+

Windows (arm64)：
- OpenCL for Adreno
- Qualcomm Adreno GPU（6xx 系列及更高版本）

  > [!NOTE]
  > 某些 llama.cpp 功能在 6xx 系列上可能不完全支持。

</TabItem>

<TabItem value="MacOS">

- Apple Silicon

</TabItem>

<TabItem value="Linux">

仅 Docker Engine：

- 支持 CPU、NVIDIA（CUDA）、AMD（ROCm）和 Vulkan 后端
- 使用 NVIDIA GPU 时需要 NVIDIA 驱动程序 575.57.08+

</TabItem>

</Tabs>

## Docker Model Runner 工作原理

模型在首次使用时从 Docker Hub、OCI 兼容的镜像仓库或 [Hugging Face](https://huggingface.co/) 拉取并存储在本地。它们仅在发出请求时在运行时加载到内存中，不使用时会卸载以优化资源。由于模型可能很大，初始拉取可能需要一些时间。之后，它们会被缓存在本地以便更快访问。您可以使用 [OpenAI 和 Ollama 兼容的 API](/ai/model-runner/api-reference) 与模型进行交互。

### 推理引擎

Docker Model Runner 支持三种推理引擎：

| 引擎 | 最适用于 | 模型格式 |
|--------|----------|--------------|
| [llama.cpp](/ai/model-runner/inference-engines#llamacpp) | 本地开发、资源效率 | GGUF（量化） |
| [vLLM](/ai/model-runner/inference-engines#vllm) | 生产环境、高吞吐量 | Safetensors |
| [Diffusers](/ai/model-runner/inference-engines#diffusers) | 图像生成（Stable Diffusion） | Safetensors |

llama.cpp 是默认引擎，适用于所有平台。vLLM 需要 NVIDIA GPU，仅支持 Linux x86_64 和带有 WSL2 的 Windows。Diffusers 支持图像生成，需要 Linux（x86_64 或 ARM64）上的 NVIDIA GPU。有关详细比较和设置，请参阅[推理引擎](/ai/model-runner/inference-engines)。

### 上下文大小

模型具有可配置的上下文大小（上下文长度），它决定了模型可以处理多少个 token。默认值因模型而异，但通常为 2,048-8,192 个 token。您可以为每个模型调整此值：

```console
$ docker model configure --context-size 8192 ai/qwen2.5-coder
```

有关上下文大小和其他参数的详细信息，请参阅[配置选项](/ai/model-runner/configuration)。

> [!TIP]
>
> 使用 Testcontainers 或 Docker Compose？
> [Testcontainers for Java](https://java.testcontainers.org/modules/docker_model_runner/)
> 和 [Go](https://golang.testcontainers.org/modules/dockermodelrunner/)，以及
> [Docker Compose](/ai/compose/models-and-compose) 都支持 Docker Model Runner。

## 安全性和隔离

### 执行环境

Docker Model Runner 将推理引擎与您的主机隔离：

- 在 Linux 上，Docker Model Runner 及其推理引擎（如 Diffusers）在容器内运行，这提供了隔离边界。
- 在 macOS 和 Windows 上，引擎不在容器内运行，因此 Docker Model Runner 在沙箱环境中运行它们（分别使用 seatbelt/sandbox-exec 和 Job Objects）

### 网络

Model Runner API 没有身份验证。任何可以访问它的客户端，包括同一 Docker 网络上的其他容器，都可以拉取、加载和运行模型，以及发送推理请求。

## 已知问题

### `docker model` 未被识别

如果您运行 Docker Model Runner 命令时看到：

```text
docker: 'model' is not a docker command
```

这意味着 Docker 找不到插件，因为它不在预期的 CLI 插件目录中。

要解决此问题，请创建一个符号链接以便 Docker 可以检测到它：

```console
$ ln -s /Applications/Docker.app/Contents/Resources/cli-plugins/docker-model ~/.docker/cli-plugins/docker-model
```

链接后，重新运行命令。

## 隐私和数据收集

Docker Model Runner 遵守您在 Docker Desktop 中的隐私设置。数据收集由**发送使用统计信息**设置控制：

- **禁用**：不收集使用数据
- **启用**：仅收集最少的非个人数据：
  - [模型名称](https://github.com/docker/model-runner/blob/eb76b5defb1a598396f99001a500a30bbbb48f01/pkg/metrics/metrics.go#L96)（通过对 Docker Hub 的 HEAD 请求）
  - 用户代理信息
  - 请求是来自主机还是容器

在 Docker Engine 中使用 Docker Model Runner 时，无论任何设置如何，都会向 Docker Hub 发出 HEAD 请求以跟踪模型名称。

不会收集任何提示内容、响应或个人身份信息。

## 分享反馈

感谢您试用 Docker Model Runner。要报告错误或请求功能，请[在 GitHub 上创建 issue](https://github.com/docker/model-runner/issues)。您也可以通过**启用 Docker Model Runner** 设置旁边的**提供反馈**链接提供反馈。

## 探索文档

- [快速入门](/ai/model-runner/get-started)：启用 Docker Model Runner 并运行您的第一个模型。
- [API 参考](/ai/model-runner/api-reference)：使用 OpenAI 和 Ollama 兼容的 API。
- [配置](/ai/model-runner/configuration)：设置上下文大小和运行时参数。
- [推理引擎](/ai/model-runner/inference-engines)：比较 llama.cpp、vLLM 和 Diffusers。
- [IDE 集成](/ai/model-runner/ide-integrations)：连接 Cline、Continue 和 Cursor 等编程工具。
- [Open WebUI 集成](/ai/model-runner/openwebui-integration)：为您的模型设置 Web 聊天界面。
- [CLI 参考](/reference/cli/docker/model/)：查找用于管理和运行 AI 模型的 Model Runner 命令和选项。
