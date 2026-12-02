---
title: NVIDIA NIM
description: 在 Docker Agent 中使用 NVIDIA NIM 模型。
---

# NVIDIA NIM

_在 Docker Agent 中使用 NVIDIA NIM 模型。_

## 概述

NVIDIA 通过 [build.nvidia.com](https://build.nvidia.com/)（有免费层）提供 Nemotron 和许多其他开放权重模型的访问，通过 OpenAI 兼容 API。Docker Agent 包含对 NVIDIA 的内置支持作为别名提供商。同一别名也可以通过覆盖 `base_url` 针对自托管的 [NVIDIA NIM](https://docs.nvidia.com/nim/) 部署工作。

## 设置

1. 从 [build.nvidia.com](https://build.nvidia.com/) 获取 API 密钥
2. 设置环境变量：

   ```bash
   export NVIDIA_API_KEY=your-api-key
   ```

## 使用

### 内联语法

使用 NVIDIA NIM 的最简单方式：

```yaml
agents:
  root:
    model: nvidia/nvidia/nemotron-3.5-super-vl-120b-a12b
    description: 使用 NVIDIA NIM 的助手
    instruction: 你是一个有帮助的助手。
```

### 命名模型

更多参数控制：

```yaml
models:
  nemotron:
    provider: nvidia
    model: nvidia/nemotron-3.5-super-vl-120b-a12b
    temperature: 0.7
    max_tokens: 8192

agents:
  root:
    model: nemotron
    description: 使用 NVIDIA NIM 的助手
    instruction: 你是一个有帮助的助手。
```

## 可用模型

NVIDIA NIM 托管 Nemotron 以及许多其他开放模型（Llama、Qwen、DeepSeek、Mistral 等）。查看 [NVIDIA API 目录](https://build.nvidia.com/)了解当前模型列表。

| 模型                                       | 描述                       |
| -------------------------------------------- | ---------------------------------- |
| `nvidia/nemotron-3.5-super-vl-120b-a12b`    | Nemotron 3.5 Super VL，推理 + 工具调用 |
| `nvidia/nemotron-3-nano-30b-a3b`            | Nemotron 3 Nano，更小/更快    |
| `meta/llama-3.3-70b-instruct`               | Llama 3.3 70B 指令调优    |
| `qwen/qwen3-coder-480b-a35b-instruct`       | Qwen3 Coder，代码专注          |

## 本地/自托管 NIM

对于自托管 NIM 部署，将 `base_url` 指向您自己的端点而不是托管的 `integrate.api.nvidia.com` API：

```yaml
models:
  local_nim:
    provider: nvidia
    model: meta/llama-3.3-70b-instruct
    base_url: http://localhost:8000/v1
```

## 工作原理

NVIDIA 在 Docker Agent 中作为内置别名实现：

- **API 类型：** OpenAI 兼容（`openai_chatcompletions`）
- **基础 URL：** `https://integrate.api.nvidia.com/v1`
- **令牌变量：** `NVIDIA_API_KEY`

由于 NIM 前置的开放权重模型的聊天模板通常只接受单个系统消息，Docker Agent 在发送请求之前将代理指令和任何工具集指令合并为一个前导系统消息。

## 示例：代码助手

```yaml
agents:
  coder:
    model: nvidia/nvidia/nemotron-3.5-super-vl-120b-a12b
    description: 使用 Nemotron 的代码助手
    instruction: |
      你是使用 NVIDIA Nemotron 的专家程序员。
      编写干净、文档完善的代码。
      遵循所用语言的最佳实践。
    toolsets:
      - type: filesystem
      - type: shell
      - type: think
```
