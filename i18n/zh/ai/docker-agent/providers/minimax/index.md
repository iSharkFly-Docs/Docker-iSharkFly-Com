---
title: MiniMax
description: 在 Docker Agent 中使用 MiniMax AI 模型。
---

# MiniMax

_在 Docker Agent 中使用 MiniMax AI 模型。_

## 概述

MiniMax 通过 OpenAI 兼容 API 提供 AI 模型。Docker Agent 包含对 MiniMax 的内置支持作为别名提供商。

## 设置

1. 从 [MiniMax](https://www.minimaxi.com/) 获取 API 密钥
2. 设置环境变量：

   ```bash
   export MINIMAX_API_KEY=your-api-key
   ```

## 使用

### 内联语法

使用 MiniMax 的最简单方式：

```yaml
agents:
  root:
    model: minimax/MiniMax-M2.5
    description: 使用 MiniMax 的助手
    instruction: 你是一个有帮助的助手。
```

### 命名模型

更多参数控制：

```yaml
models:
  minimax_model:
    provider: minimax
    model: MiniMax-M2.5
    temperature: 0.7
    max_tokens: 8192

agents:
  root:
    model: minimax_model
    description: 使用 MiniMax 的助手
    instruction: 你是一个有帮助的助手。
```

## 可用模型

查看 [MiniMax 文档](https://www.minimaxi.com/document/introduction)了解当前模型目录。

| 模型                    | 描述                                     |
| ------------------------ | ----------------------------------------------- |
| `MiniMax-M2.5`           | 峰值性能，204K 上下文                  |
| `MiniMax-M2.5-highspeed` | 与 M2.5 相同但更快（约 100 tps）              |
| `MiniMax-M2.1`           | 多语言编程能力         |
| `MiniMax-M2.1-highspeed` | M2.1 的更快变体（约 100 tps）               |
| `MiniMax-M2`             | 代理能力，高级推理        |

## 工作原理

MiniMax 在 Docker Agent 中作为内置别名实现：

- **API 类型：** OpenAI 兼容（`openai`）
- **基础 URL：** `https://api.minimax.io/v1`
- **令牌变量：** `MINIMAX_API_KEY`

## 示例：代码助手

```yaml
agents:
  coder:
    model: minimax/MiniMax-M2.5
    description: 使用 MiniMax 的代码助手
    instruction: |
      你是使用 MiniMax M2.5 的专家程序员。
      编写干净、文档完善的代码。
      遵循所用语言的最佳实践。
    toolsets:
      - type: filesystem
      - type: shell
      - type: think
```
