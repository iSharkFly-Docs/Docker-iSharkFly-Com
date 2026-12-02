---
title: 自定义命令
description: 定义发送提示、打开 URL 或切换代理的斜杠命令，并使用顶级命令组在代理之间重用它们。
---

# 自定义命令

_定义发送提示、打开 URL 或切换代理的斜杠命令。_

## 什么是斜杠命令

斜杠命令是用户在 TUI 中输入的命名快捷方式（`/df`、`/deploy`、`/plan`）或在 CLI 上输入的快捷方式（`docker agent run agent.yaml /df`），而不是输入完整的提示。每个代理可以在 `commands:` 下声明自己的命令，顶级 `commands:` 组让多个代理共享同一组命令而无需复制。

与常规聊天消息（在代理忙碌时排队）不同，斜杠命令（内置和命名的）会立即执行，即使在响应过程中也是如此。

命令有三种形式：

| 形式 | 作用 |
| --- | --- |
| [提示命令](#提示命令) | 向当前代理发送提示 |
| [URL 命令](#url-命令) | 在用户浏览器中打开链接（仅完整 TUI） |
| [代理切换命令](#代理切换命令) | 切换活动代理，可选地带有提示（完整 TUI 和 CLI） |

> [!IMPORTANT]
> **行为因前端而异**
>
> `url` 和 `agent` 仅在**完整 TUI** 中完全支持，它先检查 `url` 再检查 `agent`（URL 命令打开浏览器并停止；代理切换命令在发送任何指令之前切换）。**精简 TUI** 不特别处理这两个字段 — 它只解析命令的展开文本并将其作为聊天消息发送，因此仅 URL 命令会静默发送斜杠后面的任何文本（通常是空的，不打开浏览器），代理切换命令会将其指令发送给*当前*代理而不是目标代理。**CLI**（`docker agent run agent.yaml /command`）像完整 TUI 一样切换代理，但没有浏览器可打开，因此 `url` 在那里无效。**HTTP API**（`POST /api/sessions/:id/agent/:agent`）在服务器端解析代理切换命令：如果消息内容以设置了 `agent` 字段的斜杠命令开头，则在轮次运行之前切换活动代理并重写消息。仅提示和 URL 命令不在服务器端解析，直接传递给模型。

**ACP 前端**支持字面提示和代理切换命令，保留尾随参数和附件。它不执行 URL 打开或动态 JavaScript/bang 工具命令；这些被排除在发现之外，调用时被拒绝。发现永远不会展开指令或启动工具。ACP 命令使用正常的会话轮次准入，而不是完整 TUI 的立即命令行为。有关内置命令和限制，请参阅 [ACP 斜杠命令](/ai/docker-agent/features/acp/#slash-commands)。

## 提示命令

最简单的形式：一个字符串值，成为发送给当前代理的指令。

```yaml
agents:
  root:
    model: anthropic/claude-sonnet-4-5
    description: 系统管理员助手。
    instruction: 你是一名系统管理员。
    commands:
      df: "检查我的磁盘还有多少可用空间"
      logs: "显示最后 50 行系统日志"
      greet: "向 ${env.USER} 问好"
```

如需更多控制，请使用带有 `instruction:` 字段的对象形式，加上可选的 `description:` 显示在补全对话框和帮助文本中：

```yaml
commands:
  deploy:
    description: "将应用程序部署到预发布环境"
    instruction: "将 ${env.PROJECT_NAME || 'app'} 部署到 ${env.ENV || 'staging'}"
```

命令支持 JavaScript 模板字面量语法（`${env.VAR}`）用于环境变量插值，可选 `||` 默认值和三元表达式 — 与代理 `instruction` 和 `description` 相同的语法。未定义的变量展开为空字符串。有关完整信息，请参阅 [配置字段中的变量展开](/ai/docker-agent/configuration/overview/#variable-expansion-in-config-fields)。

提示命令还可以引用斜杠后输入的文本并调用工具，使用与 `${env.VAR}` 相同的 `${...}` 展开引擎：

- `${args[0]}`、`${args[1]}`、… — 单独的位置参数（空格分词；带引号的子字符串保持空格在一起）。
- `${args}` 或 `${args.join(" ")}` — 完整的参数列表。
- `${tool_name({key: value, ...})}` — 调用代理工具并内联其输出。JS 表达式在工具命令之前求值，因此工具输出永远不会再次作为 JS 求值。
- `` !tool_name(key=value) `` — 相同工具调用内联的旧版 bang 语法；仍然与 `${tool_name({...})}` 一起支持。

如果 `instruction` 不使用任何 `${args...}` 占位符，斜杠后输入的任何文本都会自动附加到解析后的指令。

```yaml
commands:
  fix:
    description: "修复文件，可选额外选项"
    instruction: "修复文件 ${args[0]}，选项为 ${args[1]}"
  run:
    description: "使用所有输入的参数运行命令"
    instruction: '使用参数运行命令：${args.join(" ")}'
  lint:
    description: "显示当前 lint 输出"
    instruction: 'Lint：${shell({cmd: "task lint"})}'
```

```bash
# 也可以从 CLI 运行命令
$ docker agent run agent.yaml /df
$ docker agent run agent.yaml /greet
$ docker agent run agent.yaml /fix main.go --verbose
$ PROJECT_NAME=myapp ENV=production docker agent run agent.yaml /deploy
```

## URL 命令

带有 `url` 字段的命令会在用户的默认浏览器中打开该 URL，而不是向代理发送提示。操作系统知道如何分派的任何 URI 方案都可以工作 — 标准 Web URL 和自定义方案如用于深层链接的 `docker-desktop://`。

```yaml
agents:
  root:
    model: anthropic/claude-sonnet-4-5
    description: 带有便捷 URL 快捷方式的代理。
    instruction: 你是一个有帮助的助手。
    commands:
      feedback:
        description: "打开此会话的反馈网站"
        url: https://example.com/feedback?session={{session_id}}
      docs:
        description: "打开文档"
        url: https://docs.docker.com/
      desktop:
        description: "在 Docker Desktop 中打开此会话"
        url: docker-desktop://dashboard/session/{{session_id}}
```

`{{session_id}}` 令牌在调用时被替换为当前会话 ID（URL 查询转义，因此它不会破坏 URL 或注入额外的查询参数），让命令可以深层链接到与对话相关的内容。此令牌故意使用 `{{...}}` 而不是 `${...}` JS 展开语法，因为会话 ID 只在分派时才知道。

URL 在交给操作系统打开器之前会被验证：需要具有非空方案的可解析 URL，以 `-` 开头的类似标志的输入会被拒绝以防止参数注入。

> [!NOTE]
> **仅限完整 TUI**
>
> URL 命令仅在完整 TUI 中打开浏览器。CLI 和精简 TUI 根本不检查 `url` 字段，因此 `docker agent run agent.yaml /docs` 永远不会在那里打开浏览器 — 但命令仍然会被分派：其解析后的文本（对于仅 URL 命令通常是空的）作为提示发送并可以触发模型轮次。

有关完整示例，请参阅 [`examples/url_commands.yaml`](https://github.com/docker/docker-agent/blob/main/examples/url_commands.yaml)。

## 代理切换命令

带有 `agent` 字段的命令会在对话的其余部分切换活动代理。这对于构建工作流快捷方式很有用，其中 `/plan`、`/review`、`/deploy` 各自将用户路由到正确的专家。

```yaml
agents:
  root:
    model: anthropic/claude-sonnet-4-5
    description: 主助手
    instruction: 你是项目协调员。
    sub_agents: [planner, reviewer]
    commands:
      # 使用预填充的提示切换到 planner
      plan:
        agent: planner
        instruction: "为以下内容创建详细计划：${args.join(' ')}"
      # 切换到 reviewer；/review 后的任何文本都会被转发
      review:
        agent: reviewer

  planner:
    model: anthropic/claude-sonnet-4-5
    description: 规划专家
    instruction: 你创建详细的项目计划。

  reviewer:
    model: anthropic/claude-sonnet-4-5
    description: 代码审查专家
    instruction: 你审查代码并提出改进建议。
```

当设置了 `agent` **但没有** `instruction` 时，斜杠命令后输入的任何文本（例如 `/review 修复 auth 错误`）都会作为提示转发给目标代理。当两者都设置时，先切换代理，然后将指令发送给新代理。无论哪种方式，目标可以是**团队中定义的任何代理**，而不仅仅是当前代理自己的 `sub_agents` 之一 — 上面显示 `sub_agents` 是因为 `planner` 和 `reviewer` 恰好也是委托目标，而不是因为 `agent:` 需要它。

代理切换保持在同一个会话中 — 目标代理看到完整的对话历史，用户必须明确切换回去（没有自动返回）。这与代理交接工作的另外两种方式不同：

| | 代理切换命令 | `handoff` 工具 | `transfer_task` |
| --- | --- | --- | --- |
| **触发器** | 用户运行 `/command` | 模型调用 `handoff()` | 模型调用 `transfer_task()` |
| **会话** | 保持在同一会话 | 保持在同一会话 | 启动隔离的子会话 |
| **历史** | 目标代理看到完整对话 | 目标代理看到完整对话 | 子代理在隔离环境中运行；只返回结果 |
| **控制** | 用户必须明确切换回去 | 目标代理可以链接到另一个代理 | 根代理保持控制 |

当您想要带有干净结果的委托时使用 `transfer_task`（通过 `sub_agents`）；当您想在对话的其余部分*成为*不同的代理时使用代理切换命令。

有关完整示例，请参阅 [`examples/agent_switching_commands.yaml`](https://github.com/docker/docker-agent/blob/main/examples/agent_switching_commands.yaml)。

## 可重用命令组

跨代理重复的命令集可以提升到顶级 `commands:` 部分，并通过 `use_commands:` 按名称引入 — 与 MCP 服务器的 `mcps:` 和共享工具集的 `toolsets:` 相同的重用模式。

```yaml
commands:
  ci:
    deploy: "部署应用程序"
    test: "运行测试套件"

agents:
  root:
    model: anthropic/claude-sonnet-4-5
    description: 首席开发人员
    instruction: 你是首席开发人员。协调团队。
    use_commands: [ci]      # 重用 "ci" 命令组
    commands:
      lint: "运行 linter"  # 内联命令，合并进来（冲突时优先）

  docs-writer:
    model: anthropic/claude-sonnet-4-5
    description: 文档编写者
    instruction: 你编写和维护项目文档。
    use_commands: [ci]      # 相同的组，重用而不复制
```

代理自己的内联 `commands:` 条目在名称冲突时优先于合并的 `use_commands:` 条目。有关同时涵盖等效 `skills:` / `use_skills:` 模式的完整示例，请参阅 [`examples/shared-commands-skills.yaml`](https://github.com/docker/docker-agent/blob/main/examples/shared-commands-skills.yaml)。

## 隐藏命令

使用 `--disable-commands` 在 TUI 中隐藏和禁用特定斜杠命令 — 内置的（`/cost`、`/eval`、`/model`、…）或您自己命名的。接受逗号分隔的列表；前导斜杠是可选的，匹配不区分大小写。

```bash
$ docker agent run agent.yaml --disable-commands="/cost,/eval,/model"
```

这对于发布具有较窄命令界面的分布式代理很有用 — 例如，隐藏 `/model` 以便发布的代理始终运行其预期的模型。

## 内置命令

TUI 附带自己的斜杠命令（`/new`、`/compact`、`/sessions`、`/settings`、…）以及代理定义的任何命令。有关完整列表，请参阅 TUI 参考中的 [斜杠命令](/ai/docker-agent/features/tui/#slash-commands)。

## 命令配置参考

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| `description` | string | 显示在补全对话框和帮助文本中。 |
| `instruction` | string | 发送给代理的提示。支持参数展开（`${args[0]}`、`${args.join(" ")}`、…）、工具调用（`${tool_name({...})}`）和旧版 bang 语法 `!tool_name(...)`。 |
| `agent` | string | 调用此命令时要切换到的团队中代理的名称 — 团队 `agents:` 映射中的任何代理，不仅仅是当前代理的 `sub_agents` 之一。当设置但没有 `instruction` 时，斜杠命令后输入的任何文本都会作为提示转发给目标代理。 |
| `url` | string | 调用此命令时在用户默认浏览器中打开的 URL，而不是向代理发送提示（仅完整 TUI — 参见 [URL 命令](#url-命令)）。令牌 `{{session_id}}` 在调用时被替换为当前会话 ID（URL 查询转义）。 |

`instruction` 和 `agent` 可以组合（先切换代理，然后将指令发送给新代理）。在完整 TUI 中，如果设置了 `url`，它优先于 `agent` 和 `instruction` — 命令只打开浏览器；精简 TUI 和 CLI 根本不检查 `url`，因此仅 URL 命令会将其（通常为空的）解析文本作为提示发送。参见上面的 [行为因前端而异](#什么是斜杠命令)。简单的字符串形式是 `{ instruction: "..." }` 的简写。
