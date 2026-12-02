---
title: Transfer Task 工具
description: 在多智能体设置中将任务委派给子智能体。
---

# Transfer Task 工具

_在多智能体设置中将任务委派给子智能体。_

## 概述

`transfer_task` 工具允许智能体将任务委派给专门的子智能体并接收其结果。这是多智能体编排的核心机制。

**您不需要手动添加它**——当智能体配置了 `sub_agents` 时它自动可用。

## 空闲流恢复

当委派的模型连接在产生任何响应负载之前变为空闲时，`transfer_task` 重试该流一次并发出警告。重试配额属于完整的直接委派子运行：它只能在该子项的所有回合和回退模型中消费一次。嵌套的原生 `transfer_task` 以新的配额开始自己的子运行，而不是继承调用者的；后台委派没有配额。当取消或运行预算阻止时跳过重试，在部分内容、推理、媒体或工具调用数据到达后永远不会尝试，以防止重复输出或工具执行。

## 配置

当设置 `sub_agents` 时，工具隐式启用：

```yaml
agents:
  coordinator:
    model: openai/gpt-4o
    description: 协调跨专家的工作
    instruction: 分析请求并委派给正确的专家。
    sub_agents: [developer, researcher]

  developer:
    model: anthropic/claude-sonnet-4-5
    description: 专业软件开发者
    instruction: 编写干净的、生产就绪的代码。
    toolsets:
      - type: filesystem
      - type: shell

  researcher:
    model: openai/gpt-4o
    description: 网络研究员
    instruction: 在线搜索信息。
    toolsets:
      - type: mcp
        ref: docker:duckduckgo
```

协调器智能体自动获得一个 `transfer_task` 工具，可以委派给 `developer` 或 `researcher`。

## 工具接口

`transfer_task` 工具接受三个参数：

| 参数         | 类型   | 必需 | 描述                                                                                 |
| ----------------- | ------ | -------- | ------------------------------------------------------------------------------------------- |
| `agent`           | string | ✓        | 要委派给的子智能体名称。必须在调用者的 `sub_agents` 下列出。        |
| `task`            | string | ✓        | 子智能体应完成的任务的清晰简洁描述。                        |
| `expected_output` | string | ✓        | 调用者期望返回的结果/格式描述。                                   |

调用阻塞直到子智能体返回其结果，该结果成为工具的响应。对于非阻塞并行委派，请改用 [`background_agents`](/ai/docker-agent/tools/background-agents/)。

## 委派限制

子智能体可以有自己的 `sub_agents`，因此支持多级委派链。两个运行时保护措施保持链的合理性，适用于 `transfer_task` 和 `run_background_agent`：

- **循环被拒绝。**针对已经是活动委派链一部分的智能体的委派（例如 `a -> b -> a`）失败并返回命名循环的错误。
- **深度上限为 10 个嵌套委派。**根智能体委派给其第一个子智能体计为深度 1；超过上限的调用失败并返回说明尝试深度的错误。

被拒绝的委派向调用智能体返回工具错误，并且永远不会启动子智能体。

> [!TIP]
> **另请参阅**
>
> 对于并行任务委派，请参阅[后台智能体](/ai/docker-agent/tools/background-agents/)。对于多智能体模式，请参阅[多智能体](/ai/docker-agent/concepts/multi-agent/)。
