---
title: Docker Model Runner
description: 使用 Docker 在本地运行 AI 模型 — 无需 API 密钥，零成本，完全数据隐私。
---

# Docker Model Runner

_使用 Docker 在本地运行 AI 模型 — 无需 API 密钥，零成本，完全数据隐私。_

## 概述

Docker Model Runner (DMR) 让您可以直接在本机上运行开源 AI 模型。模型在 Docker 中运行，因此无需 API 密钥；使用本地运行器，提示留在您的计算机上。

Docker Agent 自动发现您已从 DMR 拉取的模型。当没有显式配置模型时，自动选择优先选择本地安装的模型（选择代理 YAML 中通过 `model:` 键指定的模型，如果它已本地拉取，否则选择第一个可用的非嵌入模型），而不是总是默认为 `ai/qwen3:latest` 并触发拉取提示。

> [!TIP]
> **无需 API 密钥**
>
> 使用本地 DMR 端点，您的数据留在本机上。非常适合开发、敏感数据或离线使用。

## 先决条件

- 启用了 Model Runner 功能的 [Docker Desktop](https://www.docker.com/products/docker-desktop/)
- 验证：`docker model status --json`

## 连接选择

对于 Docker Desktop，`docker agent doctor` 和 DMR 支持的代理使用 CLI 选择的 Docker 连接，包括 `--context`、`--host`、`DOCKER_CONTEXT` 和 `DOCKER_HOST`。请求通过该引擎的套接字；不需要启用旧版 `/var/run/docker.sock` 符号链接。

```console
docker --context desktop-linux agent doctor
```

独立的 `docker-agent` 二进制文件使用 Docker 的环境变量和当前上下文。状态、模型检查和拉取使用相同的选择。失败的选定 Desktop 连接不会被本地运行器替换。

显式的模型 `base_url` 或 `MODEL_RUNNER_HOST` 绕过本地发现；模型网关也绕过它进行推理。如果您选择远程引擎、URL 或网关，提示将发送到那里而不是留在本机上。

## 配置

### 内联

```yaml
agents:
  root:
    model: dmr/ai/qwen3
```

### 命名模型

```yaml
models:
  local:
    provider: dmr
    model: ai/qwen3
    max_tokens: 8192
```

## 可用模型

任何可通过 Docker Model Runner 获得的模型都可以使用。常见选项：

| 模型         | 描述                                           |
| ------------- | ----------------------------------------------------- |
| `ai/qwen3`    | Qwen 3 — 通用，适合编码和一般任务 |
| `ai/llama3.2` | Llama 3.2 — Meta 的开源模型                  |

## 额外请求体

使用 [`provider_opts.extra_body`](/ai/docker-agent/configuration/models/#extra-request-body) 在每个 Chat Completions 请求上发送后端特定字段。例如，当引擎和模型模板支持时，`extra_body: {chat_template_kwargs: {enable_thinking: false}}` 禁用思考。这些字段不发送到模型范围的 `_configure` 端点。

## 运行时标志

使用 `provider_opts.runtime_flags` 将标志传递给底层推理运行时（如 llama.cpp）：

```yaml
models:
  local:
    provider: dmr
    model: ai/qwen3
    max_tokens: 8192
    provider_opts:
      runtime_flags: ["--threads", "8"]
```

运行时标志也接受单个字符串：

```yaml
provider_opts:
  runtime_flags: "--threads 8"
```

仅使用您的 Model Runner 后端允许的标志（请参阅 `docker model configure --help` 和后端文档）。**不要**将采样参数（`temperature`、`top_p`、惩罚）放在 `runtime_flags` 中 — 将它们设置在模型上（`temperature`、`top_p` 等）；它们通过 OpenAI 兼容的聊天 API **每个请求**发送。

## 上下文大小

`max_tokens` 控制每个聊天完成请求的**最大输出令牌**。要设置引擎的**总上下文窗口**，使用 `provider_opts.context_size`：

```yaml
models:
  local:
    provider: dmr
    model: ai/qwen3
    max_tokens: 4096            # 最大输出令牌（每请求）
    provider_opts:
      context_size: 32768       # 总上下文窗口（通过 _configure 发送）
```

如果省略 `context_size`，Docker Agent 查询运行器的完成配置，然后回退到打包模型的上下文窗口。这种只读发现被短暂缓存，并驱动上下文使用和自动压缩。显式的 `context_size` 总是优先；`max_tokens` **不**用作上下文窗口。

发现是尽力而为的。旧的或不可达的运行器、网关以及覆盖上下文分配的运行时标志可能会使窗口未知。在这些情况下，显式设置 `context_size`。任意的 `raw_runtime_flags` 也会禁用自动上下文发现。

模型选择器在可用时显示 DMR 报告的架构、参数计数、量化、大小和打包的上下文窗口。打包的窗口可能与正在运行的模型的配置上下文大小不同。

Docker Agent 的自动压缩按比例缩放其摘要和保留尾部令牌预算到 `context_size`。这确保即使对于小上下文窗口，压缩也能正确工作 — 例如，8k 令牌的本地模型不会在压缩期间清除其会话历史。

## 思考/推理预算

使用 **llama.cpp** 后端时，`thinking_budget` 作为结构化的 `llamacpp.reasoning-budget` 在 `_configure` 上发送（映射到 `--reasoning-budget`）。字符串努力使用与其他提供商相同的令牌映射；`adaptive` 映射到无限（`-1`）。

使用 **vLLM** 后端时，`thinking_budget` 作为 `thinking_token_budget` 在每个聊天完成请求中发送。努力级别使用与其他提供商相同的比例映射到令牌计数；`adaptive` 映射到无限（`-1`）。

```yaml
models:
  local:
    provider: dmr
    model: ai/qwen3
    thinking_budget: medium   # llama.cpp: reasoning-budget=8192; vLLM: thinking_token_budget=8192
```

在 **MLX** 和 **SGLang** 后端上，`thinking_budget` 被静默忽略 — 这些引擎目前不公开每请求推理令牌预算旋钮。

## vLLM 特定配置

在 **vLLM** 后端上运行模型时，可以通过 `provider_opts` 传递额外的引擎级设置，并转发到 model-runner 的 `_configure` 端点：

- `gpu_memory_utilization` — vLLM 可以使用的 GPU 内存分数（0.0–1.0）。超出此范围的值被拒绝。
- `hf_overrides` — vLLM 加载模型时应用的 Hugging Face 配置覆盖映射。

```yaml
models:
  vllm-local:
    provider: dmr
    model: ai/some-model-safetensors
    provider_opts:
      gpu_memory_utilization: 0.9
      hf_overrides:
        max_model_len: 8192
        dtype: bfloat16
```

`hf_overrides` 键（包括嵌套的）必须匹配 `^[a-zA-Z_][a-zA-Z0-9_]*$` — 与 model-runner 服务器端强制执行的规则相同，以阻止通过标志注入。无效的键在客户端创建时被拒绝，以便您快速失败而不是在往返之后失败。

这些选项在非 vLLM 后端上被忽略。

## 保持模型驻留在内存中（`keep_alive`）

默认情况下，model-runner 在几分钟后卸载空闲模型。通过 `provider_opts.keep_alive` 覆盖空闲超时：

```yaml
models:
  sticky:
    provider: dmr
    model: ai/qwen3
    provider_opts:
      keep_alive: "30m"   # 持续时间字符串
      # keep_alive: "0"   # 每个请求后立即卸载
      # keep_alive: "-1"  # 永远保持加载
```

接受的值：任何 Go 持续时间字符串（`"30s"`、`"5m"`、`"1h"`、`"2h30m"`）、`"0"`（立即卸载）或 `"-1"`（从不卸载）。无效值在发送配置请求之前被拒绝。

## 在代理切换时卸载模型

在两个 DMR 模型无法同时装入 GPU 内存的多代理设置中，将 [`unload`](/ai/docker-agent/configuration/hooks/#available-built-ins) 内置钩子连接到每个代理的 `on_agent_switch` 链中。每次活动代理转移控制时，运行时 POST 到引擎的 `_unload` 端点，以在加载下一个模型之前释放前一个模型的资源：

```yaml
agents:
  coder:
    model: qwen3-large
    handoffs: [reviewer]
    hooks:
      on_agent_switch:
        - type: builtin
          command: unload
  reviewer:
    model: qwen3-coder
    handoffs: [coder]
    hooks:
      on_agent_switch:
        - type: builtin
          command: unload
```

卸载 URL 通过替换 `base_url` 中的尾部 `/v1` 段从其派生（例如 `http://127.0.0.1:12434/engines/llama.cpp/v1/` → `http://127.0.0.1:12434/engines/llama.cpp/_unload`）。在针对非标准 model-runner 部署运行时，通过提供商级 `unload_api` 字段显式覆盖它：

```yaml
providers:
  my_dmr:
    provider: dmr
    base_url: http://model-runner.docker.internal/engines/v1
    unload_api: /engines/_unload   # 默认；绝对 URL 也可以

models:
  big:
    provider: my_dmr
    model: ai/qwen3
```

卸载错误被记录并吞掉 — 卡住或不可达的引擎永远不会阻止代理转移（每次调用限制为 10 秒）。仅当您希望模型*也*在单个代理运行期间的空闲期间存活时，才将此与 [`keep_alive`](#保持模型驻留在内存中keep_alive) 配对；钩子独立控制**代理之间**的卸载。

> [!WARNING]
> **单租户假设**
>
> `_unload` 端点是引擎级的：它从 DMR 的内存中驱逐模型，无论谁在使用它。如果同一运行时上的两个并发会话（例如服务多个用户的 API 服务器）命中同一个代理，在会话 A 中切换离开将从会话 B 正在进行的请求下拉出模型，然后该请求必须等待重新加载。仅当使用这些模型的代理不并发运行时才连接 `unload` — 通常是单个 TUI/CLI 会话。

请参阅 [`examples/unload_on_switch.yaml`](https://github.com/docker/docker-agent/blob/main/examples/unload_on_switch.yaml) 获取完整示例。

## 操作模式（`mode`）

Model-runner 通常从请求路径推断后端模式。您可以通过 `provider_opts.mode` 显式固定它：

```yaml
provider_opts:
  mode: embedding   # 之一：completion、embedding、reranking、image-generation
```

大多数代理不需要这个 — 除非您知道需要它，否则不要设置它。

## 原始运行时标志（`raw_runtime_flags`）

`runtime_flags`（列表）是传递标志的首选方式。如果您有一个预先构建的命令行字符串，您宁愿原样发送，改用 `raw_runtime_flags`：

```yaml
provider_opts:
  raw_runtime_flags: "--threads 8 --batch-size 512"
```

Model-runner 使用 shell 风格的单词拆分解析字符串。`runtime_flags` 和 `raw_runtime_flags` 是互斥的 — 同时设置两者是错误的。

## 推测解码

使用较小的草稿模型提前预测令牌以加快推理：

```yaml
models:
  fast-local:
    provider: dmr
    model: ai/qwen3:14B
    max_tokens: 8192
    provider_opts:
      speculative_draft_model: ai/qwen3:0.6B-F16
      speculative_num_tokens: 16
      speculative_acceptance_rate: 0.8
```

## 自定义端点

如果省略 `base_url`，Docker Agent 自动发现 DMR 端点。要手动设置：

```yaml
models:
  local:
    provider: dmr
    model: ai/qwen3
    base_url: http://127.0.0.1:12434/engines/llama.cpp/v1
```

## 故障排除

- **找不到插件：** 确保在 Docker Desktop 中启用 Docker Model Runner，并且 `docker model status --json` 在相同的 Docker 上下文中工作。CLI 发现失败会被报告，而不是回退到不同的本地运行器。
- **端点为空：** 使用 `docker model status --json` 验证 Model Runner 正在运行。
- **性能：** 使用 `runtime_flags` 调整 GPU 层（`--ngl`）和线程数（`--threads`）。

对于中断或损坏的下载，使用与代理相同的 Docker 连接和配置目录重试，例如：

```console
docker --context desktop-linux --config /path/to/docker-config model pull ai/qwen3
```

当使用 CLI 选择的连接时，Docker Agent 不提供删除本地部分下载文件的选项：运行器的内容存储可能是远程的或属于不同的 Docker 配置。如果拉取反复失败并出现 HTTP 416，检查选定运行器的日志和内容存储，而不是从不相关的本地 `~/.docker/models` 目录删除文件。
