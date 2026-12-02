---
title: Nativ
description: 在 Apple Silicon 上使用 Nativ 提供的本地 MLX 模型运行 Docker Agent。
---

# Nativ

_在 Apple Silicon 上使用 Nativ 提供的本地 MLX 模型运行 Docker Agent。_

## 概述

[Nativ](https://github.com/Blaizzy/nativ) 是一个 macOS 应用程序，用于下载和在本地提供 MLX 模型。Docker Agent 通过[提供商定义](/ai/docker-agent/providers/custom/)连接到其 OpenAI 兼容 API。不需要内置的 `nativ` 别名或额外的提供商插件。

Nativ 需要 Apple Silicon 和 macOS 26 或更新版本。模型下载需要网络访问；模型下载后推理在本地运行。

## 设置

1. 从其 [releases](https://github.com/Blaizzy/nativ/releases/latest) 安装 Nativ 或使用 Homebrew：

   ```bash
   $ brew install --cask nativ
   ```

2. 启动 Nativ 并完成其初始设置。在 **Models** 中，下载并选择一个兼容的语言模型。对于小的首次下载，使用 [`mlx-community/Qwen3-0.6B-4bit`](https://huggingface.co/mlx-community/Qwen3-0.6B-4bit)，包括分词器文件约 **351 MB**。
3. 从 Nativ 的 **Developer** 页面或菜单栏控件启动服务器。在使用 Docker Agent 时保持 Nativ 运行。默认的 OpenAI 基础 URL 是 `http://127.0.0.1:8080/v1`；Developer 页面显示配置的主机、端口、端点和日志。
4. 检查服务器是否响应：

   ```bash
   $ curl http://127.0.0.1:8080/health
   $ curl http://127.0.0.1:8080/v1/models
   ```

如果您启用了服务器身份验证，请在请求中包含配置的 Bearer 令牌。请参阅下面的[身份验证](#身份验证)。

## 配置

将此保存为 `nativ.yaml`：

```yaml
providers:
  nativ:
    api_type: openai_chatcompletions
    base_url: http://127.0.0.1:8080/v1
    provider_opts:
      extra_body:
        enable_thinking: false

models:
  tiny:
    provider: nativ
    model: mlx-community/Qwen3-0.6B-4bit
    temperature: 0
    max_tokens: 256

agents:
  root:
    model: tiny
    description: 在 Apple Silicon 上使用 Nativ 的本地聊天助手
    instruction: 你是一个简洁有帮助的助手。直接回答。
```

运行一个简短的聊天请求：

```bash
$ docker agent run nativ.yaml --exec "法国的首都是什么？只用城市名称回答。"
```

[`examples/nativ.yaml`](https://github.com/docker/docker-agent/blob/main/examples/nativ.yaml) 中有一个副本。如果您选择不同的模型，请在 `models.tiny.model` 中使用您下载的模型的仓库 ID。如果您更改 Nativ 的端口，请更新 `base_url`。

`provider_opts.extra_body.enable_thinking: false` 将 Nativ 的请求级推理控制发送到服务器。它避免在推理上花费小的输出预算。有关其他传递设置，请参阅[额外请求体](/ai/docker-agent/configuration/models/#extra-request-body)。

Nativ 还公开了 OpenAI Responses API。要使用它，将 `providers.nativ.api_type` 更改为 `openai_responses`；保持相同的基础 URL。Docker Agent 不会在 Responses 请求中转发 `provider_opts.extra_body`，因此上面的思考覆盖仅适用于 Chat Completions。当您需要该请求级控制时使用 Chat Completions；对于 Responses，检查 Nativ 的服务器默认值，如果启用了思考，则允许更大的输出预算。

## 身份验证

如果您在 Nativ 中启用服务器 API 密钥，在 `providers.nativ` 下添加 `token_key: NATIV_API_KEY` 并将该环境变量设置为相同的密钥：

```bash
$ export NATIV_API_KEY=your-server-api-key
$ curl http://127.0.0.1:8080/v1/models -H "Authorization: Bearer $NATIV_API_KEY"
$ docker agent run nativ.yaml --exec "你好"
```

`token_key` 命名环境变量，而不是字面令牌。禁用服务器身份验证时省略它。Nativ 的服务器密钥与用于下载受限模型的 Hugging Face 令牌分开。

## 工具调用

示例仅用于聊天。Nativ 的 API 支持工具调用，但可靠性取决于模型、指令和工具模式。0.6B 模型对测试连接有用，但不是可靠的编码代理：即使被指示使用工具，它也可能忽略工具或给出不正确的答案。

在添加文件系统或 shell 工具之前，选择一个支持工具的模型并测试它是否使用正确的参数调用工具并使用返回的结果。保持工具描述和参数模式清晰，并保留工具批准。有关配置，请参阅[工具](/ai/docker-agent/concepts/tools/)。

## 故障排除

- **连接被拒绝：** 启动 Nativ 的服务器并检查其 Developer 页面中的主机和端口。仅安装应用程序不会使 API 可用。
- **找不到模型：** 确认模型已下载并使用其精确的仓库 ID。检查 `/v1/models` 和 Nativ 的服务器日志。
- **未授权：** 将 `NATIV_API_KEY` 与 Nativ 配置的服务器密钥匹配，或在禁用身份验证时删除 `token_key`。
- **令牌限制前无答案：** 对小模型保持禁用思考，或为需要更长响应的模型增加 `max_tokens`。
- **Docker Agent 在容器中运行：** 容器本地的 `127.0.0.1` 不是指您的 Mac。在 Docker Desktop 上，使用 `http://host.docker.internal:8080/v1` 并确保 Nativ 侦听容器可访问的接口。在将服务器暴露到回环之外之前启用身份验证；更改其绑定地址可能会将其暴露到您的 LAN。

有关服务器控件和端点详细信息，请参阅 Nativ 的 [Developer 文档](https://github.com/Blaizzy/nativ/blob/main/Docs/features/developer.md)。
