---
title: 后台智能体工具
description: 并发分发工作给子智能体并异步收集结果。
---

# 后台智能体工具

_并发分发工作给子智能体并异步收集结果。_

## 概述

后台智能体工具允许协调器并发地将工作分发给子智能体，并异步收集结果。与 [transfer_task](/ai/docker-agent/tools/transfer-task/)（会阻塞直到子智能体完成）不同，后台智能体任务并行运行——协调器可以启动多个任务、执行其他工作，然后稍后检查它们。

## 可用工具

| 工具                     | 描述                                                     |
| ------------------------ | --------------------------------------------------------------- |
| `run_background_agent`   | 在后台启动子智能体任务；返回任务 ID     |
| `list_background_agents` | 列出所有后台任务及其状态和运行时间         |
| `view_background_agent`  | 按 ID 查看任务的实时输出或最终结果                |
| `stop_background_agent`  | 按 ID 取消正在运行的任务                                     |
| `wait_background_agents` | 等待指定任务完成并收集其结果    |

### `run_background_agent` 参数

| 参数         | 类型   | 必需 | 描述                                                                 |
| ----------------- | ------ | -------- | --------------------------------------------------------------------------- |
| `agent`           | string | ✓        | 要运行的子智能体名称。必须在调用者的 `sub_agents` 中列出。 |
| `task`            | string | ✓        | 子智能体应完成的任务的清晰简洁描述。        |
| `expected_output` | string | ✗        | 可选的调用者期望结果格式描述。               |

`run_background_agent` 返回一个**任务 ID** 字符串。子智能体运行的工具继承父会话的权限。由于后台任务以非交互方式运行，任何通常需要提示用户批准的工具调用将被自动拒绝。要允许后台智能体运行变更工具，您必须在父会话中明确批准它们（例如通过 YOLO 模式或明确的允许规则）。

后台委派与 `transfer_task` 共享相同的运行时保护：委派循环会被拒绝，链的上限为 10 个嵌套委派。请参阅[委派限制](/ai/docker-agent/tools/transfer-task/#delegation-limits)。

### `view_background_agent` 和 `stop_background_agent` 参数

| 参数 | 类型   | 必需 | 描述                                                    |
| --------- | ------ | -------- | -------------------------------------------------------------- |
| `task_id` | string | ✓        | 由 `run_background_agent` 或 `list_background_agents` 返回的任务 ID。 |

`list_background_agents` 不需要参数。

### `wait_background_agents` 参数

| 参数  | 类型     | 必需 | 描述                                                              |
| ---------- | -------- | -------- | ------------------------------------------------------------------------ |
| `task_ids` | string[] | ✓        | 由 `run_background_agent` 返回的 1-100 个不同任务 ID。               |
| `timeout`  | integer  | ✗        | 等待整个组的最大秒数。默认 `300`，最大 `3600`；`0` 使用默认值。 |

首先启动所有独立任务，然后使用它们的 ID 调用 `wait_background_agents`：

```json
{"task_ids": ["agent_task_a", "agent_task_b"], "timeout": 300}
```

该工具等待**所有指定的任务**，包括失败或已停止的任务，无需轮询。它返回 JSON，包含：

- `all_done`：每个请求任务的执行都已退出。这**不**意味着每个任务都成功了：在继续依赖工作之前检查每个任务的 `status`。
- `timed_out`：当共享超时到期时存在且为 `true`。
- `tasks`：结果按 `task_ids` 相同顺序排列，每个包含 `task_id`、`status` 和 `done`，以及可用时的 `output` 或 `error`。每个任务的输出/错误文本上限为 4 KiB；`truncated: true` 意味着使用 `view_background_agent` 获取完整结果。

超时返回可用结果和实时输出，而不会停止未完成的任务。再次调用该工具继续等待；已完成的任务立即返回其缓存结果。取消等待也会让任务继续运行，并返回带有可用任务结果的工具错误。运行时关闭仍然像往常一样停止后台任务。

已停止的任务在其执行仍在关闭时可能有 `done: false`。join 等待执行退出，而不仅仅是等待停止请求被确认。未知或已清除的 ID 单独报告为 `status: "not_found"`，使 `all_done` 保持为 false，并使结果成为工具错误；其他请求的任务仍然会被 join。已完成的任务可能在达到任务历史限制时被清除，因此在分发更多任务之前收集它们的结果。

这是一个同步工具，不是工作空间隔离：并发编码智能体仍然需要单独的工作空间以避免冲突的编辑。

## 配置

```yaml
toolsets:
  - type: background_agents
```

无配置选项。需要智能体配置了 `sub_agents`，以便后台任务有智能体可分发。

## 示例

```yaml
agents:
  coordinator:
    model: openai/gpt-4o
    description: 协调并行研究
    instruction: 分发研究任务并综合结果。
    sub_agents: [researcher]
    toolsets:
      - type: background_agents
      - type: think

  researcher:
    model: openai/gpt-4o
    description: 网络研究员
    instruction: 彻底研究主题。
    toolsets:
      - type: mcp
        ref: docker:duckduckgo
```

> [!TIP]
> **何时使用**
>
> 当协调器需要将工作并行分发给多个专家时使用 `background_agents`——例如，同时研究多个主题或并行运行独立的代码分析。

TUI 侧边栏的智能体部分在后台任务执行时显示 **Background: N running**。计数也出现在折叠的侧边栏中，即使它们使用相同的智能体也会单独计算任务，并在前台智能体完成后保持可见。任务在执行和清理完成后离开计数，包括失败或取消的任务。隐藏智能体部分会隐藏计数。

对于远程会话，计数跟踪连接时收到的任务生命周期事件；连接之前已经运行的任务或在恢复期间丢失的事件可能不会反映出来。使用 `list_background_agents` 获取权威的任务列表。

在 TUI 中，每个后台任务的令牌使用量是实时计算的：侧边栏的智能体面板在其名单行上显示子智能体的上下文使用百分比，智能体检查器显示其确切的令牌计数，任务的成本加入会话总计。

## 使用 Harness 子智能体

后台智能体同样适用于 [harness 支持的子智能体](/ai/docker-agent/features/harnesses/)——由外部编码 CLI（如 Claude Code 或 Codex）驱动的子智能体。这使您可以并行分发多个独立的编码任务：

```yaml
agents:
  root:
    model: anthropic/claude-sonnet-4-5
    description: 分发编码任务的协调器
    instruction: |
      并行分发前端和后端任务，
      然后收集结果并生成摘要。
    sub_agents:
      - claude-coder
      - codex-coder
    toolsets:
      - type: background_agents

  claude-coder:
    description: 前端专家（Claude Code）
    harness:
      type: claude-code
      effort: medium

  codex-coder:
    description: 后端专家（Codex）
    harness:
      type: codex
```

协调器为每个编码任务调用 `run_background_agent`，然后使用所有任务 ID 调用 `wait_background_agents` 来 join 并收集结果。它可以使用 `list_background_agents` 和 `view_background_agent` 单独检查实时进度。

> [!NOTE]
> **Harness 工具集被忽略**
>
> Harness 智能体使用外部 CLI 自己的工具——在 harness 智能体上配置的任何 `toolsets:` 都会被静默忽略。请参阅[编码 Harness](/ai/docker-agent/features/harnesses/) 了解详情和注意事项。

请参阅 [`examples/coding_harness_background_agents.yaml`](https://github.com/docker/docker-agent/blob/main/examples/coding_harness_background_agents.yaml) 获取完整配置。
