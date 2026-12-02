---
title: 代理配置
description: 在 YAML 配置中定义代理的完整参考。
---

# 代理配置

_在 YAML 配置中定义代理的完整参考。_

配置必须在 `agents` 下定义至少一个代理。

## 完整架构

<!-- yaml-lint:skip -->
```yaml
agents:
  agent_name:
    model: string # 除非设置了 harness，否则必需：模型引用
    description: string # 可选：此代理的作用
    instruction: string | [list] # 可选：系统提示，与 instruction_file 互斥；列表通过空行连接
    instruction_file: string | [list] # 可选：从相对于此配置的一个或多个文件加载系统提示（与 instruction 互斥）
    sub_agents: [list] # 可选：本地或外部子代理引用
    toolsets: [list] # 可选：工具配置（使用 `type: rag` 表示 RAG 源）
    fallback: # 可选：后备配置
      models: [list]
      retries: 2
      cooldown: 1m
    add_date: boolean # 可选：将日期添加到上下文
    add_environment_info: boolean # 可选：将环境信息添加到上下文
    add_prompt_files: [list] # 可选：包含额外的提示文件
    add_prompt_files_depth: int # 可选：同时列出（不加载）在工作目录下 N 级找到的相同文件
    add_description_parameter: bool # 可选：将描述添加到工具架构
    redact_secrets: boolean # 可选：默认启用；设置为 false 以禁用机密清理
    code_mode_tools: boolean # 可选：让代理编写 JavaScript 来编排工具调用（参见代码模式）
    max_iterations: int # 可选：最大工具调用循环数
    max_consecutive_tool_calls: int # 可选：最大相同连续工具调用数
    max_old_tool_call_tokens: int # 可选：旧工具调用内容的令牌预算（除非为正，否则禁用）
    max_tool_result_tokens: int # 可选：每个工具结果的令牌上限，使用中间截断（除非为正，否则禁用）
    num_history_items: int # 可选：限制对话历史记录
    session_compaction: boolean # 可选：禁用自动会话压缩（默认：true）
    compaction_threshold: float # 可选：触发自动压缩的上下文窗口比例（0–1，默认：0.9）
    compaction_model: string # 可选：用于会话压缩的模型（摘要生成）
    use_toolsets: [list] # 可选：要合并到此代理的顶级工具集名称
    readonly: boolean # 可选：将所有工具集限制为仅只读工具
    skills: boolean | [list] # 可选：启用技能发现（true/false 或名称和/或来源列表）
    use_commands: [list] # 可选：要合并到此代理的顶级命令组名称
    use_skills: [list] # 可选：要合并到此代理的顶级技能组名称
    commands: # 可选：命名提示
      name: "prompt text" # 或 {instruction: "prompt", agent: "sub_agent_name"} 或 {url: "https://..."}（仅限 TUI）
    welcome_message: string # 可选：会话开始时显示的消息
    handoffs: [list] # 可选：此代理可以交接给的代理名称
    force_handoff: string # 可选：当此代理停止时总是接收对话的代理
    routing: # 可选：此代理的 before_agent_run/after_agent_complete 钩子可以路由到的代理
      allowed_agents: [list]
      default_agent: string
    hooks: # 可选：生命周期钩子
      tool_input_transform: [list]
      tool_guard: [list]
      permission_request: [list]
      pre_tool_use: [list]
      tool_response_transform: [list]
      post_tool_use: [list]
      session_start: [list]
      session_end: [list]
      on_user_input: [list]
      stop: [list]
      notification: [list]
    structured_output: # 可选：约束输出格式
      name: string
      schema: object
    cache: # 可选：响应缓存（在重复问题时跳过模型）
      enabled: boolean
      case_sensitive: boolean
      trim_spaces: boolean
      path: string
    harness: # 可选：委托给外部编码 CLI（Claude Code、Codex、opencode、pi、Command Code）
      type: string # 必需：claude-code | codex | opencode | pi | command-code
      model: string # 可选：转发给 CLI 的模型覆盖（省略以使用 CLI 自己的默认值）
      effort: string # 仅限 claude-code 和 command-code：low | medium | high | xhigh | max（省略以使用 CLI 默认值）
      agent: string # 仅限 opencode：代理配置文件名称
      thinking: boolean # 仅限 opencode：启用扩展思考
```

> [!TIP]
> **另请参见**
>
> 有关模型参数，请参见[模型配置](/ai/docker-agent/configuration/models/)。有关工具详细信息，请参见[工具配置](/ai/docker-agent/configuration/tools/)。有关多代理模式，请参见[多代理](/ai/docker-agent/concepts/multi-agent/)。

## 属性参考

| 属性                    | 类型    | 必需 | 描述                                                                                                                                                                   |
| --------------------------- | ------- | -------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `model`                     | string  | 除非设置了 `harness`        | 模型引用。内联（`openai/gpt-5`）或 `models` 部分的命名模型。                                                                              |
| `description`               | string  | ✗        | 代理目的的简短描述。由协调器用于决定委托。                                                                                          |
| `instruction`               | string \| array  | ✗        | 定义代理行为、个性和约束的系统提示。接受单个字符串或字符串列表；列表项按顺序连接，用空行分隔（便于共享前言，或让变体使用 `instruction+` 追加）。                                                      |
| `instruction_file`          | string \| array  | ✗        | 一个或多个文件的路径（相对于配置文件目录），其内容成为代理的指令，在启动时加载。接受单个路径或列表；多个文件按顺序连接，用空行分隔。与 `instruction` 互斥。每个路径必须是配置目录内的本地相对路径（拒绝绝对路径和 `..` 遍历）。仅支持本地基于文件的配置，不支持 OCI/URL 源。请参见下面的[外部指令文件](#external-instruction-files)。 |
| `sub_agents`                | array   | ✗        | 此代理可以委托给的代理名称或外部 OCI 引用列表。支持本地代理、注册表引用（例如 `myorg/agent:tag`）和命名引用（`name:reference`）。自动启用 `transfer_task` 工具。将外部 OCI 引用固定到摘要（`name@sha256:…`）以跳过标签引用产生的每次运行的注册表查找。请参见[来自注册表的外部子代理](/ai/docker-agent/concepts/multi-agent/#external-sub-agents-from-registries)。 |
| `toolsets`                  | array   | ✗        | 工具配置列表。请参见[工具配置](/ai/docker-agent/configuration/tools/)。                                                                                                        |
| `fallback`                  | object  | ✗        | 自动模型故障转移配置。                                                                                                                                       |
| `add_date`                  | boolean | ✗        | 当为 `true` 时，将当前日期注入代理的上下文。                                                                                                               |
| `add_environment_info`      | boolean | ✗        | 当为 `true` 时，将工作目录、操作系统、CPU 架构、git 信息和已解析的 shell 注入上下文。                                                                  |
| `add_prompt_files`          | array   | ✗        | 其内容附加到系统提示的文件路径列表。用于包含编码标准、指南或其他上下文。                                |
| `add_prompt_files_depth`    | int     | ✗        | 同时列出（仅路径）在工作目录下最多这么多目录级别中找到的 `add_prompt_files` 名称（`1` = 直接子目录）。内容不加载 — 代理读取它需要的内容。在 monorepo 中很有用。默认：`0`（不扫描）。请参见下面的[提示文件](#prompt-files)。 |
| `add_description_parameter` | boolean | ✗        | 当为 `true` 时，将代理描述作为参数添加到工具架构中。在多代理场景中有助于工具选择。                                                      |
| `redact_secrets`            | boolean | ✗        | 默认启用；设置为 `false` 以选择退出。在工具调用参数、传出聊天消息和工具输出到达工具、模型或下游消费者之前，从中清理检测到的机密（API 密钥、令牌、私钥等）。请参见下面的[清理机密](#redacting-secrets)。   |
| `code_mode_tools`           | boolean | ✗        | 当为 `true` 时，用运行 JavaScript 脚本的单个工具替换代理的各个工具，该脚本在一轮中调用所需数量的工具。请参见[代码模式](/ai/docker-agent/features/code-mode/)。 |
| `max_iterations`            | int     | ✗        | 最大工具调用循环数。默认：无限制（0）。设置此项以防止无限循环。                                                                             |
| `max_consecutive_tool_calls` | int     | ✗        | 在代理终止之前最大连续相同工具调用数，防止退化循环。默认：`5`。                                                          |
| `max_old_tool_call_tokens`  | int     | ✗        | 要保留的旧工具调用参数和结果的最大令牌数。超出此预算的较旧工具调用的内容被替换为占位符，节省上下文空间。令牌近似为 `len/4`。默认情况下禁用截断；设置正值以启用它。设置为 `-1` 以禁用截断（无限制）。 |
| `max_tool_result_tokens`    | int     | ✗        | 将工具结果添加到会话时要保留的每个工具结果的最大令牌数。超大结果被从中间截断：保留头部和尾部，删除的中间部分被替换为截断标记。附加到结果的文本文档共享相同的预算。令牌近似为 `len/4`。默认情况下禁用上限；设置正值以启用它。`0` 和 `-1` 都使工具结果无界。 |
| `num_history_items`         | int     | ✗        | 限制发送到模型的对话历史消息数。对于管理长对话的上下文窗口大小很有用。默认：无限制（发送所有消息）。 |
| `session_compaction`        | boolean | ✗        | 当为 `false` 时，禁用此代理的自动会话压缩：既不运行主动阈值触发器，也不运行溢出后自动恢复。手动 `/compact` 命令仍然可用。默认：`true`。请参见[上下文和压缩指南](/ai/docker-agent/guides/compaction/)。 |
| `compaction_threshold`      | float   | ✗        | 触发主动自动压缩的模型上下文窗口比例。必须大于 `0` 且最多为 `1`。在代理模型上设置的 `compaction_threshold` 优先。默认：`0.9`。请参见[上下文和压缩指南](/ai/docker-agent/guides/compaction/)。 |
| `compaction_model`          | string  | ✗        | 用于会话压缩（摘要生成）的模型。可以是命名模型或内联 `provider/model` 字符串。此代理级值优先于在代理模型或提供商上设置的 `compaction_model`；如果未设置，代理自己的模型会压缩。请参见[上下文和压缩指南](/ai/docker-agent/guides/compaction/)。 |
| `skills`                    | bool/array | ✗     | 启用自动技能发现。`true` 加载所有已发现的本地技能，`false` 禁用它们。列表可以混合技能来源（`local` 或 `https://…` URL）和要包含的技能名称 — 请参见[技能](/ai/docker-agent/features/skills/)。                                                     |
| `commands`                  | object  | ✗        | 可以使用 `docker agent run config.yaml /command_name` 运行的命名提示。可以是简单字符串或具有 `instruction` 和/或 `agent` 字段的对象，用于代理切换，或具有 `url` 字段的对象，用于在浏览器中打开链接（仅限 TUI）。请参见下面的[命名命令](#named-commands)。 |
| `use_commands`              | list of string | ✗   | 要合并到此代理的顶级 `commands` 组名称。内联 `commands` 条目在名称冲突时优先。默认：`[]`。 |
| `use_skills`                | list of string | ✗   | 要合并到此代理的顶级 `skills` 组名称。内联技能按名称与合并的条目去重。默认：`[]`。 |
| `use_toolsets`              | list of string | ✗   | 要合并到此代理的顶级 `toolsets` 组名称。请参见[可重用工具集](/ai/docker-agent/configuration/overview/#reusable-toolsets-toolsets)。默认：`[]`。 |
| `readonly`                  | boolean | ✗   | 当为 `true` 时，此代理上的每个工具集都被过滤为仅公开只读工具（用只读提示注释的工具）。可变工具在加载时被删除，即使模型尝试也无法调用。请参见下面的[只读代理](#read-only-agents)。 |
| `welcome_message`           | string  | ✗        | 会话开始时向用户显示的消息。在 TUI 中呈现为 Markdown。**不发送给模型** — 它纯粹是为了用户的利益。用于告诉用户代理可以做什么以及哪些命令可用。 |
| `handoffs`                  | array   | ✗        | 此代理可以将对话交接给的代理名称列表。启用 `handoff` 工具。请参见[交接路由](/ai/docker-agent/concepts/multi-agent/#handoffs-routing)。                  |
| `force_handoff`             | string  | ✗        | 每当此代理产生最终响应时无条件接收对话的代理名称。运行时本身执行切换，绕过 LLM 的工具调用，保证确定性管道。不得引用代理本身，链不得形成循环。请参见[强制交接](/ai/docker-agent/concepts/multi-agent/#forced-handoffs)。 |
| `routing`                   | object  | ✗        | 此代理的 `before_agent_run` 和 `after_agent_complete` 钩子可以选择的本地代理：`allowed_agents`（必需的代理名称列表）和 `default_agent`（不确定或失败的评估器评估的后备）。至少需要这些钩子之一；代理不能路由到自身或线束代理。请参见[代理路由钩子](/ai/docker-agent/configuration/hooks/#agent-routing-hooks)。 |
| `hooks`                     | object  | ✗        | 在各个点运行命令的生命周期钩子。请参见[钩子](/ai/docker-agent/configuration/hooks/)。                                                                                   |
| `structured_output`         | object  | ✗        | 约束代理输出以匹配 JSON 架构。请参见[结构化输出](/ai/docker-agent/configuration/structured-output/)。                                                                    |
| `cache`                     | object  | ✗        | 响应缓存。当再次询问相同的用户问题时，逐字重放先前的答案，不调用模型。请参见下面的[响应缓存](#response-cache)。                  |
| `harness`                   | object  | ✗        | 通过外部编码 CLI 而不是模型运行此代理。**注意：** 当设置了 `harness:` 时，在同一代理上定义的任何 `toolsets:` 都会被静默忽略 — 外部 CLI 带来自己的工具。请参见[编码线束](/ai/docker-agent/features/harnesses/)。 |

> [!WARNING]
> **max_iterations**
>
> 默认值为 `0`（无限制）。始终为具有强大工具（如 `shell`）的代理设置 `max_iterations` 以防止无限循环。对于开发代理，20–50 的值是典型的。

> [!TIP]
> **管理长会话**
>
> `max_old_tool_call_tokens`、`max_tool_result_tokens`、`num_history_items`、`session_compaction` 和 `compaction_threshold` 都有助于将长时间运行的会话保持在模型的上下文窗口内。请参见[上下文和压缩指南](/ai/docker-agent/guides/compaction/)以了解如何组合它们。

## 外部指令文件

长系统提示可以保存在它们自己的文件中，而不是内联在 YAML 中，使用 `instruction_file`。这将基础设施配置（模型、提供商、工具）与行为内容（提示）分开，这使版本控制差异集中，减少共享配置上的合并冲突，并允许在不冒 YAML 语法错误风险的情况下编辑指令内容。

```yaml
agents:
  coordinator:
    model: openai/gpt-5-mini
    description: 在专家代理之间路由工作
    instruction_file: instructions/coordinator.md
    sub_agents:
      - writer
  writer:
    model: openai/gpt-5-mini
    description: 起草和编辑书面内容
    instruction_file: instructions/writer.md
```

路径相对于配置文件的目录解析，文件的内容在加载配置时作为代理的指令加载。注意：

- 与 `instruction` **互斥**。同时设置两者是错误的。
- 每个路径必须是**配置目录内的本地相对路径**。拒绝绝对路径和 `..` 遍历。
- 也接受文件**列表**；它们的内容按顺序连接，用空行分隔。这使共享前言可以在代理之间重用，而每个代理附加自己的具体内容：

  ```yaml
  agents:
    writer:
      model: openai/gpt-5-mini
      description: 起草和编辑书面内容
      instruction_file:
        - instructions/shared-preamble.md
        - instructions/writer.md
  ```

- 仅支持**本地基于文件的配置**，不支持从 OCI 注册表或 URL 加载的代理。当使用 `docker agent share push` 推送代理时，文件内容会内联到推送的工件中，因此发布的代理保持自包含。

可运行的示例位于 [`examples/instruction_file.yaml`](https://github.com/docker/docker-agent/blob/main/examples/instruction_file.yaml)。

## 提示文件

`add_prompt_files` 在每轮开始时将一个或多个文件的内容注入代理的上下文 — 便于将存储库范围的约定（如 `AGENTS.md` 或 `CLAUDE.md`）保持可用，而无需将其粘贴到 `instruction` 中：

```yaml
agents:
  root:
    model: anthropic/claude-sonnet-4-5
    description: 一个有用的编码助手
    instruction: 你是一位专家软件开发人员。
    add_prompt_files:
      - AGENTS.md
```

对于每个名称，代理通过从当前工作目录向上遍历来加载找到的最接近匹配，加上（如果它是不同的文件）直接在用户主目录下该名称的副本 — 因此个人 `~/AGENTS.md` 可以覆盖在存储库本地的副本之上。缺少的文件被跳过而不是出错。因为解析和读取发生在每一轮上，对文件的编辑会在不重新启动代理的情况下被拾取。

### 嵌套提示文件（Monorepo）

上面的查找只向*上*遍历，因此在 monorepo 中，正在处理的子项目的 `AGENTS.md` 是不可见的 — 加载所有这些文件都会浪费。`add_prompt_files_depth` 改为向*下*扫描并注入它找到的内容的列表，仅路径：

```yaml
agents:
  root:
    model: anthropic/claude-sonnet-4-5
    description: 一个用于 monorepo 的编码助手
    instruction: 你是一位专家软件开发人员。
    add_prompt_files:
      - AGENTS.md
    add_prompt_files_depth: 2
```

然后代理会看到，与完全加载的根 `AGENTS.md` 一起：

```text
在 /repo 的子目录中找到的提示文件。它们的内容未加载：

- services/api/AGENTS.md
- services/web/AGENTS.md

读取涵盖您即将处理的文件的内容。对于在其自己目录下的任何内容，嵌套文件的指令优先于上面加载的指令。
```

因此，每轮*上下文*成本与子项目的数量成正比，而不是与它们的指令大小成正比，代理仅在开始在该目录中工作时才提取嵌套文件的全文。*扫描*成本与访问的目录条目数成正比，这就是为什么深度是选择加入的，遍历是有界的（见下文）。

- 深度计算工作目录下的目录级别：`1` 列出 `<child>/AGENTS.md`，`2` 也列出 `<child>/<grandchild>/AGENTS.md`。
- 隐藏目录和，当工作目录是 git 工作树根目录时，git 忽略的路径被跳过 — `node_modules/**/AGENTS.md` 不会显示。
- 指向工作目录外的符号链接永远不会被列出，因此签出的树不能让代理读取 `~/.ssh/id_rsa` 作为指令。
- 列表上限为 100 个条目，遍历上限为 20,000 个目录条目；截断的列表会这样说。
- 完全加载的文件永远不会被列出两次。
- 扫描在每轮开始时运行，因此会反映会话中期添加或删除的文件。在非常大的树上保持深度较小。

可运行的示例位于 [`examples/monorepo_prompt_files.yaml`](https://github.com/docker/docker-agent/blob/main/examples/monorepo_prompt_files.yaml)。

使用 `--prompt-file` 为单次运行添加文件，而无需编辑配置。它与代理上已设置的任何 `add_prompt_files` 合并，删除重复项：

```bash
$ docker agent run agent.yaml --prompt-file CONTRIBUTING.md
```

已解析的提示文件在 `/context` 对话框中显示为它们自己的条目 — 请参见终端 UI 指南中的[文件附件](/ai/docker-agent/features/tui/#file-attachments)。

有关提示文件与 `@`/`/attach` 附件、`rag` 工具集以及通过 API/聊天服务器发送内容的比较，请参见[选择大输入策略](/ai/docker-agent/guides/headless/#choosing-a-large-input-strategy)。

## 响应缓存

响应缓存在再次询问相同的用户问题时短路模型。第一次询问问题时，代理正常调用模型并存储助手的回复。后续相同的问题完全跳过模型并逐字重放存储的回复。

```yaml
agents:
  root:
    model: openai/gpt-5
    description: 缓存的助手
    instruction: 你是一个有用的助手。
    cache:
      enabled: true          # 必需以打开缓存
      case_sensitive: false  # 默认：false（"Hello" == "hello"）
      trim_spaces: true      # 默认：false（"  hello  " == "hello"）
      path: ./cache.json     # 可选：持久化到磁盘；省略以使用内存
```

| 属性         | 类型    | 默认 | 描述                                                                                                                                                                                                                       |
| ---------------- | ------- | ------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `enabled`        | boolean | `false` | 主开关。当为 `false`（或省略 `cache` 部分时），不执行缓存。                                                                                                                                                     |
| `case_sensitive` | boolean | `false` | 当为 `true` 时，问题必须完全匹配（包括大小写）才能命中缓存。                                                                                                                                                       |
| `trim_spaces`    | boolean | `false` | 当为 `true` 时，在比较之前从问题中删除前导和尾随空格。                                                                                                                                  |
| `path`           | string  | _空_ | 当设置时，缓存条目被持久化到给定路径的 JSON 文件，并在启动时重新加载，因此缓存在重启后仍然存在。相对路径针对代理配置目录解析。当为空时，缓存仅存在于内存中。 |

**工作原理**

- 缓存键是会话中最新的用户消息，根据 `case_sensitive` 和 `trim_spaces` 规范化。
- 命中时，缓存的回复作为助手消息添加到会话，停止钩子正常触发 — 代理的其余部分（工具、子代理、模型）被绕过。
- 未命中时，代理正常运行；运行第一次停止产生的最终助手消息然后存储在问题的键下。
- 仅缓存对原始用户问题的响应；同一 `RunStream` 内的后续轮次不会被缓存。

**基于文件的存储**

当设置 `path` 时，每个 `Store` 都会重写整个缓存文件。写入是**原子的**：新内容被写入兄弟临时文件，`fsync`'d，并重命名到目标之上，因此并发读取器（或在写入中途崩溃的进程）将始终看到先前的内容或完整的新内容 — 永远不会看到部分写入的文件。在重命名后也 `fsync` 父目录，因此重命名本身是持久的。

**跨进程共享**

多个进程可以安全地共享相同的 `path:` 缓存文件。每个 `Store` 都在兄弟 `<path>.lock` 文件上采用独占咨询锁（Unix 上的 POSIX `flock(2)`，Windows 上的 `LockFileEx`），在锁下重新加载当前磁盘状态，合并新条目，并原子地写回。同时存储*不同*键的两个进程都会看到它们的写入在磁盘上保留；锁窗口很短（一次读取 + 一次 fsync 写入）。

`Lookup` 监视文件的修改时间，并在文件自上次加载以来推进时重新加载内存映射，因此来自兄弟进程的写入在不重新启动的情况下变得可见。`<path>.lock` 哨兵文件在第一次写入时创建，永远不会被删除：删除它会让两个进程锁定不同的 inode 并失去互斥。

## 清理机密

默认启用机密清理。`redact_secrets` 字段控制从代理的 I/O 中清理检测到的凭据、令牌和私钥；设置为 `false` 以选择退出。它连接了三个互补的防御：

1. 一个 `tool_input_transform` 内置钩子，在工具看到**每个工具调用的参数**之前从中清理检测到的机密。
2. 一个 `before_llm_call` 内置钩子，在**传出聊天消息**到达模型提供商之前从中清理相同的模式 — 消息内容、多部分文本内容、先前的推理内容以及对话中仍然存在的任何工具调用的 JSON 编码参数。
3. 一个 `tool_response_transform` 内置钩子，在源头清理**工具输出**，因此机密永远不会到达事件消费者、持久化的会话文件、`post_tool_use` 钩子输入或下一次 LLM 调用。

```yaml
agents:
  root:
    model: openai/gpt-5
    description: 在机密泄漏之前清理机密的有用助手
    instruction: |
      你是一个有用的助手。如果用户不小心粘贴了令牌，
      请尽力完成工作，而不回显机密。
    redact_secrets: true
    toolsets:
      - type: shell
```

检测使用 [portcullis](https://github.com/docker/portcullis) 规则集，它识别常见的机密模式，包括：

- GitHub 个人访问令牌（`ghp_*`、`gho_*`、`ghu_*`、`ghs_*`、`ghr_*`，细粒度 `github_pat_*`）
- AWS 访问密钥（`AKIA*`、`ASIA*`，…）和秘密访问密钥
- GitLab PAT（`glpat-*`），Hugging Face 令牌（`hf_*`）
- Stripe（`sk_live_*`、`pk_test_*`，…），Slack（`xoxb-*`，…），Shopify、Twilio、Discord、Atlassian、Mailchimp、SendGrid 等等
- JWT、GCP 服务帐户 JSON、Heroku 密钥、Docker Hub PAT（`dckr_pat_*`）
- PEM 编码的私钥（`-----BEGIN … PRIVATE KEY-----` 块）

每个检测到的跨度都被替换为字面字符串 `[REDACTED]`；周围的文本被保留，因此清理的参数仍然看起来像合法的标志（例如 `--token=[REDACTED]`）。清理是幂等的 — 应用两次会产生相同的结果。

> [!NOTE]
> **假阳性与假阴性**
>
> 假阳性极其罕见：每个规则都将正则表达式与区分性关键字配对，因此纯英语永远不会触发检测。**假阴性是可能的** — 只有规则集识别的模式被清理，因此这是一个纵深防御功能，而不是首先将机密排除在对话之外的替代品。将它与适当的[机密管理器](/ai/docker-agent/guides/secrets/)配对，以获取代理实际需要的凭据。

> [!NOTE]
> **等效钩子条目**
>
> 默认的清理行为（或显式 `redact_secrets: true`）自动注册该功能的所有三条腿作为钩子条目。它们在 `tool_input_transform`、`before_llm_call` 和 `tool_response_transform` 上分别共享_相同_的内置名称（`type: builtin`，`command: redact_secrets`）— 实现在钩子事件上分派。在手动连接钩子之前设置 `redact_secrets: false` 以避免同时注册默认钩子。您可以手动拼写它们以将一条腿限定为工具子集（将 `matcher:` 设置为正则表达式），以特定顺序将它们与其他重写器堆叠，或仅启用一条或两条腿。有关完整的手动连接，请参见 [`examples/redact_secrets_hooks.yaml`](https://github.com/docker/docker-agent/blob/main/examples/redact_secrets_hooks.yaml)，有关内置的事件覆盖，请参见[钩子参考](/ai/docker-agent/configuration/hooks/#available-built-ins)。

## 欢迎消息

在用户开始会话时显示消息：

```yaml
agents:
  assistant:
    model: openai/gpt-5
    description: 开发助手
    instruction: 你是一个有用的编码助手。
    welcome_message: |
      👋 欢迎！我是您的开发助手。

      我可以帮助您：
      - 编写和审查代码
      - 运行测试和调试
      - 解释概念

      您想处理什么？
```

## 延迟工具加载

工具集支持 `defer` 以按需加载工具并加快代理启动。有关详细信息，请参见[延迟工具加载](/ai/docker-agent/configuration/tools/#deferred-tool-loading)。

```yaml
agents:
  root:
    model: anthropic/claude-sonnet-4-5
    description: 多用途助手
    instruction: 您可以访问许多工具。
    toolsets:
      - type: mcp
        ref: docker:github-official
        defer: true
      - type: filesystem
```

## 后备配置

在主模型失败时自动切换到备份模型：

| 属性   | 类型   | 默认 | 描述                                                |
| ---------- | ------ | ------- | ---------------------------------------------------------- |
| `models`   | array  | `[]`    | 按顺序尝试的后备模型                            |
| `retries`  | int    | `2`     | 每个模型对 5xx 错误的重试次数。`-1` 以禁用。         |
| `cooldown` | string | `1m`    | 速率限制（429）后坚持使用后备的时间 |

**错误处理：**

- **可重试**（使用退避的相同模型）：HTTP 5xx、408、网络超时
- **不可重试**（跳过到下一个模型）：HTTP 429、4xx 客户端错误

```yaml
agents:
  root:
    model: anthropic/claude-sonnet-4-5
    fallback:
      models:
        - openai/gpt-5
        - google/gemini-3.5-flash
      retries: 2
      cooldown: 1m
```

## 命名命令

在代理的 `commands:` 字段下定义提示快捷方式：

```yaml
agents:
  root:
    model: openai/gpt-5
    instruction: 你是系统管理员。
    commands:
      df: "检查我的磁盘上有多少可用空间"
      greet: "向 ${env.USER} 问好"
```

在 TUI 中使用 `/df` 或从 CLI 使用 `docker agent run agent.yaml /df` 调用它们。命名命令立即执行，即使代理正在处理另一条消息。

### 命令格式

命令可以发送提示、切换代理或打开 URL。有关字段参考、参数和工具调用扩展、可重用组以及特定于前端的行为，请参见[自定义命令](/ai/docker-agent/configuration/commands/)。其他配置字段中的环境插值由[变量展开](/ai/docker-agent/configuration/overview/#variable-expansion-in-config-fields)涵盖。

### 代理切换命令

`agent:` 命令在同一会话中切换到团队中的任何代理。有关示例以及与 `handoff` 和 `transfer_task` 的比较，请参见[代理切换命令](/ai/docker-agent/configuration/commands/#agent-switching-commands)。

### URL 命令

`url:` 命令在完整的 TUI 中打开浏览器。有关会话 ID 替换、验证以及 CLI/精简 TUI 行为，请参见 [URL 命令](/ai/docker-agent/configuration/commands/#url-commands)。

## 只读代理

在代理上设置 `readonly: true` 以将其所有工具集限制为注释为只读的工具。可变工具在加载时被过滤掉 — 代理无法列出或调用它们，即使模型产生幻觉调用。

您还可以在单个工具集上设置 `readonly: true` 以仅限制该工具集，同时保持其他工具集不受限制。

```yaml
agents:
  # 代理级只读：每个工具集都限制为只读工具。
  inspector:
    model: anthropic/claude-sonnet-4-5
    description: 只读检查器，可以探索但永远不会修改。
    instruction: 探索项目。不要进行更改。
    readonly: true
    toolsets:
      - type: filesystem
      - type: shell

  # 工具集级只读：仅文件系统工具集受限制；
  # shell 工具集保留其所有工具。
  mixed:
    model: anthropic/claude-sonnet-4-5
    description: 只读文件访问，完整的 shell 访问。
    instruction: 您可以读取文件并运行任何 shell 命令。
    toolsets:
      - type: filesystem
        readonly: true
      - type: shell
```

有关完整示例，请参见 [`examples/readonly.yaml`](https://github.com/docker/docker-agent/blob/main/examples/readonly.yaml)。

> [!NOTE]
> **哪些工具是只读的？**
>
> 工具是否为只读由其 `ReadOnlyHint` 注释确定。对于内置工具，只读操作（列表/读取/搜索）带有提示；可变操作（写入/删除/执行）则没有。自定义和 MCP 工具通过自己的注释公开提示。

## 完整示例

```yaml
models:
  claude:
    provider: anthropic
    model: claude-sonnet-4-5
    max_tokens: 64000

agents:
  root:
    model: claude
    description: 协调开发的技术负责人
    instruction: |
      你是技术负责人。分析请求并委托
      给合适的专家。在响应之前始终审查工作。
    welcome_message: "👋 我是您的技术负责人。今天我能帮您什么？"
    sub_agents: [developer, researcher]
    add_date: true
    add_environment_info: true
    fallback:
      models: [openai/gpt-5]
    toolsets:
      - type: think
    commands:
      review: "审查所有最近的代码更改是否存在问题"
    hooks:
      session_start:
        - type: command
          command: "./scripts/setup.sh"

  developer:
    model: claude
    description: 专家软件开发人员
    instruction: 编写干净、经过测试、可用于生产的代码。
    max_iterations: 30
    toolsets:
      - type: filesystem
      - type: shell
      - type: think
      - type: todo

  researcher:
    model: openai/gpt-5
    description: 具有记忆的网络研究员
    instruction: 搜索信息并记住发现。
    toolsets:
      - type: mcp
        ref: docker:duckduckgo
      - type: memory
        path: ./research.db
```
