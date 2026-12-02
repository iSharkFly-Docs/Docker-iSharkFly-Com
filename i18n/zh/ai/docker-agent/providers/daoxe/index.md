---
title: DaoXE
description: 在 Docker Agent 中使用 DaoXE 模型。
---

# DaoXE

_在 Docker Agent 中使用 DaoXE 模型。_

## 概述

[DaoXE](https://daoxe.com) 是一个多模型 LLM 网关，在单一 OpenAI 兼容端点后面提供来自多个供应商的模型。Docker Agent 包含对 DaoXE 的内置支持作为使用全局端点的别名提供商。

## 设置

1. 从您的 DaoXE 账户仪表板创建 API 密钥。
2. 设置环境变量：

   ```bash
   export DAOXE_API_KEY=your-api-key
   ```

## 使用

### 内联语法

```yaml
agents:
  root:
    model: daoxe/<model-id>
    description: 使用 DaoXE 的助手
    instruction: 你是一个有帮助的助手。
```

### 命名模型

```yaml
models:
  daoxe_model:
    provider: daoxe
    model: <model-id>
    temperature: 0.7
    max_tokens: 8192

agents:
  root:
    model: daoxe_model
    description: 使用 DaoXE 的助手
    instruction: 你是一个有帮助的助手。
```

## 可用模型

DaoXE 的目录是账户范围的，并且随时间变化：随着上游供应商发布新模型会出现。使用以下命令列出您的账户可以调用的模型 ID：

```bash
curl https://api.daoxe.com/v1/models \
  -H "Authorization: Bearer $DAOXE_API_KEY"
```

使用该响应中的任何 ID 作为 `model` 值。Docker Agent 对 DaoXE 的默认值是 `claude-sonnet-4-6`。
