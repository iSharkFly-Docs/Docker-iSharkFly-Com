---
title: 配置概述
description: Docker Agent 使用 YAML 或 HCL 配置文件来定义代理、模型、工具及其关系。
---

# 配置概述

_Docker Agent 使用 YAML 或 HCL 配置文件来定义代理、模型、工具及其关系。_

## 文件结构

Docker Agent 配置可以使用 YAML 或 HCL 编写。本页示例使用 YAML；基于块的 HCL 语法请参见 [HCL 配置](/ai/docker-agent/configuration/hcl/)。

Docker Agent 配置包含以下主要部分:

```bash
# 1. 版本 — 配置架构版本（可选但建议使用）
version: 16

# 2. 元数据 — 用于分发的可选代理元数据
metadata:
  author: my-org
  description: 我的有用代理
  version: "1.0.0"

# 3. 模型 — 定义 AI 模型及其参数
models:
  claude:
    provider: anthropic
    model: claude-sonnet-4-5
    max_tokens: 64000

# 4. 代理 — 定义 AI 代理及其行为（至少需要一个）
agents:
  root:
    model: claude
    description: 一个有用的助手
    instruction: 你很有帮助。
    toolsets:
      - type: think

# 5. RAG — 定义检索增强生成源（可选）
rag:
  docs:
    docs: ["./docs"]
    strategies:
      - type: chunked-embeddings
        embedding_model: openai/text-embedding-3-small

# 6. MCP — 可重用的 MCP 服务器定义（可选）
mcps:
  github:
    remote:
      url: https://api.githubcopilot.com/mcp
      transport_type: sse

# 7. 提供商 — 可选的可重用提供商定义
providers:
  my_provider:
    provider: anthropic  # 或 openai（默认）、google、amazon-bedrock 等
    token_key: MY_API_KEY
    max_tokens: 16384

# 8. 权限 — 代理级工具权限规则（可选）
#    对于用户范围的全局权限，请参见 ~/.config/cagent/config.yaml
permissions:
  allow: ["read_*"]
  deny: ["shell:cmd=sudo*"]

# 9. 命令和技能 — 在代理之间共享的可重用命名组（可选）
commands:
  ci:
    deploy: "部署应用程序"
skills:
  base: [local, git]

# 10. 工具集 — 在代理之间共享的可重用命名工具集定义（可选）
toolsets:
  fs:
    type: filesystem
```

可重用的 [评估器](/ai/docker-agent/configuration/evaluators/) 也可以在顶层定义。
它们通过 TypeSafe Jev 等提供商返回类型化评估，独立于聊天模型和工具批准策略。

## 最小配置

最简单的配置 — 带有内联模型的单个代理：

```yaml
agents:
  root:
    model: openai/gpt-5
    description: 一个有用的助手
    instruction: 你是一个有用的助手。
```

相同配置的 HCL 版本：

```hcl
agent "root" {
  model       = "openai/gpt-5"
  description = "一个有用的助手"
  instruction = "你是一个有用的助手。"
}
```

## 内联与命名模型

模型可以内联引用或在 `models` 部分定义：

- **内联** — 快速简单。直接使用 `provider/model` 语法：`model: openai/gpt-5`
- **命名** — 完全控制参数，可在代理之间重用：`model: my_claude`

## 配置部分

- [**HCL 配置**](/ai/docker-agent/configuration/hcl/) — 使用带标签的块、heredoc 和基于块的工具定义在 HCL 中编写相同的代理架构。
- [**代理配置**](/ai/docker-agent/configuration/agents/) — 所有代理属性：模型、指令、工具、子代理、钩子等。
- [**模型配置**](/ai/docker-agent/configuration/models/) — 提供商设置、参数、思考预算和特定于提供商的选项。
- [**工具配置**](/ai/docker-agent/configuration/tools/) — 内置工具、MCP 工具、Docker MCP、LSP、API 工具和工具过滤。

## 高级配置

- [**钩子**](/ai/docker-agent/configuration/hooks/) — 在工具调用和会话开始/结束等生命周期事件时运行 shell 命令。
- [**权限**](/ai/docker-agent/configuration/permissions/) — 控制哪些工具自动批准、需要确认或被阻止。
- [**沙箱模式**](/ai/docker-agent/configuration/sandbox/) — 在隔离的 Docker 容器中运行代理以提高安全性。
- [**结构化输出**](/ai/docker-agent/configuration/structured-output/) — 约束代理响应以匹配特定的 JSON 架构。
- [**变体**](/ai/docker-agent/configuration/flavors/) — 发布一个带有命名变体的代理文件，在运行时作为 YAML 补丁启用。

## 环境变量

在运行时解析 API 密钥和机密，而不是将它们嵌入代理配置。环境变量、标头和 URL 等字段可以包含字面机密；请使用 `${env.VAR}` 引用或下面的机密管理选项。有关提供凭据的所有方法（env 文件、Docker Compose 机密、Docker Agent env 文件），请参见[管理机密](/ai/docker-agent/guides/secrets/)。

有关内置提供商密钥和身份验证方法的完整列表，请参见[提供商凭据](/ai/docker-agent/providers/overview/#provider-credentials)。

**工具自动安装：**

| 变量              | 描述                                                     |
| --------------------- | --------------------------------------------------------------- |
| `DOCKER_AGENT_AUTO_INSTALL` | 设置为 `false` 以禁用自动工具安装           |
| `DOCKER_AGENT_TOOLS_DIR`    | 覆盖已安装工具的基本目录（默认：`~/.cagent/tools/`） |

**运行时覆盖：**

| 变量                            | 描述                                                                                          |
| ----------------------------------- | ---------------------------------------------------------------------------------------------------- |
| `DOCKER_AGENT_DATA_DIR`             | 覆盖数据目录（默认：`~/.cagent`），包括会话和提示历史记录。`--data-dir` 标志优先。 |
| `DOCKER_AGENT_DEFAULT_MODEL`        | 未指定模型时使用的默认模型，以 `provider/model` 形式（例如 `openai/gpt-5`）。      |
| `DOCKER_AGENT_MODELS_GATEWAY`       | 通过网关路由模型流量。等同于 `--models-gateway` 标志。                    |
| `DOCKER_AGENT_HIDE_TELEMETRY_BANNER`| 设置为 `1` 以禁止首次运行的遥测通知。                                               |
| `DOCKER_AGENT_AUTO_UPDATE`          | 设置为真值（`1`、`true`、`yes`、`on`）以让独立版本二进制文件在运行前自动更新。请参见[可选自动更新](/ai/docker-agent/getting-started/installation/#optional-self-updates)。 |
| `DOCKER_AGENT_NO_TOKEN_EXCHANGE`    | 设置为 `1` 以阻止 Docker Agent 交换 `docker login` 存储的访问令牌以获取 Docker 令牌。请参见 [Docker 身份验证](/ai/docker-agent/guides/secrets/#docker-authentication)。 |
| `DOCKER_AGENT_HUB_LOGIN_URL`        | 将令牌交换指向 Docker 暂存环境。除非是 HTTPS `docker.com` URL，否则忽略。 |
| `DOCKER_AGENT_DISABLE_DESKTOP_PROXY` | 设置为真值（`1`、`true`、`yes`、`on`）以绕过每个请求的 Docker Desktop PAC 适配器并恢复标准 `HTTP_PROXY`/`HTTPS_PROXY`/`ALL_PROXY`/`NO_PROXY` 路由。 |

> [!NOTE]
> **旧版 `CAGENT_*` 别名**
>
> 为了向后兼容，这些变量也接受旧版 `CAGENT_` 前缀（例如 `CAGENT_DEFAULT_MODEL`、`CAGENT_MODELS_GATEWAY`、`CAGENT_HIDE_TELEMETRY_BANNER`）。`DOCKER_AGENT_DATA_DIR` 和 `DOCKER_AGENT_DISABLE_DESKTOP_PROXY` 是例外：它们没有旧版 `CAGENT_*` 别名。在新设置中优先使用 `DOCKER_AGENT_*` 形式。

> [!IMPORTANT]
> 模型引用区分大小写：`openai/gpt-5` 与 `openai/GPT-5` 不同。

## 配置字段中的变量展开

Docker Agent 在许多配置字段中展开 `${env.VAR}` 引用。这是**所有地方的规范语法** — 优先在每个字段使用它。两个引擎支持它：用于提示/HTTP 字段的完整 JavaScript 评估器（您还可以获得默认值、三元运算符和工具调用），以及用于文件系统/环境字段的更简单的路径展开器（它还接受旧版 `$VAR` / `${VAR}` / `~` shell 形式）。在任何地方选择 `${env.VAR}` 总是有效的；一个警告是路径展开器不评估更丰富的 JS 表达式。在 JS 模板字段中使用 shell 风格的 `$VAR` 目前是静默无操作，因此字面字符串会被传递。跟踪问题：[#2615](https://github.com/docker/docker-agent/issues/2615)。

### JavaScript 模板字面量 — `${env.VAR}`

用于代理提示或 HTTP 流量被模板化的地方。由 JS 评估器支持，因此您还可以获得 `||` 默认值、三元运算符和工具调用（`${tool({...})}`）。

适用于：

- `agents.<name>.description`
- `agents.<name>.welcome_message`
- `agents.<name>.instruction`
- `agents.<name>.commands.*`（字符串形式和 `instruction:` 字段）
- `toolsets[*].instruction`
- `toolsets[*].headers` 和 `toolsets[*].remote.headers`（MCP、A2A、OpenAPI、fetch、API）

对于 `api` 工具集，`api_config.endpoint` 和 `api_config.headers` 也通过 JS 展开器渲染（适用相同的语法）。

```yaml
agents:
  root:
    description: "${env.USER || 'guest'} 的助手"
    commands:
      deploy: "将 ${env.PROJECT_NAME || 'app'} 部署到 ${env.ENV || 'staging'}"
    toolsets:
      - type: openapi
        url: https://api.example.com
        headers:
          Authorization: "Bearer ${env.INTERNAL_TOKEN}"
```

未定义的变量展开为空字符串。

### 路径和环境字段 — `${env.VAR}`（规范）、`$VAR` / `${VAR}` / `~`（别名）

用于文件系统路径和进程环境值。由 `os.ExpandEnv` 支持，加上针对当前用户主目录的波浪号展开。规范的 `${env.VAR}` 形式在这里也被接受，因此单个语法可在每个字段中使用；裸 `$VAR` / `${VAR}` shell 形式仍作为别名受支持。

适用于：

- `agents.<name>.toolsets[*].working_dir`（MCP、LSP）
- `agents.<name>.toolsets[*].path`（memory、tasks）
- `agents.<name>.toolsets[*].env` 值（MCP、shell、script、LSP）
- `agents.<name>.toolsets[*].shell.<tool>.working_dir`（脚本工具）
- `agents.<name>.hooks.*.working_dir`
- `~` 前缀也在任何文档化为这样的路径类字段中被接受。

```yaml
agents:
  root:
    toolsets:
      - type: memory
        path: "~/notes/${env.PROJECT}/memory.db"
      - type: mcp
        command: my-server
        working_dir: "${env.HOME}/work"
```

与上面的 JS 模板字段不同，这些只接受普通变量引用：这里**不会**评估更丰富的 JS 表达式（例如 `${env.VAR || 'default'}`），旧版 `$VAR` / `${VAR}` 形式继续向后兼容。

钩子和脚本工具 `env` 值只展开普通的 `${env.VAR}` 形式，针对 **OS 进程环境**解析（不查询 dotenv/机密提供商值）；裸 `$VAR` 或 `${VAR}` **按字面**传递，因此合法包含 `$` 的值（密码、模板）永远不会被破坏：

```yaml
agents:
  root:
    hooks:
      session_start:
        - type: command
          command: ./notify.sh
          working_dir: "~/scripts"                # ~、$VAR、${VAR}、${env.VAR} 都有效
          env:
            API_TOKEN: "${env.NOTIFY_TOKEN}"      # 展开
            PASSWORD: "pa$$word"                  # 保持字面
```

模型定义遵循相同的规则。在构建提供商时展开 `models.<name>.model` 和 `models.<name>.base_url` 字段，接受 `${env.VAR}` 和 `${VAR}`。当环境注入模型 ID 或端点时（例如导出模型引用作为变量的 Docker Compose / DMR 设置），这很有用：

```yaml
models:
  nemotron3:
    provider: dmr
    model: "${env.NEMOTRON3_MODEL}" # 在加载时从环境解析
    base_url: "${DMR_BASE_URL}"     # ${VAR} 也被接受
```

`token_key` **不**展开：它已经命名了保存 API 令牌的环境变量，因此其值用作键而不是替换。`model` 或 `base_url` 中未设置的变量被报告为错误，而不是使用空值拨号。

### 快速参考

| 字段                                         | `${env.X}` | `$X` / `${X}` | `~` |
| --------------------------------------------- | :--------: | :-----------: | :-: |
| `description`、`welcome_message`              |     ✓      |       ✗       |  ✗  |
| `instruction`（代理和工具集）             |     ✓      |       ✗       |  ✗  |
| `commands.*`                                  |     ✓      |       ✗       |  ✗  |
| `headers`、`remote.headers`、`api_config.headers` |     ✓      |       ✗       |  ✗  |
| `models.*.model`、`models.*.base_url`         |     ✓      |       ✓       |  ✗  |
| `working_dir`、`path`（工具集、脚本工具、钩子） |     ✓      |       ✓       |  ✓  |
| `env` 值（工具集）                        |     ✓      |       ✓       |  ✗  |
| `env` 值（钩子、脚本工具）              |     ✓      |   字面     |  ✗  |

`~` 前缀仅在路径类字段（`working_dir`、`path`）中有意义。在钩子和脚本工具 `env` 值中，"字面"意味着裸 `$X` / `${X}` 被原样传递给进程 — 只有 `${env.X}` 在那里被替换，因此包含 `$` 的值保持完整。

在任何地方优先使用 `${env.X}`。裸 `$X` / `${X}` 和 `~` 形式只在路径和 `env` 值字段中被接受，在那里它们仍被支持以向后兼容。

## 验证

Docker Agent 在启动时验证您的配置：

- 本地 `sub_agents` 必须引用配置中定义的代理（像 `myorg/agent:tag` 这样的外部 OCI 引用会自动从注册表拉取；用 `@sha256:…` 将它们固定到摘要以避免每次运行的注册表查找）
- 命名模型引用必须存在于 `models` 部分
- 提供商名称必须有效（`openai`、`anthropic`、`google`、`dmr` 等）
- 必须设置所需的环境变量（API 密钥）
- 验证工具特定的字段（例如，`path` 仅对 `memory` 有效）

## JSON 架构

对于 YAML 编辑器自动完成和验证，请使用 [Docker Agent JSON 架构](https://github.com/docker/docker-agent/blob/main/agent-schema.json)。将其添加到 YAML 文件顶部：

```bash
# yaml-language-server: $schema=https://raw.githubusercontent.com/docker/docker-agent/main/agent-schema.json
```

## 配置版本控制

Docker Agent 配置是版本化的。当前版本是 `16`。在配置顶部添加版本：

```yaml
version: 16

agents:
  root:
    model: openai/gpt-5
    # ...
```

当您加载较旧的配置时，Docker Agent 会自动将其迁移到最新架构。建议包含版本以确保一致的行为。

如果您使用需要更新架构版本的配置键或值语法，Docker Agent 将失败并出现严格解析错误，并包含如下提示：

```text
提示：此语法受配置版本 12 支持；更新顶级 'version' 字段（当前为 11）
```

按指示提升 `version` 字段以启用新语法。

相反，如果某个键在较旧的架构版本中有效但自那以后已被删除（例如，在版本 15 中删除的 `safer` shell 工具集标志 — 请参见 [Shell 工具文档](/ai/docker-agent/tools/shell/)），提示会告诉您该字段已消失并应删除，而不是建议您降低 `version`：

```text
提示：'safer' 是配置版本 14 的一部分，但已被删除；从配置中删除它，而不是降低顶级 'version' 字段
```

## 元数据部分

通过 OCI 注册表分发代理的可选元数据：

```yaml
metadata:
  author: my-org
  license: Apache-2.0
  description: 一个有用的编码助手
  readme: | # 在注册表中显示
    此代理帮助处理编码任务。
  version: "1.0.0"
  tags: [coding, review]
```

| 字段         | 描述                                |
| ------------- | ------------------------------------------ |
| `author`      | 作者或组织名称                |
| `license`     | 许可证标识符（例如 Apache-2.0、MIT） |
| `description` | 代理的简短描述            |
| `readme`      | 更长的 markdown 描述                |
| `version`     | 语义版本字符串                    |
| `tags`        | 用于分类和发现的标签      |

有关将代理发布到注册表，请参见[代理分发](/ai/docker-agent/concepts/distribution/)。

## 可重用的 MCP 服务器（`mcps:`）

顶级 `mcps:` 部分定义命名的 MCP 服务器配置，代理可以通过 `toolsets: [{type: mcp, ref: <name>}]` 引用。这避免了在代理之间重复相同的命令 / URL / 标头，并将凭据保存在一个地方。

```yaml
mcps:
  github:
    remote:
      url: https://api.githubcopilot.com/mcp
      transport_type: sse
  playwright:
    command: npx
    args: ["-y", "@modelcontextprotocol/server-playwright"]

agents:
  root:
    model: openai/gpt-5
    toolsets:
      - type: mcp
        ref: github        # 重用上面的定义
      - type: mcp
        ref: playwright
```

`mcps` 条目接受常规 `type: mcp` 工具集接受的每个字段（command/args/env、带有 `url`/`transport_type`/`headers`/`oauth` 的 `remote`、`tools` 过滤器、`instruction`、`defer` 等）— `type: mcp` 是隐式的。有关所有选项，请参见[工具配置](/ai/docker-agent/configuration/tools/)页面，有关远程设置，请参见[远程 MCP 服务器](/ai/docker-agent/features/remote-mcp/)指南。

## 可重用的工具集（`toolsets:`）

顶级 `toolsets:` 映射定义命名的工具集配置，代理可以通过 `use_toolsets:` 按名称引用。这避免了在多个代理之间重复相同的工具集定义 — 与 MCP 服务器的 `mcps:` 和可重用提示组的 `commands:` / `skills:` 相同的模式。

支持任何工具集类型，包括引用 MCP 或 RAG 定义的类型。在 MCP/RAG 传递之前解析共享工具集，因此它们可以包含 `{type: mcp, ref: <name>}` 引用。

```yaml
toolsets:
  fs:               # 命名的共享工具集
    type: filesystem
  docs:
    type: fetch
    allowed_domains:
      - docker.com

agents:
  root:
    model: openai/gpt-5
    # 按名称引入共享工具集；内联工具集首先出现。
    use_toolsets: [fs, docs]
    toolsets:
      - type: think

  reviewer:
    model: openai/gpt-5
    # 重用相同的文件系统工具集而不复制其定义。
    use_toolsets: [fs]
```

直接在代理上列出的内联 `toolsets:` 条目在排序上优先（它们首先出现），并且始终与引用的条目一起包含。

有关完整示例，请参见 [`examples/shared-toolsets.yaml`](https://github.com/docker/docker-agent/blob/main/examples/shared-toolsets.yaml)。

## 可重用的命令和技能（`commands:` / `skills:`）

顶级 `commands:` 和 `skills:` 部分定义命名的可重用组，代理通过 `use_commands:` / `use_skills:` 按名称引入。这避免了在代理之间重复相同的命令集或技能配置。每个组值使用与代理自己的 `commands` / `skills` 字段完全相同的格式。

在配置加载期间，引用的组被合并到代理中。代理自己的内联 `commands` / `skills` 条目在名称冲突时优先。

```yaml
commands:
  ci:                       # 命名的命令组
    deploy: "部署应用程序"
    test: "运行测试套件"
skills:
  base: [local, git]        # 命名的技能组

agents:
  root:
    model: openai/gpt-5
    use_commands: [ci]        # 重用 "ci" 命令组
    use_skills: [base]        # 重用 "base" 技能组
    commands:
      lint: "运行 linter"  # 内联命令，合并进来（冲突时获胜）
  reviewer:
    model: openai/gpt-5
    use_commands: [ci]        # 相同的组，重用而不重复
```

有关完整示例，请参见 [`examples/shared-commands-skills.yaml`](https://github.com/docker/docker-agent/blob/main/examples/shared-commands-skills.yaml)。

## 自定义提供商部分

定义具有共享默认值的可重用提供商配置。提供商可以包装任何提供商类型 — 不仅仅是与 OpenAI 兼容的端点：

```yaml
providers:
  # 与 OpenAI 兼容的自定义端点
  azure:
    api_type: openai_chatcompletions
    base_url: https://my-resource.openai.azure.com/openai/deployments/gpt-4o
    token_key: AZURE_OPENAI_API_KEY

  # 带有共享模型默认值的 Anthropic
  team_anthropic:
    provider: anthropic
    token_key: TEAM_ANTHROPIC_KEY
    max_tokens: 32768
    thinking_budget: 16384

models:
  azure_gpt:
    provider: azure
    model: gpt-4o

  claude:
    provider: team_anthropic
    model: claude-sonnet-4-5
    # 从提供商继承 max_tokens、thinking_budget

agents:
  root:
    model: claude
```

| 字段                 | 描述                                                                              |
| --------------------- | ---------------------------------------------------------------------------------------- |
| `provider`            | 底层提供商类型：`openai`（默认）、`anthropic`、`google`、`amazon-bedrock` 等 |
| `api_type`            | API 架构：`openai_chatcompletions`（默认）或 `openai_responses`。仅限 OpenAI。        |
| `base_url`            | API 端点的基本 URL。对于与 OpenAI 兼容的提供商是必需的。                  |
| `token_key`           | API 令牌的环境变量名称。                                              |
| `temperature`         | 默认采样温度。                                                             |
| `max_tokens`          | 默认最大响应令牌数。                                                          |
| `thinking_budget`     | 默认推理工作量/预算。                                                          |
| `task_budget`         | 代理任务的默认总令牌预算（Anthropic；目前由 Claude Opus 4.7 遵守）。  |
| `top_p`               | 默认 top-p 采样参数。                                                         |
| `frequency_penalty`   | 默认频率惩罚。                                                                |
| `presence_penalty`    | 默认存在惩罚。                                                                 |
| `parallel_tool_calls` | 默认启用或禁用并行工具调用。如果省略，则使用提供商/API 默认值。              |
| `track_usage`         | 默认跟踪令牌使用情况。                                                             |
| `provider_opts`       | 提供商特定选项。                                                                |

有关更多详细信息，请参见[提供商定义](/ai/docker-agent/providers/custom/)。

## 可重用的 YAML（锚点和别名）

YAML 锚点（`&name`）、别名（`*name`）和合并键（`<<`）是 YAML 规范的一部分，Docker Agent 的配置解析器支持它们。使用它们在同一文件中声明一次值并在其他地方重用，而不是在代理之间复制粘贴相同的块。

这补充了上面的命名重用部分（`mcps:`、`commands:` / `skills:`、`providers:`）。当您想要共享这些部分未涵盖的内容时，请使用锚点，例如指令字符串或代理设置块。

使用锚点和别名按原样重用值：

```yaml
agents:
  root:
    model: anthropic/claude-sonnet-4-5
    description: 协调器。
    instruction: &house_rules |
      你是 Acme 工程团队的一部分。
      引用你查看的文件并保持更改最小。
  reviewer:
    model: anthropic/claude-sonnet-4-5
    description: 审查代码更改。
    instruction: *house_rules        # 相同的指令，声明一次
```

使用合并键（`<<`）组合块，然后覆盖各个字段：

```yaml
agents:
  reviewer: &specialist
    model: anthropic/claude-sonnet-4-5
    description: 审查代码更改。
    instruction: |
      你是一位细致的软件专业人员。
    toolsets:
      - type: filesystem
  documenter:
    <<: *specialist                   # 继承 model、instruction、toolsets
    description: 编写文档。 # 然后覆盖一个字段
```

> [!WARNING]
> **锚点可以存在的位置**
>
> 锚点必须位于已知部分内的真实值上（例如，如上所示的真实代理、模型或 MCP 条目）。将锚点停放在单独的顶级块（例如 `defaults:` 或 `prompts:`）中会失败，因为解析器拒绝未知的顶级键。

> [!WARNING]
> **覆盖合并的键**
>
> 覆盖 `<<` 合并已设置的键仅在 `agents:` 部分有效，如上所示。每个其他部分（`models:`、`mcps:`、`providers:`、`rag:`）都被严格解析，并将覆盖报告为重复键。在那里，仅使用 `<<` 添加新字段，或者当您需要每个条目覆盖时使用上面的命名重用部分。

锚点用于单个文件中的静态重用，而不是动态值或跨文件组合。对于特定于环境的设置，请参见[配置字段中的变量展开](#variable-expansion-in-config-fields)，它在加载时替换 `${env.VAR}`。模板标签（例如 `!include`）不会被执行：标签被忽略，其参数保持为普通字符串，因此不会加载其他文件。不会检测循环别名，因此保持引用无环。

有关完整示例，请参见 [`examples/yaml-anchors.yaml`](https://github.com/docker/docker-agent/blob/main/examples/yaml-anchors.yaml)。
