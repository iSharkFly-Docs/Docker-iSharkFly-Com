---
title: API Route
description: 在 Docker Agent 中使用 API Route 模型。
---

# API Route

_在 Docker Agent 中使用 API Route 模型。_

## 概述

[API Route](https://api-route.com) 通过 OpenAI 兼容 API 提供对多个模型系列的访问。Docker Agent 使用全局端点将 API Route 作为内置别名提供商包含。

## 设置

1. 在您的 [API Route 账户](https://api-route.com)中创建 API 密钥。
2. 设置环境变量：

   ```bash
   export API_ROUTE_API_KEY=your-api-key
   ```

## 使用

### 内联语法

```yaml
agents:
  root:
    model: api-route/gpt-6.1-sol
    description: 使用 API Route 的助手
    instruction: 你是一个有帮助的助手。
```

### 命名模型

```yaml
models:
  api_route_model:
    provider: api-route
    model: gpt-6.1-sol

agents:
  root:
    model: api_route_model
    description: 使用 API Route 的助手
    instruction: 你是一个有帮助的助手。
```

## 可用模型

示例使用精确的模型 ID `gpt-6.1-sol`。在选择其他模型之前检索您账户当前的模型 ID：

```bash
curl https://global.api-route.com/v1/models \
  -H "Authorization: Bearer $API_ROUTE_API_KEY"
```

使用响应中的 ID 原样作为 `model` 值。目录列表不保证推理当前可用。

API Route 不在 Docker Agent 嵌入的 models.dev 目录中。Docker Agent 不从 API Route 的模型列表导入定价、上下文限制或附件能力。附件检测回退到仅文本，因此图像和 PDF 附件会被丢弃并显示警告。如果您已验证在所选模型和端点上支持附件类型，请设置 `models.<name>.capabilities`；请参阅[附件能力覆盖](/ai/docker-agent/configuration/models/#attachment-capability-overrides)。

## 工作原理

- **API 类型：** OpenAI 兼容 Chat Completions（`openai_chatcompletions`）
- **基础 URL：** `https://global.api-route.com/v1`
- **令牌变量：** `API_ROUTE_API_KEY`

与其他多模型主机一样，Docker Agent 合并连续的系统消息，以与需要单个前导系统消息的模型兼容。

## 示例：代码助手

```yaml
agents:
  coder:
    model: api-route/gpt-6.1-sol
    description: 使用 API Route 的代码助手
    instruction: |
      你是专家程序员。
      编写干净的代码，遵循语言最佳实践。
    toolsets:
      - type: filesystem
      - type: shell
      - type: think
```
