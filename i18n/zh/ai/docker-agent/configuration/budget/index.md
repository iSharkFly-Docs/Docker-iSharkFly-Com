---
title: 预算
description: 限制单次运行可能花费的金额、令牌数或工作时间。
---

# 预算

_限制单次运行可能花费的金额、令牌数或工作时间。_

## 概述

预算为运行设置上限。当超过上限时，运行会停止并显示一条消息，指明触发的确切限制，TUI 在运行过程中会实时跟踪消耗。

每个限制都是可选的，未设置的限制表示无限制，因此您可以限制金额、令牌、时间或任意组合。如果不声明任何预算，运行将不受预算限制，这是默认行为。

有两种声明方式，它们可以组合使用：

| 块 | 范围 |
| --- | --- |
| `budget` | 一个运行范围的上限，对所有代理收费。 |
| `budgets` | 命名预算，代理按名称选择加入。 |

### 运行范围预算

```yaml
agents:
  root:
    model: openai/gpt-4o-mini
    description: 一个受严格限制的代理。
    instruction: 你是一个有帮助的助手。

budget:
  max_cost: 0.50
  max_tokens: 100000
  max_time: 10m
```

| 字段 | 类型 | 描述 |
| --- | --- | --- |
| `max_cost` | number | 最大支出，以美元计。 |
| `max_tokens` | integer | 最大累计令牌数：新输入、缓存读取、缓存写入和输出。 |
| `max_time` | string | 代理工作的最大时间，使用 Go 时间格式（`10m`、`30s`、`1h30m`）。 |

### 命名预算

在顶级 `budgets` 键下按名称定义预算，然后让每个代理在其自己的 `budgets` 字段中列出名称来选择加入。字段相同。

```yaml
budgets:
  shell-work:
    max_cost: 0.03
    max_tokens: 8000
  research:
    max_time: 1m

agents:
  root:
    model: openai/gpt-4o-mini
    description: 执行 shell 工作。
    instruction: 你是一个有帮助的助手。
    budgets: [shell-work]
  researcher:
    model: openai/gpt-4o-mini
    description: 回答问题。
    instruction: 你简洁地回答问题。
    budgets: [shell-work, research]
```

代理可以列出多个预算；所有预算都适用，第一个耗尽的预算会停止运行。运行范围的 `budget` 在任何命名预算之上适用，因此绑定的上限是先用尽的那个。

引用未定义的预算名称是配置错误，会在解析时捕获，而不是静默地使代理不受限制。

## 名称是一个共享池

当多个代理引用相同的预算名称时，它们从**同一个**上限中提取 — 而不是每个都有一个副本。上面的例子中，`root` 和 `researcher` 共享 `shell-work`：它们一起不能花费超过 `$0.03`。

这是有意为之的，也是预算值得拥有的全部原因。如果每个代理收到自己的配额，只需分派到 N 个子代理，运行就可以花费 `max_cost` × N，对于最需要上限的工作负载，上限将毫无意义。

当您想要独立的池时，给代理**不同的预算名称**。

运行范围的 `budget` 也是如此：运行内部的每个子会话（转移的任务、子代理、技能）都从同一个钱包中支出。

压缩模型调用也计入运行范围预算和被压缩代理的命名预算，包括配置了专用压缩模型时。预算耗尽时会跳过基于 LLM 的压缩；钩子提供的摘要仍然可以在不花费令牌的情况下应用。

## 范围：预算跨越会话

支出在**会话**生命周期内累积，跨越您发送的每条消息 — 它不会在每次按回车时重置。每条消息都可以重新花费的 `max_cost: 0.50` 根本不是上限。

启动新会话会开始新的预算。这是每个会话的上限，而不是跨会话的终身配额。

`docker agent serve api` 中的原生运行时在该会话的运行时保持加载状态时，会跨请求执行运行范围和命名预算。代理切换和委托的子会话共享配置的钱包；无关的会话有独立的配额。

预算计数器在内存中，不是持久配额。重启 API 服务器或以其他方式重建运行时会开始新的计数器，即使恢复存储的对话历史和成本总计也是如此。外部 `harness:` 执行不使用原生预算执行循环。

> [!NOTE]
> `max_time` 测量代理实际**工作**的时间 — 它们轮次持续时间的总和 — 而不是会话打开以来的挂钟时间。因为预算跨越会话，而会话在您阅读和输入时处于空闲状态，挂钟时间会让预算在喝咖啡休息时过期：让 TUI 打开十分钟，您的下一条消息会立即触发 `max_time` 为 `2m` 的限制，而代理什么都没做。

## 什么会停止运行

超过任何限制 — 运行范围或命名 — 都会停止运行并产生：

- 记录中的助手消息，命名限制和数量，
- 携带 `budget`、`limit`、`used`、`max`、`config_path` 的 `budget_exceeded` 事件，以及在 `stop_message` 下的助手停止消息本身（仅代理名称、角色、内容和时间戳），
- `warning` 级别的 `notification` 钩子，
- 流结束原因为 `budget_exceeded`，因此停止的运行与完成的运行在遥测中可区分。

消息命名要提高的确切 YAML 路径，因此对于多个预算中哪个触发没有歧义：

```text
Execution stopped after reaching the configured budgets.shell-work.max_cost
limit (used $0.0312 of $0.0300).
```

与 [`max_iterations`](/ai/docker-agent/configuration/agents/) 不同，预算停止是**终止性的** — 没有提示继续的对话框。预算是您故意设置的上限，因此提高它意味着编辑配置而不是回答对话框。

## 评估输出中的预算停止

当使用 `docker agent eval` 评估受预算限制的代理时，预算停止记录为结构化终止。它不是错误，与普通流停止不同：运行输出 JSON 在受影响会话上将其公开为可选的 `eval_result.termination` 对象。

```json
"eval_result": {
  "passed": true,
  "termination": {
    "reason": "budget_exceeded",
    "budget": "run",
    "limit": "max_cost",
    "used": "$0.0312",
    "max": "$0.0300",
    "config_path": "budget.max_cost",
    "message": "Execution stopped after reaching the configured budget.max_cost limit (used $0.0312 of $0.0300)."
  }
}
```

- `reason` 始终是 `budget_exceeded`。其他字段是可选的，从运行时的 `budget_exceeded` 事件通过允许列表复制：只有 `budget`、`limit`、`used`、`max`、`config_path` 和 `message` 会被获取，每个都经过清理（去除无效 UTF-8 和控制字符，限制长度），缺失或不可用时省略。
- 存储的会话（SQLite 数据库和会话 JSON）将停止标记保持在其时间顺序位置，后面紧跟一次从事件嵌入的 `stop_message` 重建的助手停止消息（同样只获取代理名称、角色、内容和时间戳，以相同方式清理）。当事件不携带可用的 `stop_message` 时，标记单独存在；不会从 `termination.message` 创造任何内容。
- 终止是信息性的：它不会改变 `passed`、`failures` 或 `error`。正常完成或因错误失败的运行根本没有 `termination` 字段，在该字段存在之前编写的旧输出加载不变。

## 在 TUI 中跟踪支出

侧边栏的令牌使用面板按名称列出每个活动预算，以及对其声明的每个上限的消耗：

```text
run        $0.12/$0.50 · 12.3K/100.0K · 2m14s/10m
shell-work $0.09/$0.10 · 4.3K/20.0K
```

只有您配置的上限才会显示。每个读数使用侧边栏共享的量表带着色 — 与上下文量表在接近压缩时使用的相同 — 因此预算在达到上限前会变成琥珀色，快到上限时变成红色，即将停止的运行在停止前是可见的。

要查看每个代理花费了多少的视图，请在 `/settings` → 外观中将**侧边栏信息模式**设置为 `Detailed`：代理部分随后会报告每个代理的成本以及其努力程度和上下文。预算行故意不重复该分解 — 相同的数字出现两次会挤满侧边栏最窄的列。每个代理的分割仍然在 `budget_usage` 事件上携带供程序消费者使用，`/cost` 有一个**按代理**部分。

## 限制和注意事项

### 未定价模型不计入 `max_cost`

只有运行时能定价的响应才计入 `max_cost`。没有定价数据的模型 — 未知的模型 ID，或自定义端点如本地或私有部署 — 不贡献任何东西，因为没有诚实的数字可以添加。

这样的运行会发出警告，TUI 将读数标记为 `(unpriced spend)`，而不是因为支出不可见而静默显示低值。要使自定义端点计入，请使用模型级别的 [`cost`](/ai/docker-agent/configuration/models/#custom-token-pricing) 块明确定价：

```yaml
models:
  local:
    provider: openai
    model: my-model
    base_url: http://localhost:8000/v1
    cost:
      input: 0.15
      output: 0.60

agents:
  root:
    model: local
    description: 具有真实成本核算的本地服务代理。
    instruction: 你是一个有帮助的助手。

budget:
  max_cost: 0.50
```

### 限制在轮次边界检查

运行在轮次之间检查，因此最多可以超出已经在进行的轮次。特别是 `max_time` 不会中断已经开始的模型调用或工具；运行在达到限制后的第一个边界处停止。

这与 [`max_iterations`](/ai/docker-agent/configuration/agents/) 具有相同的粒度，它将上限排除在流式热路径之外。设置限制时留一点余量，而不是设置在您不能超过的确切数字。

### 这里的 `max_tokens` 不是模型的 `max_tokens`

预算中的 `max_tokens` 是整个运行中令牌的**累计**计数：新输入、缓存读取输入、缓存写入输入和输出都计入其中。它与提供者或模型级别的 [`max_tokens`](/ai/docker-agent/configuration/models/) 无关，后者限制单个响应的输出。

它也不是会话的上下文长度：压缩会重置上下文长度，而预算会继续计数。

## 示例

仅限制金额，让运行花费所需的时间：

```yaml
agents:
  root:
    model: openai/gpt-4o
    description: 成本受限的代理。
    instruction: 你是一个有帮助的助手。

budget:
  max_cost: 5.00
```

为无人值守作业限制工作时间：

```yaml
agents:
  root:
    model: openai/gpt-4o-mini
    description: 时间受限的代理。
    instruction: 你是一个有帮助的助手。
    toolsets:
      - type: shell

budget:
  max_time: 15m
```

有关可运行的配置，请参阅 [`examples/budget.yaml`](https://github.com/docker/docker-agent/blob/main/examples/budget.yaml)。
