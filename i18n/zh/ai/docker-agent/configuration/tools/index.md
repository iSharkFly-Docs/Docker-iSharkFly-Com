---
title: 工具配置
description: 配置内置工具、MCP 工具和基于 Docker 的工具的完整参考。
---

# 工具配置

_配置内置工具、MCP 工具和基于 Docker 的工具的完整参考。_

## 内置工具

内置工具包含在 Docker Agent 中，不需要外部依赖。通过 `type` 将它们添加到代理的 `toolsets` 列表中。每个工具的专用页面涵盖其完整的配置选项、可用操作和示例。

| 类型 | 描述 | 页面 |
| --- | --- | --- |
| `file` | 读取、写入和编辑单个文件 | [File](/ai/docker-agent/tools/file/) |
| `filesystem` | 读取、写入、列表、搜索、导航 | [Filesystem](/ai/docker-agent/tools/filesystem/) |
| `git` | 只读仓库检查（status、log、branches、show、blame） | [Git](/ai/docker-agent/tools/git/) |
| `shell` | 同步执行 shell 命令 | [Shell](/ai/docker-agent/tools/shell/) |
| `background_jobs` | 运行和管理长时间运行的 shell 命令 | [Background Jobs](/ai/docker-agent/tools/background-jobs/) |
| `scheduler` | 安排指令在某个时间或按循环间隔运行 | [Scheduler](/ai/docker-agent/tools/scheduler/) |
| `environment` | 报告操作系统和解析的 shell（只读、无参数、自动批准） | [Environment](/ai/docker-agent/tools/environment/) |
| `datetime` | 以模型选择的格式和时区显示当前日期和时间（只读） | [Date and Time](/ai/docker-agent/tools/datetime/) |
| `calculator` | 无需代码执行的精确算术 | [Calculator](/ai/docker-agent/tools/calculator/) |
| `think` | 推理草稿本 | [Think](/ai/docker-agent/tools/think/) |
| `random` | 具有代理选择的包含边界的随机整数 | [Random](/ai/docker-agent/tools/random/) |
| `plan` | 用于多代理协作的共享持久草稿本 | [Plan](/ai/docker-agent/tools/plan/) |
| `session_context` | 引用先前会话作为上下文（只读） | [Session Context](/ai/docker-agent/tools/session_context/) |
| `todo` | 任务列表管理 | [Todo](/ai/docker-agent/tools/todo/) |
| `memory` | 持久键值存储（SQLite） | [Memory](/ai/docker-agent/tools/memory/) |
| `tasks` | 跨会话共享的持久任务数据库 | [Tasks](/ai/docker-agent/tools/tasks/) |
| `fetch` | 带有 text/markdown/html 输出的 HTTP `GET` 请求 | [Fetch](/ai/docker-agent/tools/fetch/) |
| `script` | 自定义 shell 脚本作为工具 | [Script](/ai/docker-agent/tools/script/) |
| `lsp` | 语言服务器协议集成 | [LSP](/ai/docker-agent/tools/lsp/) |
| `api` | 自定义 HTTP API 工具 | [API](/ai/docker-agent/tools/api/) |
| `openapi` | 将 OpenAPI 3.x 文档的每个操作导入为工具 | [OpenAPI](/ai/docker-agent/tools/openapi/) |
| `rag` | 对索引源进行检索增强生成 | [RAG](/ai/docker-agent/tools/rag/) |
| `model_picker` | 让代理每轮在多个模型之间选择 | [Model Picker](/ai/docker-agent/tools/model-picker/) |
| `user_prompt` | 交互式用户输入 | [User Prompt](/ai/docker-agent/tools/user-prompt/) |
| `open_url` | 在用户的默认浏览器中打开固定 URL | [Open URL](/ai/docker-agent/tools/open-url/) |
| `transfer_task` | 委托给子代理（自动启用） | [Transfer Task](/ai/docker-agent/tools/transfer-task/) |
| `background_agents` | 并行子代理调度 | [Background Agents](/ai/docker-agent/tools/background-agents/) |
| `webhook` | 向配置的目标发送可靠通知，带重试（Slack、Discord、Telegram、IFTTT、Teams 等） | [Webhook](/ai/docker-agent/tools/webhook/) |
| `handoff` | 本地对话交接到同一配置中的另一个代理（由 `handoffs:` 自动启用） | [Handoff](/ai/docker-agent/tools/handoff/) |
| `a2a` | A2A 远程代理连接 | [A2A](/ai/docker-agent/tools/a2a/) |
| `mcp_catalog` | 从 Docker MCP 目录按需发现和激活远程 MCP 服务器 | [MCP Catalog](/ai/docker-agent/tools/mcp-catalog/) |

**示例：**

```yaml
toolsets:
  - type: filesystem
  - type: shell
  - type: background_jobs
  - type: think
  - type: todo
  - type: memory
    path: ./dev.db
```

## MCP 工具

通过[模型上下文协议](https://modelcontextprotocol.io/)用外部工具扩展代理。有关 `mcp` 工具集的独立概述，请参阅 [MCP 工具页面](/ai/docker-agent/tools/mcp/)。

> [!TIP]
> **可重用的 MCP 定义**
>
> 重复的 MCP 服务器定义可以提升到顶级 `mcps:` 部分，并通过 `{type: mcp, ref: <name>}` 按名称引用。参见[可重用 MCP 服务器](/ai/docker-agent/configuration/overview/#reusable-mcp-servers-mcps)。

### Docker MCP（推荐）

使用 `ref: docker:<name>` 通过 MCP 网关运行目录服务器。有关示例和属性参考，请参阅 [Docker MCP](/ai/docker-agent/tools/mcp/#docker-mcp-recommended)。

### 本地 MCP（stdio）

使用 `command`、`args` 和 `env` 运行本地子进程。有关属性参考，请参阅[本地 MCP](/ai/docker-agent/tools/mcp/#local-mcp-stdio)；[自动安装](#自动安装工具)可以提供命令二进制文件。

### 远程 MCP（Streamable HTTP / SSE）

使用 `remote.url` 连接到托管的 MCP 服务器或 Unix 套接字。有关属性参考，请参阅[远程 MCP](/ai/docker-agent/tools/mcp/#remote-mcp-streamable-http--sse)，以及 [远程 MCP 服务器](/ai/docker-agent/features/remote-mcp/)了解 OAuth 配方和公共端点。

## 自动安装工具

在配置需要二进制命令的 MCP 或 LSP 工具时，Docker Agent 可以**自动下载和安装**该命令（如果系统上尚不可用）。这使用 [aqua 注册表](https://github.com/aquaproj/aqua-registry) — 一个精心策划的 CLI 工具包索引。

### 工作原理

1. 当加载带有 `command` 的工具集时，Docker Agent 检查命令是否在您的 `PATH` 中可用
2. 如果找不到，它会检查 Docker Agent 工具目录（`~/.cagent/tools/bin/`）
3. 如果仍然找不到，它会在 aqua 注册表中查找命令并自动安装

### 显式包引用

使用 `version` 属性指定要安装的确切包：

```yaml
toolsets:
  - type: mcp
    command: gopls
    version: "golang/tools@v0.21.0"
    args: ["mcp"]
  - type: lsp
    command: rust-analyzer
    version: "rust-lang/rust-analyzer@2024-01-01"
    file_types: [".rs"]
```

格式为 `owner/repo` 或 `owner/repo@version`。省略版本时，使用最新版本。

### 自动检测

如果未设置 `version` 属性，Docker Agent 会通过搜索 aqua 注册表从命令名称自动检测包：

```yaml
toolsets:
  - type: mcp
    command: gopls  # 自动检测为 golang/tools
    args: ["mcp"]
```

### 提取安全性

GitHub 发布存档和原始二进制文件通过根文件系统句柄写入。目标路径无法通过 `..` 或符号链接逃逸包目录，包括提取期间替换的符号链接。允许包目录内的相对符号链接；绝对符号链接被拒绝。

### 校验和验证

在 aqua 注册表包含校验和清单的情况下，下载的二进制文件在安装前会针对它进行验证。验证行为取决于公布的校验和类型：

- **强校验和（sha256、sha512 等）** — 在安装二进制文件之前验证。如果下载的存档不匹配，安装将中止并返回错误（失败关闭）。
- **不支持或弱校验和类型（例如 md5、sha1）** — 跳过并发出警告；安装继续而不验证。
- **无清单** — 如果注册表条目中没有公布校验和，二进制文件将在无验证的情况下安装。

### version_overrides 解析

自动安装程序正确解析 aqua 注册表中的 **`version_overrides`** 条目。许多常见工具（例如 `fzf`）将其包配置（包括下载 URL 和校验和）保存在 `version_overrides` 下，而不是注册表条目的顶级。这些工具以前静默安装失败；现在已正确处理。

### 禁用自动安装

**每个工具集** — 将 `version` 设置为 `"false"` 或 `"off"`：

```yaml
toolsets:
  - type: mcp
    command: my-custom-server
    version: "false"
```

**全局** — 设置 `DOCKER_AGENT_AUTO_INSTALL` 环境变量：

```bash
export DOCKER_AGENT_AUTO_INSTALL=false
```

### 环境变量

| 变量 | 默认值 | 描述 |
| --- | --- | --- |
| `DOCKER_AGENT_AUTO_INSTALL` | （已启用） | 设置为 `false` 以禁用所有自动安装 |
| `DOCKER_AGENT_TOOLS_DIR` | `~/.cagent/tools/` | 已安装工具的基础目录 |
| `GITHUB_TOKEN` | — | 用于提高 API 速率限制的 GitHub 令牌（可选） |

已安装的二进制文件放置在 `~/.cagent/tools/bin/` 中并缓存，因此只下载一次。

> [!TIP]
> 自动安装支持 Go 包（通过 `go install`）和 GitHub 发布二进制文件（通过存档下载）。aqua 注册表元数据决定使用哪种方法。

## 工具集生命周期

长时间运行的工具集 — 本地 MCP 服务器（stdio）、远程 MCP 服务器（Streamable HTTP / SSE）和 LSP 服务器 — 由单个主管程序管理，该程序可以在它们崩溃、超时或断开会话时自动重新连接。工具集上的 `lifecycle` 块允许您按工具集调整该主管程序。它适用于每个 `type: mcp` 和 `type: lsp` 工具集。

最简单的旋钮是 `profile`，它选择一个预设：

| 配置文件 | 自动重启 | 用例 |
| --- | --- | --- |
| `resilient` | 是 | 默认。断开连接时指数退避；如果工具集不可用，代理继续运行。与历史 Docker Agent 行为匹配。 |
| `strict` | 否 | 快速失败。将工具集标记为必需。用于 CI / 无头运行，其中缺少依赖项应该是硬错误。 |
| `best-effort` | 否 | 单次尝试，不重试。适用于不稳定性不应放大为重启循环的实验性 MCP。 |

```yaml
toolsets:
  - type: mcp
    ref: docker:duckduckgo
    lifecycle:
      profile: resilient   # 默认；此处显示以便清晰

  - type: lsp
    command: gopls
    file_types: [".go"]
    lifecycle:
      profile: strict

  - type: mcp
    ref: docker:openbnb-airbnb
    lifecycle:
      profile: best-effort
```

### 调整默认值

在 `lifecycle` 上设置的任何字段都会覆盖配置文件预设，因此您可以混合搭配：选择一个配置文件，只覆盖您关心的旋钮。

```yaml
toolsets:
  - type: mcp
    command: docker
    args: ["mcp", "gateway"]
    lifecycle:
      profile: resilient
      max_restarts: 10        # 比默认的 5 次尝试更长时间
      backoff:
        initial: 500ms
        max: 1m
        multiplier: 2
        jitter: 0.2           # 20% 随机偏移以避免雷鸣般的重试
```

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| `profile` | string | `resilient`（默认）、`strict`、`best-effort` 之一。为所有其他字段选择默认值。 |
| `restart` | string | 断开连接后主管程序应何时重新连接：`never`、`on_failure`（默认）或 `always`。对于**远程** MCP 工具集（Streamable HTTP / SSE），`on_failure` 自动提升为 `always`，以便空闲超时关闭可以优雅地重新连接 — `never` 仍然受到尊重。 |
| `max_restarts` | int | 工具集被标记为 `Failed` 之前的最大连续重启尝试次数。`0` 使用配置文件默认值（5）；`-1` 表示无限制。 |
| `backoff.initial` | duration | 尝试之间的首次等待时间（Go 持续时间：`500ms`、`1s` 等）。默认：`1s`。 |
| `backoff.max` | duration | 尝试之间等待时间的上限。默认：`32s`。 |
| `backoff.multiplier` | number | 每次尝试应用的乘数。默认：`2`。 |
| `backoff.jitter` | number | 计算延迟的分数（0..1），作为均匀随机偏移应用。`0` 禁用抖动（默认）。 |
| `required` | boolean | 将工具集标记为关键。目前这是信息性的；未来的预加载阶段将在必需工具集无法达到就绪状态时拒绝启动代理。在 `strict` 下默认为 `true`，否则为 `false`。 |
| `startup_timeout` | duration | 初始连接+初始化持续时间的上限。自 v1.94.0 起强制执行：到期时工具集保持停止，运行时在下一轮重试。 |
| `call_timeout` | duration | 单个工具调用的上限，包括一次重连重试。强制执行：到期时调用被取消并作为工具错误向模型显示；取消传播到服务器。`0`/未设置表示无超时 — 仅选择加入，无配置文件默认值。 |

> [!NOTE]
> **`required` 尚未强制执行**
>
> 架构验证此字段，主管程序存储它，但还没有代码路径对其采取行动。现在记录它，以便今天编写的配置文件在计划的预加载阶段落地时继续工作。选择 `strict` 配置文件是向前兼容的 — 它将自动开始强制执行 `required=true`。

### 在运行时检查和重启工具集

TUI 通过两个斜杠命令公开主管程序：

- `/tools` — 统一工具对话框。其顶部部分列出当前代理上的每个工具集及其生命周期状态（`Stopped`、`Starting`、`Ready`、`Degraded`、`Restarting`、`Failed`）、重启计数和最后错误；其底部部分列出代理可以调用的每个工具，按类别分组。使用此命令可以用一个命令同时回答"代理可以做什么？"和"有什么降级了吗？"。
- `/toolset-restart <name>` — 强制主管程序重新连接命名的工具集。在完成 OAuth 后、远程 MCP 服务器重新部署后或 `gopls` 等 LSP 卡住时很有用。

有关完整的斜杠命令列表，请参阅 [TUI 参考](/ai/docker-agent/features/tui/)。

有关完整的生命周期配置示例，请参阅 [`examples/lifecycle.yaml`](https://github.com/docker/docker-agent/blob/main/examples/lifecycle.yaml)。

## TOON 编码的工具输出

许多 MCP 服务器返回消耗大量上下文预算的冗长 JSON 响应。工具集上的 `toon` 字段在结果显示给模型之前，透明地将匹配工具的顶级 JSON 对象输出重新编码为 [TOON](https://github.com/alpkeskin/gotoon) — 一种紧凑的、模型友好的键/值格式。

```yaml
toolsets:
  - type: mcp
    ref: docker:github-official
    toon: ".*"          # 对此 MCP 服务器的每个工具进行 toon 化
  - type: mcp
    command: my-server
    toon: "list_.*,get_.*" # 仅对 list_/get_ 工具进行 toon 化
```

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| `toon` | string | 以逗号分隔的正则表达式，匹配其顶级 JSON 对象输出应重新编码为 TOON 的工具名称。顶级数组、非空标量、无效 JSON 和不匹配的输出保持不变。返回 JSON `null` 的匹配工具目前产生空输出。 |

当工具的输出不是有效 JSON 时，它原样返回 — TOON 编码是尽力而为的，永不破坏发出纯文本的工具。

> [!NOTE]
> **何时使用 TOON**
>
> TOON 可以减少返回 JSON 对象的 MCP 工具的有效负载大小，包括包含记录数组的对象。顶级数组目前保持不变。当架构规则时效果最好；具有深度嵌套或异构形状的一次性响应可能受益较少。

## 每工具集模型路由

工具集上的 `model` 字段覆盖该工具集的工具返回后**下一轮**调用哪个 LLM — 让您用更便宜或更快的模型处理简单的工具结果（文件读取、知识库查找、shell stdout），同时保留代理的主模型用于推理。

```yaml
models:
  primary:
    provider: anthropic
    model: claude-sonnet-4-5
  fast:
    provider: anthropic
    model: claude-haiku-4-5

agents:
  root:
    model: primary
    toolsets:
      - type: filesystem
        model: fast            # 用快速模型处理文件读取
      - type: shell
        model: fast            # 同样用于 shell stdout
      - type: mcp
        ref: docker:github-official
        model: openai/gpt-4o-mini  # 内联 provider/model 也可以
```

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| `model` | string | 用于处理此工具集工具结果的 LLM 轮次的模型。可以是 `models:` 部分的名称或内联 `provider/model`（例如 `openai/gpt-4o-mini`）。覆盖是**一次性的**：后续轮次返回代理的主模型。 |

当单轮中的多个工具调用来自具有不同 `model` 覆盖的工具集时，运行时选择设置了覆盖的**第一个**工具调用的覆盖。有关完整配置，请参阅 [`examples/per_tool_model_routing.yaml`](https://github.com/docker/docker-agent/blob/main/examples/per_tool_model_routing.yaml)。

## 工具过滤

工具集可能公开许多工具。使用 `tools` 属性仅白名单代理需要的工具。这适用于任何工具集类型 — 不仅仅是 MCP：

```yaml
toolsets:
  - type: mcp
    ref: docker:github-official
    tools: ["list_issues", "create_issue", "get_pull_request"]
  - type: filesystem
    tools: ["read_file", "search_files_content"]
  - type: shell
    tools: ["shell"]
```

> [!TIP]
> 过滤工具可以提高代理性能 — 更少的工具意味着模型对使用哪个工具的困惑更少。

## 工具指令

添加在加载工具集时注入的特定上下文指令：

```yaml
toolsets:
  - type: mcp
    ref: docker:github-official
    instruction: |
      使用这些工具来管理 GitHub 问题。
      在创建新问题之前始终检查现有问题。
      默认用 'triage' 标记新问题。
```

默认情况下，`instruction:` 字段**替换**工具集的内置指令（如果有）。要保留内置指导并在其基础上添加您自己的规则，请在指令文本中的任何位置包含 `{ORIGINAL_INSTRUCTIONS}` 占位符。在运行时，它会展开为工具集的默认指令：

```yaml
toolsets:
  # 丰富：保留内置指令，然后添加您自己的规则
  - type: filesystem
    instruction: |
      {ORIGINAL_INSTRUCTIONS}

      ## 项目特定规则
      - 永远不要修改 `src/` 目录之外的文件。
      - 在覆盖文件之前始终创建备份。

  # 丰富：在内置指令之前添加您的规则
  - type: shell
    instruction: |
      重要：只在项目根目录内运行命令。
      {ORIGINAL_INSTRUCTIONS}

  # 替换：省略占位符以完全丢弃内置指令
  - type: mcp
    ref: docker:github-official
    instruction: |
      只读取 GitHub 问题。永远不要创建、编辑或关闭任何东西。
```

三种模式一目了然：

| 模式 | 描述 |
| --- | --- |
| `{ORIGINAL_INSTRUCTIONS}` 然后是您的文本 | 在默认值之后追加您的规则 |
| 您的文本然后是 `{ORIGINAL_INSTRUCTIONS}` | 在默认值之前添加您的规则 |
| 无占位符 | 完全替换默认值 |

有关完整示例，请参阅 [`examples/toolset_instructions.yaml`](https://github.com/docker/docker-agent/blob/main/examples/toolset_instructions.yaml)。

## 延迟工具加载

按需加载工具以加速代理启动。当工具集被延迟时，其工具会延迟注册 — 工具服务器进程在代理首次调用其工具之前不会启动。这对于启动时间很重要的大型工具集（例如，具有数百个工具的 MCP 服务器）很有用。

```yaml
toolsets:
  - type: mcp
    ref: docker:github-official
    defer: true
  - type: mcp
    ref: docker:slack
    defer: true
  - type: filesystem
```

或延迟工具集内的特定工具：

```yaml
toolsets:
  - type: mcp
    ref: docker:github-official
    defer:
      - "list_issues"
      - "search_repos"
```

当 `defer` 是工具名称列表时，只有这些特定工具被延迟；工具集中的所有其他工具会立即加载。设置 `defer: true` 延迟整个工具集。

### 使用 `search_tool` 进行工具发现

当整个工具集被延迟（`defer: true`）时，延迟的工具集向代理公开两个内置工具：

- **`search_tool`** — 通过关键字发现可用的延迟工具。搜索使用**模糊匹配**对工具名称和描述：查询的所有字符必须按顺序出现在目标字符串中（但不一定相邻），因此像 `"crfil"` 这样的查询匹配 `"create_file"`。返回带有描述的匹配工具名称列表。
- **`add_tool`** — 按名称激活发现的工具，使其可供使用。

这些工具让代理按需浏览大型工具集，而无需预先激活每个工具。

有关完整示例，请参阅 [`examples/deferred.yaml`](https://github.com/docker/docker-agent/blob/main/examples/deferred.yaml)。

### 提供者原生工具搜索（OpenAI）

在支持它的 OpenAI 模型上，延迟目录可以改为通过 OpenAI 托管的[工具搜索](https://developers.openai.com/api/docs/guides/tools-tool-search)进行搜索。使用 `provider_opts.native_tool_search` 按模型选择加入：

```yaml
models:
  gpt:
    provider: openai
    model: gpt-5.6-sol
    provider_opts:
      native_tool_search: true
```

然后，每个延迟的工具都会在 `defer_loading: true` 旁边向 API 声明，以及一个服务器执行的 `tool_search` 工具，因此模型直接发现和调用延迟的工具，无需 `search_tool`/`add_tool` 往返。`search_tool` 和 `add_tool` 保持可用。工具集 `tools`、`read_only` 和技能允许列表适用于目录，与常规工具完全相同，权限也是如此。

对于不支持的模型（只有支持延迟工具的 `openai` 模型符合条件；`chatgpt` 提供者和 OpenAI 兼容端点，包括带有自定义 `base_url` 的 `openai`，不符合条件）、在 Chat Completions 请求上以及在没有该选项的后备模型上，该选项被忽略，保留旧版行为。使用 `code_mode_tools` 的代理保留旧版行为：包装的工具可通过 `run_tools_with_javascript` 访问，而 todo 和可重复工具保持直接可调用。

原生搜索还启用有序响应回放，包括加密推理。对于仅原生工作流，告诉代理优先使用原生工具搜索而不是 `search_tool`/`add_tool`；这些工具对于后备模型仍然可用。

有关完整示例，请参阅 [`examples/deferred_native_tool_search.yaml`](https://github.com/docker/docker-agent/blob/main/examples/deferred_native_tool_search.yaml)。

## 组合示例

```yaml
agents:
  root:
    model: anthropic/claude-sonnet-4-5
    description: 功能齐全的开发者助手
    instruction: 你是一位专家开发者。
    toolsets:
      # 内置工具
      - type: filesystem
      - type: shell
      - type: think
      - type: todo
      - type: memory
        path: ./dev.db
      - type: user_prompt
      # 用于代码智能的 LSP
      - type: lsp
        command: gopls
        file_types: [".go"]
      # 自定义脚本
      - type: script
        shell:
          run_tests:
            description: 运行测试套件
            cmd: task test
          lint:
            description: 运行 linter
            cmd: task lint
      # 自定义 API 工具
      - type: api
        api_config:
          name: get_status
          method: GET
          endpoint: "https://api.example.com/status"
          instruction: 检查服务健康状态
      # Docker MCP 工具
      - type: mcp
        ref: docker:github-official
        tools: ["list_issues", "create_issue"]
      - type: mcp
        ref: docker:duckduckgo
      # 远程 MCP
      - type: mcp
        remote:
          url: "https://internal-api.example.com/mcp"
          transport_type: "streamable"
          headers:
            Authorization: "Bearer ${env.INTERNAL_TOKEN}"
```

> [!WARNING]
> **工具集顺序很重要**
>
> 如果多个工具集提供同名工具，第一个获胜。有意地排序您的工具集。
