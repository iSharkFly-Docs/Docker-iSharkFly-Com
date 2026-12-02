---
title: 编码工具链
description: 将编码任务委托给外部 AI 编码 CLI（Claude Code、Codex、opencode、pi、Command Code）作为子代理。
---

# 编码工具链

_将编码任务委托给外部 AI 编码 CLI（Claude Code、Codex、opencode）作为子代理。_

## 概述

**工具链**代理将其工作委托给外部编码 CLI——`claude`（Claude Code）、`codex`（OpenAI Codex）、`opencode`、`pi` 或 `cmd`（Command Code）——而不是直接调用模型 API。外部 CLI 驱动编码循环，而 Docker Agent 提供编排、钩子、权限和分发。

这种模式为您提供两全其美：

- **外部 CLI 的优势** — 深度 IDE 集成、专业编码工作流、CLI 原生工具访问
- **Docker Agent 的优势** — 多代理协调、基于钩子的审计和策略执行、权限控制、OCI 分发和完整的代理配置架构

> [!NOTE]
> **何时使用工具链**
>
> 当您希望 Claude Code / Codex / opencode 会话作为更大的 Docker Agent 工作流中的子代理时使用工具链——例如，一个规划工作并将编码任务委托给专业工具链代理的编排器。

## 先决条件

外部 CLI 必须在启动 Docker Agent 之前安装并在 `PATH` 上可用：

| 工具链类型       | 所需二进制文件 | 安装                                                                     |
| ---------------- | -------------- | ------------------------------------------------------------------------ |
| `claude-code`    | `claude`       | [docs.anthropic.com/en/docs/claude-code](https://docs.anthropic.com/en/docs/claude-code) |
| `codex`          | `codex`        | [github.com/openai/codex](https://github.com/openai/codex)               |
| `opencode`       | `opencode`     | [opencode.ai](https://opencode.ai)                                       |
| `pi`             | `pi`           | 请参阅 `pi` CLI 文档获取安装说明。                                       |
| `command-code`   | `cmd`          | [commandcode.ai](https://commandcode.ai)                                 |

如果找不到所需的二进制文件，Docker Agent 将在会话启动时报告错误。`claude-code` 工具链还需要 CLI 已登录——请参阅下面的[身份验证](#身份验证claude-订阅无需-api-密钥)。

## 配置

向任何代理定义添加 `harness:` 块以使其成为工具链支持的：

```yaml
agents:
  coder:
    description: A Claude Code harness agent
    harness:
      type: claude-code
```

工具链代理**不**需要 `model:` 字段——外部 CLI 管理其自己的模型选择。

### 字段参考

| 字段       | 适用于                       | 类型    | 描述                                                                                                                              |
| ---------- | ---------------------------- | ------- | --------------------------------------------------------------------------------------------------------------------------------- |
| `type`     | 所有                         | string  | **必需。** `claude-code`、`codex`、`opencode`、`pi`、`command-code` 之一                                                          |
| `model`    | 所有                         | string  | 可选的模型覆盖转发到 CLI。省略时，CLI 使用其自己的默认模型。                                                                      |
| `effort`   | `claude-code`、`command-code` | string  | 推理努力：`low` \| `medium` \| `high` \| `xhigh` \| `max` — 转发为 `--effort`。省略时，CLI 使用其自己的默认值。                   |
| `agent`    | `opencode`                   | string  | opencode 代理配置文件名称                                                                                                         |
| `thinking` | `opencode`                   | boolean | 启用扩展思考 — 转发为 `--thinking`                                                                                                |

### Claude Code

```yaml
agents:
  coder:
    description: Claude Code coding agent
    harness:
      type: claude-code
      model: claude-sonnet-4-5 # 可选：别名（sonnet、opus、haiku）或完整模型 ID
      effort: high # low | medium | high | xhigh | max
```

- `model` 接受 `claude` CLI 为 `--model` 接受的任何内容：像 `sonnet`、`opus` 或 `haiku` 这样的别名，或像 `claude-sonnet-4-5` 这样的完整模型 ID。省略它以使用 Claude Code 自己的默认模型。这**不是** Docker Agent `provider/model` 引用——工具链模型永远不会通过 Docker Agent 的模型提供商或路由。
- `effort` 转发为 `--effort`，必须是 `low`、`medium`、`high`、`xhigh` 或 `max` 之一。省略它以使用 Claude Code 自己的默认值。

#### 身份验证（Claude 订阅，无需 API 密钥）

`claude-code` 工具链使用 CLI 的**自己的登录**运行官方 CLI。Claude（claude.ai）订阅登录是它所需的全部——工具链代理本身不需要 `ANTHROPIC_API_KEY` 和 Docker Agent 模型凭据。登录一次：

```bash
$ claude auth login --claudeai   # 交互式，打开浏览器
$ claude auth status --text      # 验证登录
```

登录由 CLI 按 OS 用户存储（在其自己的配置中，在 macOS 上是钥匙串），并通过 `HOME` 和进程环境找到。**以运行 `docker agent` 的相同 OS 用户和环境**运行登录——在另一个用户、容器或 `sudo` 上下文下进行的登录对工具链不可见。Docker Agent 从不读取、复制或存储 CLI 的令牌；它只启动 `claude`，后者自己进行身份验证。

如果 CLI 在工具链代理运行时未登录，`claude` 子进程在会话启动时失败，代理报告工具链错误——Docker Agent 从不自己打开浏览器或启动登录。诊断和修复：

```bash
$ docker agent doctor ./agent.yaml   # 检查 claude-code 工具链文件的安装 + 登录
$ docker agent setup                 # 选择"Claude Code harness"以完成向导
```

`docker agent doctor <file>` 仅当文件声明 `claude-code` 工具链时才探测 CLI，并报告安装、版本和安全登录元数据（身份验证方法、API 提供商、订阅类型——永远不是您的电子邮件、组织或令牌）。`docker agent setup` 提议为您运行官方的 `claude auth login --claudeai`（仅在您确认后），并编写一个即用的 `claude-code-agent.yaml`。

> [!WARNING]
> **工具链绕过 Claude Code 的权限提示**
>
> Docker Agent 使用其自己的工具非交互式运行 CLI，并传递 `--dangerously-skip-permissions`：Claude Code 编辑文件和运行命令而不询问。只将工具链代理指向您信任的仓库，并优先隔离——`docker agent run --worktree` 在隔离的 git 工作树上运行它，使其更改远离您的检出（有工作的工作树，或来自非交互式运行，根据正常清理规则保留以供检查）。`docker agent run --sandbox` 不会自动将 `claude` CLI 或其登录带入沙箱，因此除非沙箱镜像单独配置和认证，否则它无法隔离工具链。

### Codex

```yaml
agents:
  coder:
    description: Codex coding agent
    harness:
      type: codex
      model: o4-mini     # 可选的模型覆盖
```

Codex 通过其文档记录的 `codex exec --json` 接口运行。成功的回合必须发出 `turn.completed`；`turn.failed`、格式错误的 JSON 和不完整的流被报告为错误。重新连接警告本身不会使回合失败。每个 JSON 事件最多可包含 16 MiB；更大的事件被拒绝而不等待 CLI 完成写入。CLI 直接启动，不通过 shell。错误消息省略 stderr 和原始流内容以避免暴露凭据或工具输出。

在失败或取消的第一回合期间报告的线程 ID 被保留用于后续回合。Docker Agent 不会自动重试失败的回合：CLI 可能已经更改了文件或运行了命令。

### opencode

```yaml
agents:
  coder:
    description: opencode coding agent
    harness:
      type: opencode
      agent: my-profile  # 可选的代理配置文件
      thinking: true     # 启用扩展思考
```

### Command Code

```yaml
agents:
  coder:
    description: Command Code coding agent
    harness:
      type: command-code
      model: my-model # 可选的模型覆盖，转发为 --model
      effort: high    # low | medium | high | xhigh | max
```

`command-code` 工具链非交互式运行 `cmd` 二进制文件。`model` 和 `effort` 是可选的；省略时，CLI 使用其自己的默认值。

## 什么不工作

工具链代理完全绕过 Docker Agent 模型管道。因此：

- **Docker Agent 工具集不活动。** 外部 CLI 提供其自己的工具——文件系统、shell 等。工具链代理上定义的任何 `toolsets:` 都被静默忽略。
- **`model:` 路由不可用。** 工具链 CLI 管理模型选择；Docker Agent 的 `models:` 配置和路由规则不适用于工具链代理。
- **令牌使用跟踪取决于外部 CLI。** 当 CLI 报告使用数据时，Docker Agent 记录使用情况（Claude Code 和 Codex 都报告使用数据）。如果 CLI 不发出使用数据，会话将显示零令牌使用。

> [!WARNING]
> **工具链内部没有 Docker Agent 工具集**
>
> 不要在工具链代理上配置 `toolsets:`——它们被静默忽略。如果您需要 Docker Agent 工具集与外部编码功能一起使用，请使用带有 `transfer_task` 的标准子代理而不是工具链。

## 执行能力

Agent Inspector 和运行时 `team_info` 名册区分原生执行和工具链执行。工具链配置文件将工具报告为 `harness-reported`，将批准所有权报告为 `external`：工具事件描述 CLI 执行的操作，而不是 Docker Agent 工具调度器批准的调用。这并不意味着外部 CLI 自己的批准提示已启用。

工具链执行不支持 Docker Agent 的原生预算执行、外部 CLI 对话的压缩或回合中间引导。手动压缩钩子可以总结 Docker Agent 存储的记录，但不能压缩工具链保留的对话。使用报告仍然可用，但它们不是原生预算计数器。配置文件描述每个代理自己的执行；原生编排不将这些控制扩展到委托的工具链。缺少能力配置文件（例如来自旧的远程服务器）意味着未知——不是原生或不支持。有关传输字段，请参阅[执行能力](/ai/docker-agent/features/api-server/#execution-capabilities)。

## 钩子行为

生命周期钩子和 `before_llm_call` / `after_llm_call` 仍然在工具链代理上运行。`before_llm_call` 在提示转发到外部 CLI 之前运行，可以阻止或重写运行；`after_llm_call` 在 CLI 返回其最终响应后触发。来自原生会话、提示和回合开始钩子的瞬态额外上下文不会转发到工具链对话中。报告的工具链工具事件不通过原生的前/后工具批准钩子。

钩子有效负载中的 `model_id` 字段设置为工具链标签（例如 `claude-code`）而不是规范的 `provider/model` 字符串。这适用于 `before_llm_call`、`after_llm_call` 和任何其他携带 `model_id` 的事件。

有关完整的钩子参考，请参阅[钩子](/ai/docker-agent/configuration/hooks/)。

## 配方：根工具链代理

最简单的设置：一个将所有内容交给 Claude Code 的单一根代理。没有 `models:` 部分，没有 API 密钥——CLI 的订阅登录完成工作。这正是 `docker agent setup` 为 Claude Code 工具链路径生成的文件（作为 `claude-code-agent.yaml`）。

```yaml
# claude-code-agent.yaml
agents:
  root:
    description: Claude Code running on your Claude subscription
    harness:
      type: claude-code
      effort: medium # low | medium | high | xhigh | max；省略以使用 Claude Code 默认值
      # model: claude-sonnet-4-5   # 可选；省略以使用 Claude Code 默认值
```

```bash
$ docker agent run claude-code-agent.yaml
$ docker agent doctor claude-code-agent.yaml   # 验证 CLI 已安装并已登录
```

## 配方：编排器 + 工具链子代理（顺序）

编排器规划工作并一次将其委托给专业的工具链代理。每个编码代理在其自己的子会话中运行并将结果报告回来。

```yaml
# examples/coding_harnesses.yaml

models:
  claude:
    provider: anthropic
    model: claude-sonnet-4-5

agents:
  root:
    model: claude
    description: Orchestrator that plans and delegates coding tasks
    instruction: |
      You are a project orchestrator. Break down coding requests into
      focused tasks and delegate each task to the most appropriate
      coding agent. Collect results and synthesize a final summary.
    sub_agents:
      - claude-coder
      - codex-coder

  claude-coder:
    description: Claude Code specialist for complex refactors
    harness:
      type: claude-code
      model: claude-sonnet-4-5
      effort: xhigh

  codex-coder:
    description: Codex specialist for code generation
    harness:
      type: codex
```

只有编排器的 `model: claude` 需要 Anthropic API 密钥——`claude-coder` 工具链代理通过 CLI 自己的订阅登录进行身份验证。

根代理调用 `transfer_task` 将工作发送到工具链子代理，等待结果，然后继续。请参阅 [GitHub 上的完整示例](https://github.com/docker/docker-agent/blob/main/examples/coding_harnesses.yaml)。

## 配方：并行工具链分派

将 `background_agents` 工具集与工具链子代理结合使用，以同时分派多个编码任务：

```yaml
# examples/coding_harness_background_agents.yaml

models:
  claude:
    provider: anthropic
    model: claude-sonnet-4-5

agents:
  root:
    model: claude
    description: Orchestrator that fans out coding tasks in parallel
    instruction: |
      Use background agents to run multiple coding tasks at once.
      Dispatch all tasks, then collect results when each finishes.
    sub_agents:
      - claude-coder
      - codex-coder
    toolsets:
      - type: background_agents

  claude-coder:
    description: Frontend specialist (Claude Code)
    harness:
      type: claude-code
      effort: medium

  codex-coder:
    description: Backend specialist (Codex)
    harness:
      type: codex
```

编排器为每个任务调用 `run_background_agent`，使用 `list_background_agents` 监控进度，并使用 `view_background_agent` 收集结果。请参阅 [GitHub 上的完整示例](https://github.com/docker/docker-agent/blob/main/examples/coding_harness_background_agents.yaml)。

有关通用后台代理参考，请参阅[后台代理](/ai/docker-agent/tools/background-agents/)。

## 另请参阅

- [多代理系统](/ai/docker-agent/concepts/multi-agent/) — 编排模式
- [后台代理](/ai/docker-agent/tools/background-agents/) — 并行任务分派
- [钩子](/ai/docker-agent/configuration/hooks/) — 审计和策略执行
- [代理配置](/ai/docker-agent/configuration/agents/) — 完整的代理架构参考
