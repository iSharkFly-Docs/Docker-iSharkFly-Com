---
title: 用户提示工具
description: 在智能体执行期间向用户提问并收集交互式输入。
---

# 用户提示工具

_在智能体执行期间向用户提问并收集交互式输入。_

## 概述

用户提示工具允许智能体在执行期间向用户提问并收集输入。这使得智能体在继续之前需要澄清、确认或额外信息的交互式工作流成为可能。

> [!NOTE]
> **何时使用**
>
> - 当智能体在继续之前需要澄清时
> - 收集凭据或配置值
> - 呈现选择并获取用户决定
> - 确认破坏性或重要操作

## 配置

```yaml
agents:
  assistant:
    model: openai/gpt-4o
    description: 交互式助手
    instruction: |
      你是一个有用的助手。当你需要用户的信息时，
      使用 user_prompt 工具询问他们。
    toolsets:
      - type: user_prompt
      - type: filesystem
      - type: shell
```

## 工具接口

`user_prompt` 工具接受以下参数：

| 参数 | 类型   | 必需 | 描述                                                                                        |
| --------- | ------ | -------- | -------------------------------------------------------------------------------------------------- |
| `message` | string | ✓        | 要显示的问题或提示。                                                                 |
| `title`   | string | ✗        | TUI 中对话窗口的可选标题。未提供时默认为 `"Question"`。       |
| `schema`  | object | ✗        | 定义预期响应结构（对象或原语）的 JSON Schema。                        |

## 响应格式

工具返回 JSON 响应：

```json
{
  "action": "accept",
  "content": {
    "field1": "user value",
    "field2": true
  }
}
```

### 操作值

| 操作    | 含义                                    |
| --------- | ------------------------------------------ |
| `accept`  | 用户提供了响应（检查 `content`） |
| `decline` | 用户拒绝回答                    |
| `cancel`  | 用户取消了提示                  |

## Schema 示例

### 简单字符串输入

```json
{
  "type": "string",
  "title": "API Key",
  "description": "输入您的 API 密钥"
}
```

### 多选

```json
{
  "type": "string",
  "enum": ["development", "staging", "production"],
  "title": "环境",
  "description": "选择目标环境"
}
```

### 布尔确认

```json
{
  "type": "boolean",
  "title": "确认",
  "description": "您确定要继续吗？"
}
```

### 带多字段的对象

```json
{
  "type": "object",
  "properties": {
    "username": {
      "type": "string",
      "description": "您的用户名"
    },
    "password": {
      "type": "string",
      "description": "您的密码"
    },
    "remember": {
      "type": "boolean",
      "description": "记住凭据"
    }
  },
  "required": ["username", "password"]
}
```

### 数字输入

```json
{
  "type": "integer",
  "title": "端口号",
  "description": "输入端口号（1024-65535）",
  "minimum": 1024,
  "maximum": 65535
}
```

## 示例用法

以下是智能体如何使用用户提示工具：

```text
智能体：我需要部署此应用程序。让我询问要部署到哪个环境。

[调用 user_prompt，message: "我应该部署到哪个环境？"
 和 schema 带有 enum: ["development", "staging", "production"]]

用户选择: "staging"

智能体：好的，我将部署到 staging。让我确认此操作。

[调用 user_prompt，message: "部署到 staging？这将替换当前版本。"
 和 schema 带有 type: "boolean"]

用户确认: true

智能体：正在部署到 staging...
```

## UI 呈现

提示的显示方式取决于界面：

- **TUI**：显示带有适当输入控件的交互式对话框
- **CLI（exec 模式）**：打印提示并从 stdin 读取
- **API/MCP**：向客户端返回引出请求

> [!TIP]
> **最佳实践**
>
> 提供清晰、简洁的消息。包括您为什么要询问以及信息将如何使用的上下文。使用带有描述的 schema 来指导用户了解预期的输入格式。

## 处理响应

智能体应该处理所有可能的操作：

- **accept**：处理 `content` 并继续
- **decline**：确认并尝试替代方法或解释需要什么
- **cancel**：优雅地停止当前操作

> [!WARNING]
> **上下文要求**
>
> 用户提示工具需要配置引出处理器。它在 TUI 和 CLI 模式下工作，但可能不在所有上下文中可用（例如，某些 MCP 客户端配置）。
