---
title: 结构化输出
description: 强制代理以匹配特定架构的 JSON 格式响应。
---

# 结构化输出

_强制代理以匹配特定架构的 JSON 格式响应。_

## 概述

结构化输出将代理的响应约束为匹配预定义的 JSON 架构。这对于构建需要为下游处理、API 响应或与其他系统集成生成机器可读输出的代理很有用。

> [!NOTE]
> **何时使用**
>
> - 构建需要一致 JSON 响应的 API 端点
> - 数据提取和转换管道
> - 馈送到其他自动化系统的代理
> - 确保可预测的输出格式以便解析

## 配置

```yaml
agents:
  analyzer:
    model: openai/gpt-4o
    description: 输出结构化结果的代码分析器
    instruction: |
      分析提供的代码并识别问题。
      以结构化格式返回您的发现。
    structured_output:
      name: analysis_result
      description: 代码分析发现
      strict: true
      schema:
        type: object
        properties:
          issues:
            type: array
            items:
              type: object
              properties:
                severity:
                  type: string
                  enum: ["error", "warning", "info"]
                line:
                  type: integer
                message:
                  type: string
              required: ["severity", "line", "message"]
          summary:
            type: string
        required: ["issues", "summary"]
```

## 属性

| 属性 | 类型 | 必需 | 描述 |
| --- | --- | --- | --- |
| `name` | string | ✓ | 输出架构的名称标识符 |
| `description` | string | ✗ | 输出代表什么的描述 |
| `strict` | boolean | ✗ | 强制严格的架构遵守 — 仅 `native` 模式（默认：`false`） |
| `schema` | object | ✓ | 定义输出结构的 JSON Schema |
| `mode` | string | ✗ | 执行模式：`native`（默认）或 `tool`（参见[模式](#模式)） |

## 模式

### `native`（默认）

架构传递给提供者的原生结构化输出支持（OpenAI JSON 模式、Gemini JSON 模式等）。省略 `mode` 保持此行为。

### `tool`

```yaml
structured_output:
  mode: tool
  name: analysis_result
  schema:
    type: object
    properties:
      summary:
        type: string
    required: ["summary"]
```

在工具模式下，不会向提供者的原生结构化输出 API 发送任何内容。相反，运行时公开一个名为 `__structured_output__` 的内部工具，其参数正是配置的架构。模型正常工作 — 包括调用其他工具 — 并通过调用该工具来提交其最终答案，该工具单独作为其响应中唯一的工具调用。运行时针对架构验证参数：

- 有效的调用结束轮次；经过验证（压缩）的 JSON 成为最终的助手消息。
- 无效的 JSON 会获得详细的工具错误，以便模型可以自我纠正并重试。
- 如果模型以纯文本回答，运行时会注入临时系统提醒并重试（最多 2 次提醒），然后以 `structured_output_failed` 错误失败。

工具模式验证应用完整的 JSON Schema，包括 `additionalProperties` — 当架构禁止时，意外字段会被拒绝。外部 `$ref` 引用（`http(s)://`、`file://`、跨文档）在编译架构时被拒绝；只允许以 `#` 开头的同文档引用（例如 `#/definitions/item`）。`strict` 标志在工具模式下无效。

分叉模式技能（`context: fork`）作为豁免子会话运行：技能为调用代理生成自己的纯文本答案，不需要调用输出工具。父代理仍然通过工具提交其最终答案。

当模型必须将工具使用与架构约束的最终答案结合时，或当提供者没有原生结构化输出支持时，使用工具模式。参见 [`examples/structured-output-tool-mode.yaml`](https://github.com/docker/docker-agent/blob/main/examples/structured-output-tool-mode.yaml)。

## 架构格式

架构遵循 [JSON Schema](https://json-schema.org/) 规范。常见的架构类型：

### 简单对象

```yaml
schema:
  type: object
  properties:
    name:
      type: string
    count:
      type: integer
    active:
      type: boolean
  required: ["name", "count"]
```

### 对象数组

```yaml
schema:
  type: object
  properties:
    items:
      type: array
      items:
        type: object
        properties:
          id:
            type: string
          value:
            type: number
        required: ["id", "value"]
  required: ["items"]
```

### 枚举值

```yaml
schema:
  type: object
  properties:
    status:
      type: string
      enum: ["pending", "approved", "rejected"]
    priority:
      type: string
      enum: ["low", "medium", "high", "critical"]
  required: ["status"]
```

## 严格模式

`strict` 仅适用于 `native` 模式：它传递给提供者的结构化输出 API。工具模式忽略它，始终针对完整架构进行验证。当 `strict: true` 时，模型被约束为只生成与架构完全匹配的输出。这提供更强的保证，但可能限制模型的灵活性。

- **`strict: false`（默认）** — 模型旨在匹配架构，但可能包含额外字段或轻微变化。
- **`strict: true`** — 模型输出被约束为完全匹配架构。更强的保证。

## 提供者支持

结构化输出支持因提供者而异：

| 提供者 | 支持 | 注意 |
| --- | --- | --- |
| OpenAI | ✓ 完整 | 带有架构验证的原生 JSON 模式 |
| Anthropic | ✓ 原生 / 工具 | 在支持的端点/模型上使用 Beta Messages JSON 架构；工具模式是独立的 |
| Google Gemini | ✓ 完整 | 原生 JSON 模式 |
| AWS Bedrock | ✓ 工具模式 | 当前 Converse 客户端中没有原生 JSON 架构连接 |
| DMR | ⚠️ 有限 | 取决于模型能力 |

对于 Claude，执行取决于路径：原生 Beta Messages、可能忽略 `response_format` 的 OpenAI 兼容主机，或客户端验证的工具模式。Google 组织策略和模型特定限制仍然适用。参见 [Claude 访问路径](/ai/docker-agent/providers/anthropic/#feature-and-access-limits)。

## 示例：数据提取代理

```yaml
agents:
  extractor:
    model: openai/gpt-4o
    description: 从文本中提取结构化数据
    instruction: |
      从提供的文本中提取联系信息。
      以结构化格式返回所有找到的联系人。
    structured_output:
      name: contacts
      description: 提取的联系信息
      strict: true
      schema:
        type: object
        properties:
          contacts:
            type: array
            items:
              type: object
              properties:
                name:
                  type: string
                  description: 联系人全名
                email:
                  type: string
                  description: 电子邮件地址
                phone:
                  type: string
                  description: 电话号码
                company:
                  type: string
                  description: 公司或组织
              required: ["name"]
          total_found:
            type: integer
            description: 找到的联系人总数
        required: ["contacts", "total_found"]
```

## 示例：分类代理

```yaml
agents:
  classifier:
    model: anthropic/claude-sonnet-4-5
    description: 对支持工单进行分类
    instruction: |
      根据支持工单的内容将其分类到适当的类别
      和优先级级别。
    structured_output:
      name: ticket_classification
      strict: true
      schema:
        type: object
        properties:
          category:
            type: string
            enum:
              ["billing", "technical", "account", "feature_request", "other"]
          priority:
            type: string
            enum: ["low", "medium", "high", "urgent"]
          confidence:
            type: number
            minimum: 0
            maximum: 1
            description: 0 到 1 之间的置信度分数
          reasoning:
            type: string
            description: 分类的简要解释
        required: ["category", "priority", "confidence"]
```

> [!WARNING]
> **工具限制**
>
> 使用原生结构化输出时，代理通常无法使用工具，因为其响应格式被约束为架构。相应地设计您的代理工作流 — 原生结构化输出代理最适合单轮分析或提取任务。当代理需要在生成架构约束的最终答案之前调用工具时，使用 `mode: tool`。
