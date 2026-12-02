---
title: OVHcloud
description: 在 Docker Agent 中使用 OVHcloud AI Endpoints 模型。
---

# OVHcloud

_在 Docker Agent 中使用 OVHcloud AI Endpoints 模型。_

## 概述

[OVHcloud AI Endpoints](https://endpoints.ai.cloud.ovh.net/) 通过 OpenAI 兼容 API 提供开放权重模型，托管在欧盟。Docker Agent 包含对 OVHcloud 的内置支持作为别名提供商。

## 设置

1. 从 [OVHcloud AI Endpoints 门户](https://endpoints.ai.cloud.ovh.net/)创建访问令牌。
2. 设置环境变量：

   ```bash
   export OVH_AI_ENDPOINTS_ACCESS_TOKEN=your-access-token
   ```

## 使用

### 内联语法

```yaml
agents:
  root:
    model: ovhcloud/Qwen3.5-397B-A17B
    description: 使用 OVHcloud 的助手
    instruction: 你是一个有帮助的助手。
```

### 命名模型

```yaml
models:
  ovhcloud_model:
    provider: ovhcloud
    model: Qwen3.5-397B-A17B
    temperature: 0.7
    max_tokens: 8192

agents:
  root:
    model: ovhcloud_model
    description: 使用 OVHcloud 的助手
    instruction: 你是一个有帮助的助手。
```

## 可用模型

OVHcloud 托管一个轮换的开放权重模型目录。查看 [AI Endpoints 目录](https://endpoints.ai.cloud.ovh.net/)了解当前模型 ID、上下文限制和免费层可用性。

| 模型 | 描述 |
| --- | --- |
| `Qwen3.5-397B-A17B` | 大型 Qwen3.5 MoE — 强通用、编码和推理 |
| `Qwen3.6-27B` | 紧凑的 Qwen3.6 — 快速高效 |
| `Qwen3.5-9B` | 小型 Qwen3.5 — 轻量，免费层友好 |
| `Meta-Llama-3_3-70B-Instruct` | Llama 3.3 70B — 可靠的通用聊天 |
| `Mistral-Small-3.2-24B-Instruct-2506` | 紧凑，快速，工具调用 |

> 模型 ID 区分大小写，必须与目录列出的完全一致。

## 工作原理

OVHcloud 在 Docker Agent 中作为内置别名实现：

- **API 类型：** OpenAI 兼容（`openai_chatcompletions`）
- **基础 URL：** `https://oai.endpoints.kepler.ai.cloud.ovh.net/v1`
- **令牌变量：** `OVH_AI_ENDPOINTS_ACCESS_TOKEN`

Docker Agent 自动为 OVHcloud 将连续的系统消息合并为一个，因为某些 OVHcloud 模型在请求携带多个系统消息时返回空流。

## 免费层

OVHcloud 为多个模型提供有速率限制的免费访问。在严重速率限制下，端点可能返回空响应；Docker Agent 将其显示为警告而不是失败。对于持续使用，带有付费计划的访问令牌可避免免费层请求速率上限。

## 示例：代码助手

```yaml
agents:
  coder:
    model: ovhcloud/Qwen3.5-397B-A17B
    description: 使用 Qwen3.5 的代码助手
    instruction: |
      你是专家程序员。
      编写干净、文档完善的代码，遵循语言最佳实践。
    toolsets:
      - type: filesystem
      - type: shell
      - type: think
```
