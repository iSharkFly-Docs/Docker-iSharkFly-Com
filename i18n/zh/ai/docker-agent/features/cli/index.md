---
title: CLI 参考
description: Docker Agent 命令行命令和标志的完整参考。
---

# CLI 参考

_Docker Agent 命令行命令和标志的完整参考。_

> [!TIP]
> **无需配置**
>
> 不带配置参数运行 `docker agent run` 时，会使用当前目录中的 `docker-agent.yaml`、`docker-agent.yml` 或 `docker-agent.hcl`（如果存在）。否则，它使用内置的默认代理，非常适合快速实验。

## 命令

### `docker agent run`

使用代理配置（`.yaml`、`.yml` 或 `.hcl`）启动交互式 TUI。

```bash
$ docker agent run [config] [message...] [flags]
```

| 标志                                    | 描述                                                                                                                               |
| --------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------- |
| `-a, --agent <name>`                    | 从配置中运行特定代理                                                                                                      |
| `--yolo`                                | 自动批准工具调用（除非明确拒绝）。`--safety autonomous` 的遗留别名。                                              |
| `--safety <mode>`                       | 工具批准的安全模式：`strict`（询问所有）、`balanced`（自动批准安全调用）、`restricted`（自动批准安全调用，拒绝其余——无人值守运行的失败关闭）或 `autonomous`（批准所有）。与 `--yolo` 同时给出时优先。没有此标志时，模式回退到别名/用户配置默认值，然后是代理 YAML 的 `agents.<name>.safety` / `runtime.safety`；恢复的会话保持其存储的模式，除非显式传递 `--safety`/`--yolo`。参见[安全模式](/ai/docker-agent/configuration/permissions/#safety-modes)。 |
| `--model <ref>`                         | 覆盖模型。对所有代理使用 `provider/model`，或对特定代理使用 `agent=provider/model`。用逗号分隔多个覆盖。 |
| `--session <id>`                        | 恢复先前的会话。支持相对引用（`-1` = 按创建时间最新，`-2` = 第二新，… — 创建顺序，不是最后使用）。 |
| `-s, --session-db <path>`               | SQLite 会话数据库的路径（默认：`<data-dir>/session.db`，所以是 `~/.cagent/session.db`，除非设置了 `--data-dir`）              |
| `--session-read-only`                   | 以只读模式打开 TUI：显示对话历史但不能向 LLM 发送新消息。不能与 `--exec` 一起使用。 |
| `--prompt-file <path>`                  | 包含文件内容作为额外的系统上下文（可重复）                                                                           |
| `--attach <path>`                       | 将图像文件附加到初始消息                                                                                               |
| `--dry-run`                             | 初始化代理但不执行任何操作（用于验证配置）                                                          |
| `--remote <addr>`                       | 使用给定地址的远程运行时而不是本地运行代理。与 `--sandbox`、`--worktree`、`--worktree-pr`、`--worktree-base`、`--session`、`--session-db`、`--record` 和 `--fake` 互斥。 |
| `--remote-auth-token <token>`           | `--remote` 的 Bearer 令牌。默认为 `DOCKER_AGENT_REMOTE_AUTH_TOKEN`；标志优先。 |
| `--listen <addr>`                       | 通过 HTTP 暴露此运行的控制平面，以便外部进程可以驱动运行中的 TUI。 |
| `--lean`                                | 使用简化的非备用屏幕 TUI。在正常终端缓冲区中内联渲染。 |
| `--app-name <name>`                     | 覆盖 TUI 中显示的应用程序名称标签。                                   |
| `--sidebar`                             | 控制侧边栏可见性。设置为 `--sidebar=false` 隐藏侧边栏。                 |
| `--disable-commands <list>`             | 在 TUI 中隐藏和禁用特定斜杠命令。 |
| `--theme <name>`                        | 按名称预选 TUI 主题，或 `auto` 跟随终端的明暗背景 |
| `--on-event <type>=<cmd>`               | 当给定类型的事件触发时运行 shell 命令。可重复。                                      |
| `--json`                                | 以换行分隔的 JSON 输出结果（与 `--exec` 一起使用）                    |
| `--last`                                | 仅打印所有回合完成后的最终代理答案（需要 `--exec`） |
| `--hide-tool-calls`                     | 在输出中隐藏工具调用                                                                                                             |
| `--hide-tool-results`                   | 在输出中隐藏工具调用结果                                                                                                      |
| `--sandbox`                             | 使用 `sbx` 在沙箱模式下运行代理（参见[沙箱](/ai/docker-agent/configuration/sandbox/)）                                 |
| `--cloud` | 在全新的云沙箱中运行，不上传主机文件/配置/凭据；隐含 `--sandbox`。 |
| `--template <image>`                    | 沙箱的模板镜像                                                      |
| `--no-kit`                              | 禁用[自动套件](/ai/docker-agent/configuration/sandbox/#auto-kit)    |
| `--agent-picker [refs]`                 | 在启动前显示全屏交互式选择器，让您浏览和选择代理。 |
| `-w, --worktree [name]`                 | 在工作目录的全新 git worktree 中运行代理，将其更改与您的检出隔离。 |
| `--worktree-base <ref>`                  | 从 `<ref>` 分支 `--worktree`，而不是当前 `HEAD`。 |
| `--worktree-pr <number\|url>`            | 在检出到现有 GitHub pull request 的 git worktree 中运行代理。 |
| `--working-dir <path>`                  | 设置会话的工作目录 |
| `--env-from-file <path>`                | 从文件加载环境变量（可重复）                                                                                         |
| `--flavor <name>`                       | 启用配置风味。参见[风味](/ai/docker-agent/configuration/flavors/)。 |
| `--code-mode-tools`                     | 提供单个工具通过 JavaScript 调用其他工具                                                |
| `--models-gateway <addr>`               | 通过网关路由模型和评估器流量。 |
| `--hook-pre-tool-use <cmd>`             | 添加工具使用前钩子命令（可重复）。参见[钩子](/ai/docker-agent/configuration/hooks/)。                                  |
| `--hook-post-tool-use <cmd>`            | 添加工具使用后钩子命令（可重复）                                                                                             |
| `--hook-session-start <cmd>`            | 添加会话开始钩子命令（可重复）                                                                                             |
| `--hook-session-end <cmd>`              | 添加会话结束钩子命令（可重复）                                                                                               |
| `--hook-on-user-input <cmd>`            | 添加用户输入钩子命令（可重复）                                                                                            |
| `--hook-stop <cmd>`                     | 添加停止钩子命令，在模型完成响应时触发（可重复）                                                            |
| `--fake <path>`                         | 从 cassette 文件重放 AI 响应（用于测试）。与 `--record` 互斥。                                               |
| `--fake-stream [ms]`                    | 使用 `--fake` 重放时，模拟流式传输并在块之间添加延迟。               |
| `--record [path]`                       | 将 AI API 交互录制到 cassette 文件。 |
| `-d, --debug`                           | 启用调试日志                                                                                                      |
| `--log-file <path>`                     | 自定义调试日志位置                                                                                                 |
| `-o, --otel`                            | 启用 OpenTelemetry 可观测性：追踪、指标和日志。 |

```bash
# 示例
$ docker agent run agent.yaml
$ docker agent run agent.yaml "修复 auth.go 中的 bug"
$ docker agent run agent.yaml -a developer --yolo
$ docker agent run agent.yaml --model anthropic/claude-sonnet-4-5
$ docker agent run agent.yaml --session -1  # 恢复上一个会话
$ docker agent run agent.yaml --prompt-file ./context.md  # 包含文件作为上下文

# 从命令行添加钩子
$ docker agent run agent.yaml --hook-session-start "./scripts/setup-env.sh"

# 排队多个消息（按顺序处理）
$ docker agent run agent.yaml "问题 1" "问题 2" "问题 3"

# 自定义 TUI 显示
$ docker agent run agent.yaml --app-name "我的项目"
$ docker agent run agent.yaml --sidebar=false

# 交互式浏览和选择代理
$ docker agent run --agent-picker
```

> [!TIP]
> **精简内联 TUI**
>
> 传递 `--lean` 获得在终端中内联渲染的轻量级 TUI（无备用屏幕）。

> [!TIP]
> **在 git worktree 中隔离运行**
>
> 当工作目录在 git 仓库内时，`--worktree` 创建一个全新的 [git worktree](https://git-scm.com/docs/git-worktree) 并将会话指向它，这样代理的编辑就会落在单独的分支上，永远不会触碰您的检出。

```bash
# 在具有生成名称的隔离 worktree 中运行
$ docker agent run agent.yaml --worktree
$ docker agent run agent.yaml -w "重构 auth 包"

# 给 worktree（及其分支）一个明确的名称
$ docker agent run agent.yaml --worktree=auth-refactor

# 从另一个引用而不是当前 HEAD 分支 worktree
$ docker agent run agent.yaml --worktree=auth-refactor --worktree-base origin/main

# 检出现有的 GitHub pull request 以继续它（需要 gh）
$ docker agent run agent.yaml --worktree-pr 123
```

### `docker agent run --exec`

以非交互式（无头）模式运行代理。无 TUI — 输出到 stdout。

```bash
$ docker agent run --exec [config] [message...] [flags]
```

```bash
# 一次性任务
$ docker agent run --exec agent.yaml "为 Python Flask 应用创建 Dockerfile"

# 带自动批准
$ docker agent run --exec agent.yaml --yolo "设置 CI/CD 管道"

# 多轮对话
$ docker agent run --exec agent.yaml "问题 1" "问题 2" "问题 3"

# 仅最终答案（无记录）
$ docker agent run --exec --last agent.yaml "总结这个仓库"

# 仅最终答案作为 JSON 值
$ docker agent run --exec --last --json agent.yaml "生成报告"
```

### `docker agent new`

交互式生成新的代理配置文件。

```bash
$ docker agent new [flags]

# 示例
$ docker agent new
$ docker agent new --model openai/gpt-5
```

### `docker agent getting-started`

在聊天 UI 内运行一个简短（约 2 分钟）、可跳过的交互式导览。别名为 `docker agent tour`。

```bash
$ docker agent getting-started
```

### `docker agent models`

列出可与 `--model` 一起使用的模型。默认仅显示您有凭据的提供商的模型。别名：`docker agent models list`、`docker agent models ls`。

```bash
$ docker agent models [flags]
```

| 标志                   | 默认值 | 描述                                                                        |
| ---------------------- | ------- | ---------------------------------------------------------------------------------- |
| `-p, --provider <id>`  | (无)  | 按提供商名称过滤模型（例如 `openai`、`anthropic`、`dmr`、`ollama`、…）。   |
| `--format <fmt>`       | `table` | 输出格式：`table` 或 `json`。                                                  |
| `-a, --all`            | `false` | 包含所有提供商的模型，而不仅仅是您有凭据的。        |

```bash
# 示例
$ docker agent models                                 # 仅您可以使用的提供商
$ docker agent models --all                           # 目录知道的每个提供商
$ docker agent models --provider openai
$ docker agent models --format json | jq
```

### `docker agent toolsets`

列出可在代理配置中使用的内置工具集类型。

```bash
$ docker agent toolsets [flags]
```

| 标志             | 默认值 | 描述                       |
| ---------------- | ------- | --------------------------------- |
| `--format <fmt>` | `table` | 输出格式：`table` 或 `json`。 |

### `docker agent setup`

交互式设置模型。四种路径：

- **内置云提供商**：选择 Docker Agent 已知的提供商并连接它。
- **本地模型**：检查 Docker Model Runner 并拉取模型。无需 API 密钥。
- **自定义 OpenAI 兼容端点**：注册未内置的端点。
- **Claude Code 线束**：通过官方 `claude` CLI 使用 Claude 订阅。

```bash
$ docker agent setup
```

### `docker agent doctor`

诊断模型和凭据设置。报告哪些模型提供商有凭据以及每个凭据来自哪里。

```bash
$ docker agent doctor [agent-file|registry-ref] [flags]
```

| 标志                     | 默认值 | 描述                                                    |
| ------------------------ | ------- | -------------------------------------------------------------- |
| `--json`                 | `false` | 以 JSON 格式输出完整报告（用于脚本）。         |
| `--env-from-file <file>` | (无)  | 还检查由 env 文件提供的变量。                  |
| `--models-gateway <url>` | (无)  | 针对模型网关进行诊断。  |

```bash
# 示例
$ docker agent doctor                        # 凭据、DMR 和自动选择状态
$ docker agent doctor ./agent.yaml           # 还检查该文件的要求
$ docker agent doctor --json | jq .issues
```

### `docker agent serve api`

启动用于程序化访问的 HTTP API 服务器。

```bash
$ docker agent serve api <agent-file>|<agents-dir>|<registry-ref> [flags]
```

| 标志                       | 默认值            | 描述                                                                                                |
| -------------------------- | ------------------ | ---------------------------------------------------------------------------------------------------------- |
| `-l, --listen <addr>`      | `127.0.0.1:8080`   | 监听地址。                                                                                      |
| `--auth-token <token>`     | (无)             | 要求 API 请求带 `Authorization: Bearer <token>`。 |
| `--max-request-size <bytes>` | `1048576` (1 MiB) | 最大请求体大小。                      |
| `-s, --session-db <path>`  | `session.db`       | SQLite 会话数据库的路径。                |
| `--pull-interval <minutes>`| `0`                | 定期重新拉取 OCI/URL 引用并刷新代理定义。          |

所有[运行时配置标志](#运行时配置标志)也被接受。

```bash
# 示例
$ docker agent serve api agent.yaml
$ docker agent serve api agent.yaml --listen :8080 --auth-token "$AGENT_TOKEN"
$ docker agent serve api ./agents/                          # 代理 YAML/HCL 配置目录
```

参见 [API 服务器](/ai/docker-agent/features/api-server/)了解完整的 HTTP API 参考。

### `docker agent serve mcp`

将代理作为 MCP 工具暴露，用于 Claude Desktop、Claude Code 或其他 MCP 客户端。

```bash
$ docker agent serve mcp <config> [flags]
```

| 标志                   | 默认值            | 描述                                                                                       |
| ---------------------- | ------------------ | ------------------------------------------------------------------------------------------------- |
| `-a, --agent <name>`   | (所有代理)       | 要暴露的代理名称。如果省略，配置中的每个代理都作为单独的工具暴露。 |
| `--tool-name <name>`   | (代理名称)       | 覆盖客户端调用的 MCP 工具标识符。           |
| `--http`               | `false`            | 使用流式 HTTP 传输而不是 stdio。                                                    |
| `-l, --listen <addr>`  | `127.0.0.1:8081`   | 监听地址（仅与 `--http` 一起使用）。                                                   |

所有[运行时配置标志](#运行时配置标志)也被接受。

```bash
# 示例
$ docker agent serve mcp agent.yaml                                # stdio 传输
$ docker agent serve mcp agent.yaml --http --listen 127.0.0.1:9090 # 流式 HTTP
```

参见 [MCP 模式](/ai/docker-agent/features/mcp-mode/)了解详细设置。

### `docker agent serve a2a`

启动 A2A（代理到代理）协议服务器。

```bash
$ docker agent serve a2a <config> [flags]
```

| 标志                   | 默认值            | 描述                                                                                |
| ---------------------- | ------------------ | ------------------------------------------------------------------------------------------ |
| `-a, --agent <name>`   | (团队默认)     | 要运行的代理名称。如果未指定，默认为团队的第一个代理。             |
| `-l, --listen <addr>`  | `127.0.0.1:8082`   | 监听地址。                                                                       |
| `--auth-token <token>` | (无)             | 代理卡和调用请求所需的 Bearer 令牌。                              |

所有[运行时配置标志](#运行时配置标志)也被接受。

```bash
# 示例
$ docker agent serve a2a agent.yaml
$ docker agent serve a2a agent.yaml --listen 127.0.0.1:9000
```

### `docker agent serve acp`

通过 stdio 启动 ACP（代理客户端协议）服务器。

```bash
$ docker agent serve acp <config> [flags]
```

| 标志                      | 默认值                     | 描述                                       |
| ------------------------- | --------------------------- | ------------------------------------------------- |
| `-s, --session-db <path>` | `<data-dir>/session.db`     | SQLite 会话数据库的路径。              |

所有[运行时配置标志](#运行时配置标志)也被接受。

```bash
# 示例
$ docker agent serve acp agent.yaml
$ docker agent serve acp ./team.yaml
```

参见 [ACP](/ai/docker-agent/features/acp/) 了解代理客户端协议的详细信息。

### `docker agent serve chat`

启动通过 **OpenAI 兼容聊天补全 API** 暴露代理的 HTTP 服务器。

```bash
$ docker agent serve chat <config> [flags]
```

| 标志                          | 默认值            | 描述                                                                                                       |
| ----------------------------- | ------------------ | ----------------------------------------------------------------------------------------------------------------- |
| `-a, --agent <name>`          | (所有代理)       | 要暴露的代理名称。如果省略，配置中的每个代理都作为单独的模型暴露。                |
| `-l, --listen <addr>`         | `127.0.0.1:8083`   | 监听地址。                                                                                             |
| `--cors-origin <origin>`      | (无)             | 允许的 CORS 来源。空禁用 CORS。                                            |
| `--api-key <token>`           | (无)             | 客户端必须提供的所需 Bearer 令牌。                |

```bash
# 示例
$ docker agent serve chat agent.yaml
$ docker agent serve chat ./team.yaml --agent reviewer
$ docker agent serve chat agent.yaml --api-key-env CHAT_BEARER_TOKEN

# 从任何 OpenAI 兼容客户端驱动它
$ curl http://127.0.0.1:8083/v1/chat/completions \
    -H 'Content-Type: application/json' \
    -d '{"model": "root", "messages": [{"role": "user", "content": "你好"}]}'
```

参见[聊天服务器](/ai/docker-agent/features/chat-server/)了解完整功能参考。

### `docker agent board`

启动用于同时编排多个代理的全屏看板 TUI。

```bash
$ docker agent board
```

不接受参数或标志。需要安装 `tmux` 和 `git`。

参见[看板](/ai/docker-agent/features/board/)了解键绑定、配置和工作流详情。

### `docker agent share push` / `docker agent share pull`

通过 OCI 注册表共享代理。

```bash
# 推送代理
$ docker agent share push ./agent.yaml docker.io/username/my-agent:latest

# 拉取代理
$ docker agent share pull docker.io/username/my-agent:latest

# 强制拉取，覆盖本地副本
$ docker agent share pull docker.io/username/my-agent:latest --force

# 推送时签名，拉取时验证
$ docker agent share push ./agent.yaml docker.io/username/my-agent:latest --key file://~/.ssh/id_ed25519
$ docker agent share pull docker.io/username/my-agent:latest --key file://~/.ssh/id_ed25519.pub
```

参见[代理分发](/ai/docker-agent/concepts/distribution/)了解完整的注册表工作流详情。

### `docker agent sessions diff`

比较两个录制的会话并报告代理行为不同的第一个点。

```bash
$ docker agent sessions diff <session-a> <session-b> [flags]
```

```console
$ docker agent sessions diff -1 -2
比较 a1b2c3d4（7 个回合）与 e5f6a7b8（9 个回合）

❌ 在第 3 回合首次分歧（在 3 个匹配回合之后）。
   a1b2c3d4 调用了：
     read_file({"path":"pkg/cache/cache.go"})
   e5f6a7b8 调用了：
     search_files_content({"query":"persistToDisk","path":"."})
```

### `docker agent eval`

针对录制会话目录运行代理评估。

```bash
$ docker agent eval <agent-file>|<registry-ref> [<eval-dir>|./evals] [flags]
```

| 标志                | 默认值                              | 描述                                                                |
| ------------------- | ------------------------------------ | -------------------------------------------------------------------------- |
| `-c, --concurrency` | CPU 数量                             | 并发评估运行数量                                       |
| `--judge-model`     | 取决于 `--judge-type` | 评判模型      |
| `--output <dir>`    | `<eval-dir>/results`                 | 结果、日志和会话数据库的目录                         |
| `--only <pattern>`  | (全部)                                | 仅运行文件名匹配这些模式的评估（可重复）        |
| `--repeat <n>`      | `1`                                  | 重复每个评估的次数 |
| `--baseline <file>` | (无)                               | 与先前保存的运行 JSON 比较，退化时退出非零 |

所有[运行时配置标志](#运行时配置标志)也被接受。

```bash
# 示例
$ docker agent eval agent.yaml                            # 使用 ./evals
$ docker agent eval agent.yaml ./my-evals                 # 自定义目录
$ docker agent eval agent.yaml -c 8                       # 8 个并发评估
$ docker agent eval agent.yaml --repeat 5                 # 重复每个评估 5 次
```

参见[评估](/ai/docker-agent/features/evaluation/)了解创建评估会话和解释结果的详情。

### `docker agent version`

打印您的 `docker-agent` 安装的版本和提交哈希。

```bash
$ docker agent version
docker agent version v1.54.0
Commit: 1737035c
```

### `docker agent alias`

管理代理别名以便快速访问。

```bash
# 列出别名
$ docker agent alias ls

# 添加别名
$ docker agent alias add pirate /path/to/pirate.yaml
$ docker agent alias add other ociReference

# 添加带运行时选项的别名
$ docker agent alias add yolo-coder myorg/coder --yolo
$ docker agent alias add fast-coder myorg/coder --model openai/gpt-4o-mini
$ docker agent alias add safe-coder myorg/coder --sandbox

# 使用别名
$ docker agent run pirate
$ docker agent run yolo-coder
```

**别名选项：** 别名可以包含使用时自动应用的运行时选项：

- `--yolo` — 运行别名时自动批准工具调用。
- `--safety <mode>` — 运行别名时的默认[安全模式](/ai/docker-agent/configuration/permissions/#safety-modes)。
- `--model <ref>` — 覆盖别名的模型
- `--hide-tool-results` — 运行别名时在 TUI 中隐藏工具调用结果
- `--sandbox` — 始终在 [Docker 沙箱](/ai/docker-agent/configuration/sandbox/)中运行别名

> [!TIP]
> **覆盖别名选项**
>
> 命令行标志覆盖别名选项。例如，`docker agent run yolo-coder --yolo=false` 禁用 yolo 模式，即使别名已启用它。

> [!TIP]
> **设置默认代理**
>
> 创建 `default` 别名以自定义无参数运行 `docker agent` 时启动的内容：
>
> ```console
> $ docker agent alias add default /my/default/agent.yaml
> ```

### `docker agent sandbox`

管理每个 [`--sandbox`](/ai/docker-agent/configuration/sandbox/) 运行共享的设置。

```bash
# 在每个后续 --sandbox 运行中允许主机
$ docker agent sandbox allow api.example.com

# 查看 ~/.config/cagent/config.yaml 中持久化的内容
$ docker agent sandbox list

# 删除不再需要的主机
$ docker agent sandbox deny api.example.com
```

### `docker agent plans`

从主机管理代理协作的计划，无需启动会话。

```bash
$ docker agent plans <subcommand> [flags]
```

| 子命令 | 描述 |
| ---------- | ----------- |
| `list` | 列出计划及其范围、名称、状态、版本、更新时间和标题。 |
| `get <name>` | 打印计划。 |
| `create <name> --file <path>` | 使用 `--file` 中的内容创建新计划。 |
| `update <name> --file <path>` | 替换现有计划的内容。 |
| `status <name> <status>` | 设置计划的自由格式状态而不触碰其正文。 |
| `export <name> --output <path>` | 将计划内容按字节精确写入文件。 |
| `delete <name>` | 删除计划。 |

**并发保护：** 每个变更（`update`、`status`、`delete`）需要两个互斥标志之一：

- `--expected-version <n>` — 您上次读取的版本。
- `--force` — 故意不带乐观锁保护写入。

```bash
# 示例
$ docker agent plans list
$ docker agent plans list --json | jq '.plans[].name'
$ docker agent plans create release --file ./plan.md --title "发布计划" --status draft
$ docker agent plans get release > plan.md
$ docker agent plans update release --file ./plan.md --expected-version 1
$ docker agent plans status release done --expected-version 2
$ docker agent plans delete release --expected-version 3
```

### `docker agent debug`

用于检查代理配置如何解析和生成诊断输出的故障排除子命令。

```bash
$ docker agent debug <subcommand> [flags]
```

| 子命令 | 描述 |
| ---------- | ----------- |
| `config <agent-file> [flavor...]` | 打印代理配置的完全解析、规范形式。 |
| `toolsets <agent-file>` | 列出配置中每个代理暴露的每个工具集及每个工具的名称和描述。 |
| `tool <agent-file> <tool-name> [parameters-json]` | 直接使用 JSON 对象调用工具，无需 LLM 回合。 |
| `skills <agent-file>` | 列出为每个代理发现的技能。 |
| `title <agent-file> <question>` | 使用与 TUI 相同的标题生成路径为 `<question>` 生成会话标题。 |
| `auth` | 打印使用中令牌的解析 Docker 身份验证信息。 |
| `oauth list` | 列出存储的 MCP OAuth 令牌。 |
| `oauth remove <resource-url>` | 删除存储的 MCP OAuth 令牌。 |
| `oauth login <agent-file> <mcp-name>` | 为配置中声明的远程 MCP 服务器执行交互式 OAuth 登录。 |

```bash
# 示例
$ docker agent debug config agent.yaml
$ docker agent debug toolsets agent.yaml
$ docker agent debug tool agent.yaml read_file '{"path":"README.md"}'
$ docker agent debug skills agent.yaml
$ docker agent debug title agent.yaml "如何配置回退模型？"
$ docker agent debug auth --json
$ docker agent debug oauth list
```

> [!WARNING]
> **`debug tool` 执行真实的工具调用**
>
> 调用可以修改文件、运行命令或联系外部服务。

> [!WARNING]
> **`debug auth --json` 打印完整的 bearer 令牌**
>
> 永远不要将 `debug auth --json` 输出粘贴到日志、问题跟踪器或错误报告中。

### `docker-agent completion`

为独立的 `docker-agent` 二进制文件生成 shell 补全脚本。

```bash
$ docker-agent completion <bash|zsh|fish|powershell>

# 示例
# Bash：为当前会话加载
$ source <(docker-agent completion bash)

# Zsh：永久安装
$ docker-agent completion zsh > "${fpath[1]}/_docker-agent"
```

### 自更新

从独立 GitHub 发布二进制文件安装时，Docker Agent 可以选择自行更新。默认禁用；设置 `DOCKER_AGENT_AUTO_UPDATE` 为真值启用：

```bash
$ DOCKER_AGENT_AUTO_UPDATE=1 docker agent run
```

参见[可选自更新](/ai/docker-agent/getting-started/installation/#optional-self-updates)了解完整演练。

## 全局标志

这些标志在每个 `docker agent` 命令上都可用：

| 标志                      | 描述                                                                            |
| ------------------------- | -------------------------------------------------------------------------------------- |
| `-d, --debug`             | 启用调试日志（默认位置：`~/.cagent/cagent.debug.log`）                  |
| `--log-file <path>`       | 自定义调试日志位置（仅与 `--debug` 一起使用）                                   |
| `-o, --otel`              | 启用 OpenTelemetry 可观测性。 |
| `--cache-dir <path>`      | 覆盖缓存目录             |
| `--config-dir <path>`     | 覆盖配置目录。 |
| `--data-dir <path>`       | 覆盖数据目录。            |
| `--help`                  | 显示任何命令的帮助                                                              |

## 运行时配置标志

这些标志被加载代理的每个命令接受（`run`、`run --exec`、`new`、`eval`、`serve api`、`serve mcp`、`serve a2a`、`serve acp`、`serve chat`）。

| 标志                            | 描述                                                                                                              |
| ------------------------------- | ------------------------------------------------------------------------------------------------------------------------ |
| `--working-dir <path>`          | 设置会话的工作目录。 |
| `--env-from-file <path>`        | 从文件加载环境变量（可重复）。                                                                       |
| `--flavor <name>`               | 启用配置风味。参见[风味](/ai/docker-agent/configuration/flavors/)。 |
| `--code-mode-tools`             | 提供单个工具通过 JavaScript 调用其他工具。                              |
| `--models-gateway <addr>`       | 通过网关路由模型和评估器流量。      |
| `--hook-pre-tool-use <cmd>`     | 添加工具使用前钩子命令（可重复）。参见[钩子](/ai/docker-agent/configuration/hooks/)。                 |
| `--hook-post-tool-use <cmd>`    | 添加工具使用后钩子命令（可重复）。                                                                           |
| `--hook-session-start <cmd>`    | 添加会话开始钩子命令（可重复）。                                                                           |
| `--hook-session-end <cmd>`      | 添加会话结束钩子命令（可重复）。                                                                             |
| `--hook-on-user-input <cmd>`    | 添加用户输入钩子命令（可重复）。                                                                          |
| `--hook-stop <cmd>`             | 添加停止钩子命令，在模型完成响应时触发（可重复）。                                          |

## 代理引用

接受配置的命令支持多种引用类型：

| 类型          | 示例                                     |
| ------------- | ------------------------------------------- |
| 本地文件    | `./agent.yaml`                              |
| OCI 注册表  | `docker.io/username/agent:latest`           |
| Hub 简写 | `myorg/agent:tag`                           |
| 别名         | `pirate`（在 `docker agent alias add` 之后）   |
| 默认       | (无参数) — 使用项目配置或内置默认代理 |

> [!NOTE]
> **调试**
>
> 有问题？参见[故障排除](/ai/docker-agent/guides/troubleshooting/)了解调试模式、日志分析和常见解决方案。
