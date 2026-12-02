---
title: 本地模型（Ollama、vLLM、LocalAI、Nativ）
description: 使用本地托管的模型运行 Docker Agent，实现隐私、离线使用或成本节省。
---

# 本地模型（Ollama、vLLM、LocalAI、Nativ）

_使用本地托管的模型运行 Docker Agent，实现隐私、离线使用或成本节省。_

## 概述

Docker Agent 可以连接到任何 OpenAI 兼容的本地模型服务器。本指南涵盖最流行的选项：

- **Ollama** — 易于使用的本地模型运行器
- **vLLM** — 高性能推理服务器
- **LocalAI** — 用于各种后端的 OpenAI 兼容 API
- [**Nativ**](/ai/docker-agent/providers/nativ/) — 在 Apple Silicon 上运行本地 MLX 模型

> [!TIP]
> **Docker Model Runner**
>
> 为了获得最简单的本地模型体验，请考虑使用内置于 Docker Desktop 中的 [Docker Model Runner](/ai/docker-agent/providers/dmr/)，无需额外设置。

## Ollama

Ollama 是一个流行的本地 LLM 运行工具。Docker Agent 包含内置的 `ollama` 别名以便于配置。

### 设置

1. 从 [ollama.ai](https://ollama.ai/) 安装 Ollama
2. 拉取模型：

   ```bash
   ollama pull llama3.2
   ollama pull qwen2.5-coder
   ```

3. 启动 Ollama 服务器（通常自动运行）：

   ```bash
   ollama serve
   ```

### 配置

使用内置的 `ollama` 别名：

```yaml
agents:
  root:
    model: ollama/llama3.2
    description: 本地助手
    instruction: 你是一个有帮助的助手。
```

`ollama` 别名自动使用：

- **基础 URL：** `http://localhost:11434/v1`
- **API 类型：** OpenAI 兼容
- **无需 API 密钥**

### 自定义端口或主机

如果 Ollama 在不同的主机或端口上运行：

```yaml
models:
  my_ollama:
    provider: ollama
    model: llama3.2
    base_url: http://192.168.1.100:11434/v1

agents:
  root:
    model: my_ollama
    description: 远程 Ollama 助手
    instruction: 你是一个有帮助的助手。
```

### 流行的 Ollama 模型

| 模型            | 大小 | 最适合              |
| ---------------- | ---- | --------------------- |
| `llama3.2`       | 3B   | 通用，快速 |
| `llama3.1`       | 8B   | 更好的推理      |
| `qwen2.5-coder`  | 7B   | 代码生成       |
| `mistral`        | 7B   | 通用       |
| `codellama`      | 7B   | 代码任务            |
| `deepseek-coder` | 6.7B | 代码生成       |

## vLLM

vLLM 是一个针对吞吐量优化的高性能推理服务器。

### 设置

```bash
# 安装 vLLM
pip install vllm

# 启动服务器
python -m vllm.entrypoints.openai.api_server \
  --model meta-llama/Llama-3.2-3B-Instruct \
  --port 8000
```

### 配置

```yaml
providers:
  vllm:
    api_type: openai_chatcompletions
    base_url: http://localhost:8000/v1

agents:
  root:
    model: vllm/meta-llama/Llama-3.2-3B-Instruct
    description: vLLM 驱动的助手
    instruction: 你是一个有帮助的助手。
```

## LocalAI

LocalAI 提供了一个与各种后端兼容的 OpenAI 兼容 API。

### 设置

```bash
# 使用 Docker 运行
docker run -p 8080:8080 --name local-ai \
  -v ./models:/models \
  localai/localai:latest-cpu
```

### 配置

```yaml
providers:
  localai:
    api_type: openai_chatcompletions
    base_url: http://localhost:8080/v1

agents:
  root:
    model: localai/gpt4all-j
    description: LocalAI 助手
    instruction: 你是一个有帮助的助手。
```

## 通用自定义提供商

对于任何 OpenAI 兼容的服务器：

```yaml
providers:
  my_server:
    api_type: openai_chatcompletions
    base_url: http://localhost:8000/v1
    # token_key: MY_API_KEY  # 如果需要身份验证

agents:
  root:
    model: my_server/model-name
    description: 自定义服务器助手
    instruction: 你是一个有帮助的助手。
```

## 性能提示

> [!NOTE]
> **本地模型注意事项**
>
> - **内存：** 较大的模型需要更多 RAM/VRAM。7B 模型通常需要 8-16GB RAM。
> - **GPU：** GPU 加速大大提高速度。检查您服务器的 GPU 支持。
> - **上下文长度：** 本地模型通常比云模型具有更小的上下文窗口。
> - **工具调用：** 并非所有本地模型都支持函数/工具调用。测试您模型的能力。

## 示例：离线开发代理

```yaml
agents:
  developer:
    model: ollama/qwen2.5-coder
    description: 离线代码助手
    instruction: |
      你是一个离线工作的软件开发者。
      专注于代码质量和清晰的解释。
    max_iterations: 20
    toolsets:
      - type: filesystem
      - type: shell
      - type: think
      - type: todo
```

## 故障排除

### 连接被拒绝

确保您的模型服务器正在运行并可访问：

```bash
curl http://localhost:11434/v1/models  # Ollama
curl http://localhost:8000/v1/models   # vLLM
```

### 找不到模型

验证模型已下载/可用：

```bash
ollama list  # 列出可用的 Ollama 模型
```

### 响应缓慢

- 检查是否启用了 GPU 加速
- 尝试较小的模型
- 在配置中减少 `max_tokens`
