---
title: 管理上下文和压缩
description: 如何防止长时间运行的 Docker Agent 会话填满模型的上下文窗口：自动和按需压缩、修剪工具结果，以及读取上下文仪表。
---

# 管理上下文和压缩

_如何防止长时间运行的会话填满模型的上下文窗口。_

## 为什么长会话会填满上下文窗口

每个模型都有一个固定的上下文窗口——每次请求可以读取的最大 token 数量。随着会话的增长，系统提示、工具定义、提示文件和完整的消息历史（包括每个工具调用及其结果）都会计入该预算。长时间运行的 Agent——读取许多文件、运行许多命令或只是持续聊天一段时间——最终会接近限制。一旦请求无法容纳，模型提供商会拒绝它，会话就会停滞。

Docker Agent 通过**压缩**来解决这个问题：用 AI 生成的紧凑摘要替换对话的旧部分，释放空间以便会话继续进行。本指南介绍您可以使用的选项——自动压缩、按需压缩和修剪单个工具结果——以及如何读取上下文仪表以了解会话的当前状态。

## 让 Docker Agent 自动压缩

默认情况下，每个 Agent 在估计的 token 使用量超过模型上下文窗口的 **90%** 时会主动压缩自己的会话：

```yaml
agents:
  root:
    model: anthropic/claude-sonnet-4-5
    description: A long-running research assistant
    instruction: You are a helpful assistant.
```

无需配置即可获得此行为——默认已启用。三个字段可让您调整它：

| 字段 | 位置 | 描述 |
| --- | --- | --- |
| `session_compaction` | agent | 设置为 `false` 可完全禁用此 Agent 的自动压缩（包括主动阈值触发和溢出后自动恢复）。手动 `/compact` 命令仍然有效。默认值：`true`。 |
| `compaction_threshold` | agent 或 model | 触发主动压缩的上下文窗口比例（大于 `0`，最多为 `1`）。模型级设置优先于 Agent 级设置。默认值：`0.9`。 |
| `compaction_model` | agent、model 或 provider | 将压缩（摘要生成）调用委托给不同的、通常更便宜更快的模型。Agent 级设置优先，然后是模型级设置，最后是提供商级默认值。 |

降低阈值可以更早压缩，使单个请求更小更便宜；提高阈值可以在第一次摘要发生之前在上下文中保留更多逐字历史记录：

```yaml
models:
  primary:
    provider: anthropic
    model: claude-sonnet-4-5
    # 在窗口的 80% 而不是默认的 90% 时压缩。
    compaction_threshold: 0.8
```

压缩本身是一个模型调用——将完整对话输入模型并要求生成摘要——它是会话中最昂贵的调用，仅仅因为它是在上下文最大时运行的调用。很少有理由在它上面花费您的主要推理模型。将 `compaction_model` 指向更小的模型；所有其他调用仍在主模型上运行：

```yaml
models:
  primary:
    provider: anthropic
    model: claude-sonnet-4-5
    compaction_model: fast
  fast:
    provider: anthropic
    model: claude-haiku-4-5
```

> [!IMPORTANT]
> **上下文窗口不匹配**
>
> 如果 `compaction_model` 的上下文窗口比主模型**小**，Docker Agent 会针对较小的窗口触发压缩，以便摘要调用始终可以摄取完整对话。将主模型与上下文窗口至少一样大的压缩模型配对，以保持主动触发与主模型窗口对齐。
>
> 当此限制适用时，`/context` 标题和侧边栏的上下文仪表会显示此上限：`/context` 标题显示第二行"compaction cap: `<model>` • `<N>` tokens"，侧边栏显示简短的"⚠ capped"标记。实时会话行不带上限措辞；侧边栏标记故意不重复模型名称或数字——`/context` 标题是报告限制小于主模型自身窗口的原因的唯一权威来源。

仅当您特别希望会话保留完整、未删节的历史记录并愿意冒触及上下文限制的风险时才禁用压缩：

```yaml
agents:
  archivist:
    model: anthropic/claude-sonnet-4-5
    description: An assistant that never auto-compacts its sessions.
    instruction: You keep full conversation history and never lose context.
    session_compaction: false
```

请参阅 [`examples/compaction_model.yaml`](https://github.com/docker/docker-agent/blob/main/examples/compaction_model.yaml) 和 [`examples/compaction_threshold.yaml`](https://github.com/docker/docker-agent/blob/main/examples/compaction_threshold.yaml) 获取完整配置，以及模型配置参考中的[委托会话压缩](/ai/docker-agent/configuration/models/#delegating-session-compaction)获取完整的字段级详细信息。

## 按需压缩

您不必等待自动阈值。两个 TUI 命令可让您直接控制：

- **`/compact`** — 立即摘要和压缩当前会话的历史记录，无论上下文窗口有多满。在开始不需要早期细节的新工作阶段之前很有用。
- **`/context`** — 打开上下文窗口分解：每个类别的估计 token（系统提示、工具定义、提示文件、消息、工具结果、压缩摘要），一个**实时会话**视图列出当前会话以及每个具有自己上下文预算的正在运行的子 Agent 会话，以及附件和提示文件的按文件清单。当发生压缩时，对话框还会显示最近压缩摘要的逐字文本，保留硬换行并将长行软换行到对话框宽度。

从 `/context`，使用方向键选择任何实时会话并按 <kbd>Enter</kbd> 显式压缩它——包括子 Agent 的会话，而不仅仅是主会话。这是跨 Agent 压缩发生的唯一方式：没有子 Agent 会话的空闲触发自动压缩，因此长时间运行的后台 Agent 保持在您的控制之下。请求被排队到目标会话自己的运行循环中，并在模型轮次之间的下一个安全点应用，因此它永远不会破坏正在进行的轮次。

```bash
$ docker agent run agent.yaml
# ... 工作一段时间 ...
# 输入 /context 查看当前分解，或 /compact 立即摘要
```

## 修剪工具结果以节省空间

压缩一次性处理整个对话。对于由几个过大的工具结果主导的会话——完整的构建日志、大型文件转储——三个 Agent 级字段可让您在它到达压缩之前限制损害：

| 字段 | 它限制什么 | 行为 |
| --- | --- | --- |
| `max_tool_result_tokens` | 每个工具结果，在添加到会话时 | 过大的结果被**中间截断**：保留头部和尾部（通常是最有信息量的部分），删除的中间部分被截断标记替换。 |
| `max_old_tool_call_tokens` | **旧**工具调用参数和结果的总预算 | 一旦较旧的工具调用超过预算，它们的内容将被占位符完全替换——释放上下文空间而不触及最近的、仍然相关的调用。 |
| `num_history_items` | 保留在历史记录中的非系统对话消息数量 | 消息**数量**限制，不是 token 预算。一旦超过计数，最旧的非保护消息首先被删除；**系统和用户消息始终受保护**，永远不会被计入或通过此限制删除，因此组装的历史记录可以超过 `num_history_items`，即使在长时间的单轮 Agent 循环中，每条用户消息都会保留。 |

`max_tool_result_tokens` 和 `max_old_tool_call_tokens` 近似为 `len/4` token（每个字符约 4 个 token 的行业经验法则）；`num_history_items` 计数消息，不是 token。这三个默认都禁用（`0`）。设置正值以启用它们：

```yaml
agents:
  root:
    model: anthropic/claude-sonnet-4-5
    description: An assistant whose tool results are capped at ~2000 tokens each.
    instruction: |
      You are a helpful assistant with shell access. Very large command
      outputs are truncated in the middle — the beginning and end are
      always preserved, and a marker shows where content was removed.
    max_tool_result_tokens: 2000
    toolsets:
      - type: shell
```

> [!TIP]
> **结合使用两者**
>
> `max_tool_result_tokens` 在记录时限制每个结果；`max_old_tool_call_tokens` 从不再新鲜的调用中回收空间。在工具密集型 Agent（shell、filesystem）上结合使用它们，以在接近压缩阈值之前保持会话精简。

请参阅 [`examples/max_tool_result_tokens.yaml`](https://github.com/docker/docker-agent/blob/main/examples/max_tool_result_tokens.yaml) 获取完整示例，以及 [Agent 配置](/ai/docker-agent/configuration/agents/#properties-reference) 获取完整的字段参考。

## 读取上下文仪表

TUI 侧边栏的 token 使用部分（以及 [精简 TUI](/ai/docker-agent/features/tui/#lean-tui) 状态栏中的填充条）随着会话接近其压缩阈值会颜色升级，以便您可以在请求失败之前看到问题：

| 状态 | 颜色 | 触发条件 |
| --- | --- | --- |
| 正常 | （默认） | 使用量低于压缩阈值的 75% |
| 警告 | 橙色 | 使用量达到或超过压缩阈值的 75% |
| 危险 | 红色 | 使用量达到或超过压缩阈值的 95% |

在压缩运行时，百分比被 **"compacting…"** 指示器替换；token 计数在精简 TUI 状态栏中仍然可见。阈值随 Agent 配置的 `compaction_threshold`（默认 `0.9`）缩放，因此自定义值保持可预测的视觉缓冲区——例如，`compaction_threshold: 0.8` 的会话在 60% 使用量（0.8 的 75%）时变为橙色，而不是 67.5%。

随时打开 `/context` 查看该百分比背后的完整按类别分解。

## 压缩后成本会发生什么

压缩摘要历史记录，但它永远不会重置会话实际花费的成本。会话成本跟踪**跨压缩单调递增**：即使摘要后的对话本身现在更小，运行总计也只会增加。在压缩运行之前或之后，随时检查 `/cost` 以查看当前分解。

## 相关：延迟工具加载

压缩和结果修剪管理已在会话中的上下文。如果大型工具集正在膨胀您的**起始**上下文——许多 MCP 服务器、数百个工具——请查看[延迟工具加载](/ai/docker-agent/configuration/tools/#deferred-tool-loading)，它会延迟注册工具集的工具，而不是在启动时急切加载。
