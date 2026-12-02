---
title: 调度器工具
description: 安排指令在某个时间或按循环间隔运行。
---

# 调度器工具

_安排指令在某个时间或按循环间隔运行。_

## 概述

调度器工具集让智能体在会话期间在选定的时间或重复的节奏上使某事发生。您给它一个指令和一个时间表；当时间表到期时，指令被传回智能体，然后智能体使用其正常工具（`shell`、`api`、`fetch` 等）执行操作。

调度器本身不运行 shell 或 API 调用。当时间表触发时，它通过运行时的回调机制将指令注入智能体循环——与 [`background_jobs`](/ai/docker-agent/tools/background-jobs/) 用来报告已完成工作的相同原语——智能体决定如何行动。这使每个操作都在智能体的正常工具和权限下，而不是添加第二个无人值守的
命令运行器。

> [!NOTE]
> 时间表仅在会话运行时触发（交互式 TUI 或服务器模式），并且不会在重启之间持久化。调度需要支持回调的主机；如果不支持，`create_schedule` 返回错误。

## 配置

```yaml
toolsets:
  - type: scheduler
```

无配置选项。

## 工具

| 工具 | 描述 |
| --- | --- |
| `create_schedule` | 注册在某个时间或间隔运行的指令。 |
| `list_schedules` | 列出活动时间表及其 ID、规格和下次触发时间。 |
| `cancel_schedule` | 按 ID 删除时间表。 |

### `create_schedule`

| 参数 | 必需 | 描述 |
| --- | --- | --- |
| `prompt` | 是 | 时间表触发时传递给智能体的指令。 |
| `when` | 是 | 何时触发（请参阅[时间表规格](#schedule-specs)）。 |
| `name` | 否 | 可选的人类可读标签。 |

返回新时间表的 ID 及其下次触发时间。

### `cancel_schedule`

| 参数 | 必需 | 描述 |
| --- | --- | --- |
| `id` | 是 | 要取消的时间表 ID（来自 `create_schedule` 或 `list_schedules`）。 |

## 时间表规格

`when` 参数接受：

| 形式 | 含义 | 示例 |
| --- | --- | --- |
| `in:<duration>` | 一次性，延迟后 | `in:10m` |
| `at:<RFC3339>` | 一次性，在绝对未来时间 | `at:2026-07-14T09:00:00Z` |
| `every:<duration>` | 循环，固定间隔 | `every:1h` |
| `minutely` / `hourly` / `daily` / `weekly` | 循环预设间隔 | `hourly` |

持续时间使用 Go 的持续时间语法（`30s`、`15m`、`2h`）。预设和 `every:` 间隔从时间表创建时间开始测量（例如 `hourly` 在创建后每小时触发），不与挂钟时段对齐。

> [!IMPORTANT]
> **循环时间表有一分钟最小值。**每次触发向智能体循环注入一条消息，通常消耗一个 LLM 回合，因此 `every:` 值低于 `1m` 被拒绝——像 `every:1s` 代替 `every:1h` 这样的输入错误否则会成为失控的令牌消耗。一次性时间表（`in:` / `at:`）不受限制，因为它们只触发一次。

## 示例

```yaml
agents:
  root:
    model: openai/gpt-5-mini
    description: 监控助手
    instruction: |
      每 15 分钟，运行 `git fetch` 并告诉我 origin/main 是否移动了。
    toolsets:
      - type: scheduler
      - type: shell
```

智能体调用：

```text
create_schedule(prompt="运行 git fetch 并报告 origin/main 是否移动了", when="every:15m")
```

每 15 分钟它被提醒，使用 `shell` 工具运行命令，然后报告回来。

> [!TIP]
> **何时使用**
>
> 在长时间运行的会话期间，对循环监控、定时一次性任务和无人值守的维护循环使用调度器。对于应立即运行并等待的工作，请改用 [`background_jobs`](/ai/docker-agent/tools/background-jobs/)。
