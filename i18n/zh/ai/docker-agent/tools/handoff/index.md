---
title: Handoff 工具
description: 将活动对话移交给同一配置中定义的另一个本地智能体。
---

# Handoff 工具

_将活动对话移交给同一配置中定义的另一个本地智能体。_

## 概述

`handoff` 工具允许智能体将**当前对话**的控制权转移给**同一配置文件**中的另一个智能体。与委派子任务并收集结果的 [`transfer_task`](/ai/docker-agent/tools/transfer-task/) 不同，`handoff` 重新连接会话，使接收智能体直接与用户继续对话。

这是 **handoffs 路由**的核心机制——一种模式，其中路由器智能体对用户的请求进行分类，然后将其移交给专家，专家然后拥有会话的其余部分。

> [!NOTE]
> **仅限本地**
>
> `handoff` 工具仅通过本地名称定位**同一**配置文件中声明的智能体。它**不**打开网络连接。要通过网络委派给远程智能体，请改用 [A2A 工具集](/ai/docker-agent/tools/a2a/)。

## 配置

当智能体声明非空的 `handoffs:` 列表时，该工具隐式启用。您**不**需要在 `toolsets:` 下添加 `- type: handoff`——它不是工具集类型。

```yaml
agents:
  router:
    model: openai/gpt-4o
    description: 将问题路由到正确的专家
    instruction: |
      对用户的问题进行分类，并移交给最合适的
      专家。如果不确定，先问一个澄清问题。
    handoffs: [billing, support]

  billing:
    model: openai/gpt-4o
    description: 计费专家
    instruction: 回答计费问题。

  support:
    model: openai/gpt-4o
    description: 技术支持专家
    instruction: 帮助解决技术问题。
```

路由器智能体自动获得一个 `handoff` 工具，可以调用它将对话切换到 `billing` 或 `support`。

## 工具接口

`handoff` 工具接受一个参数：

| 参数 | 类型   | 必需 | 描述                                                       |
| --------- | ------ | -------- | ----------------------------------------------------------------- |
| `agent`   | string | ✓        | 要移交对话的智能体的本地名称。      |

只有当前智能体的 `handoffs:` 字段中列出的名称是有效目标。

> [!TIP]
> **另请参阅**
>
> 对于子任务委派（调用者保持控制，等待结果），请参阅 [Transfer Task](/ai/docker-agent/tools/transfer-task/)。对于网络上的远程智能体连接，请参阅 [A2A 工具集](/ai/docker-agent/tools/a2a/)。有关更广泛的模式，请参阅 [Handoffs 路由](/ai/docker-agent/concepts/multi-agent/#handoffs-routing)。
