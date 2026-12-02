---
title: 会话上下文工具
description: 将以前的会话作为当前会话的上下文引用。
---

# 会话上下文工具

_将以前的会话作为上下文引用，无需手动导出/导入。_

## 概述

`session_context` 工具集让智能体发现早期会话，并将其中一个作为当前会话的上下文拉入。它消除了将对话导出为 HTML 然后使用 `@` 提及重新附加的手动变通方法。

工具表面是两个只读工具：

| 工具            | 描述                                                                                                  |
| --------------- | ------------------------------------------------------------------------------------------------------------ |
| `list_sessions` | 列出以前的会话（最近的在前）及其 ID、标题、创建时间和消息计数。                  |
| `read_session`  | 返回以前会话的文字记录，按 ID 或相对引用如 `-1`。                      |

智能体当前运行的会话永远不会被 `list_sessions` 列出，也不能被 `read_session` 读取（循环引用返回错误）。

## 配置

```yaml
toolsets:
  - type: session_context
```

无配置选项。两个工具都是只读的，针对运行时已经用于持久化的相同会话存储操作。

以标准方式将工具集限制为工具子集：

```yaml
# 可以浏览但永远不会将完整文字记录拉入上下文的智能体。
toolsets:
  - type: session_context
    tools:
      - list_sessions
```

## 选择会话

`read_session` 接受两种形式：

- `list_sessions` 返回的具体 ID，例如 `read_session("a1b2c3...")`。
- 相对引用：`-1` 是最近的会话，`-2` 是第二最近的，依此类推。相对引用根据 `list_sessions` 使用的相同排序（最近的在前）解析，不包括子会话。

## 文字记录大小

长会话可能会溢出当前上下文窗口，因此 `read_session` 对渲染的文字记录设置上限。当文字记录大于预算时，最旧的消息被删除（最近的通常对继续工作最有用），并记录省略了多少条消息：

```text
[12 earlier message(s) omitted to fit the context budget; showing the most recent 8]
```

## 注意

- `list_sessions` 默认为 20 个会话，上限为 100；传递 `limit` 请求更少。
- 当找不到会话、无法解析引用或指向当前会话时，`read_session` 返回错误。
- 两个工具都是只读的：它们永远不会修改、分支或删除会话。

## 示例

请参阅 [`examples/session_context.yaml`](https://github.com/docker/docker-agent/blob/main/examples/session_context.yaml) 获取完整的工作示例。
