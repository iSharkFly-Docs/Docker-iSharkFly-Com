---
title: Atlas Cloud
description: 在 Docker Agent 中使用 Atlas Cloud 模型。
---

# Atlas Cloud

_在 Docker Agent 中使用 Atlas Cloud 模型。_

## 概述

Atlas Cloud 通过 OpenAI 兼容 API 提供对多个模型系列的访问。Docker Agent 包含对 Atlas Cloud 的内置支持作为别名提供商。

## 设置

1. [创建 Atlas Cloud API 密钥](https://www.atlascloud.ai/docs/api-keys)
2. 设置环境变量：

   ```bash
   export ATLASCLOUD_API_KEY=your-api-key
   ```

## 使用

### 内联语法

通过在模型 ID 前加上 `atlascloud/` 使用 Atlas Cloud 模型：

```yaml
agents:
  root:
    model: atlascloud/qwen/qwen3.8-max
    description: 使用 Atlas Cloud 的助手
    instruction: 你是一个有帮助的助手。
```

Docker Agent 只分割第一个斜杠，因此包含模型系列前缀的模型 ID 被保留。

### 命名模型

更多参数控制：

```yaml
models:
  atlas_qwen:
    provider: atlascloud
    model: qwen/qwen3.8-max
    temperature: 0.7
    max_tokens: 8192

agents:
  root:
    model: atlas_qwen
    description: 使用 Atlas Cloud 的助手
    instruction: 你是一个有帮助的助手。
```

## 可用模型

Atlas Cloud 的目录包括示例使用的以下精确模型 ID：

| 模型 ID | 模型 |
| --- | --- |
| `qwen/qwen3.8-max` | Qwen3.8 Max |

模型 ID 区分大小写。查看 [Atlas Cloud 模型目录](https://www.atlascloud.ai/models)或实时 [`/v1/models` 端点](https://api.atlascloud.ai/v1/models)了解当前 ID 和可用性。目录列表不保证推理当前可用。

Atlas Cloud 不在 models.dev 目录中。Docker Agent 不从 Atlas Cloud 的模型列表导入元数据，因此它没有这些模型的目录派生定价或上下文限制。附件能力保守地回退到仅文本；图像和 PDF 附件被丢弃，每个模型记录一次警告。

如果您已验证所选模型和端点接受特定附件类型，请设置 `models.<name>.capabilities` 以覆盖检测。例如，`capabilities: {image: true, pdf: false}` 仅启用图像附件。这不是声称示例模型支持它们：仅启用端点实际接受的类型。有关所有支持的标志，请参阅[附件能力覆盖](/ai/docker-agent/configuration/models/#attachment-capability-overrides)。

## 工作原理

Atlas Cloud 在 Docker Agent 中作为内置别名实现：

- **API 类型：** OpenAI 兼容 Chat Completions（`openai_chatcompletions`）
- **基础 URL：** `https://api.atlascloud.ai/v1`
- **令牌变量：** `ATLASCLOUD_API_KEY`

由于 Atlas Cloud 可以提供聊天模板拒绝多个前导系统消息的模型，Docker Agent 将其每个来源的系统消息合并为一个。

## 示例：代码助手

```yaml
agents:
  coder:
    model: atlascloud/qwen/qwen3.8-max
    description: 使用 Atlas Cloud 的代码助手
    instruction: |
      你是专家程序员。
      编写干净的代码，遵循语言最佳实践。
    toolsets:
      - type: filesystem
      - type: shell
      - type: think
```
