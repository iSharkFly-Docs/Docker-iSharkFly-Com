---
title: 无界面运行 Agent 和在 CI 中运行
description: 不使用 TUI 运行 Docker Agent：结构化 JSON 输出、事件钩子、沙盒 CI 隔离和 GitHub Actions 示例。
---

# 无界面运行 Agent 和在 CI 中运行

_不使用 TUI 运行 Docker Agent：结构化 JSON 输出、事件钩子、沙盒 CI 隔离和 GitHub Actions 示例。_

## `--exec` 模式基础

`--exec` 在没有交互式 TUI 的情况下运行 Agent：输出发送到 stdout，对话完成后进程退出。这是在脚本、CI 和任何没有终端的上下文中使用的模式。

```bash
# 一次性任务，消息作为参数
$ docker agent run --exec agent.yaml "Summarize the open issues in this repo"

# 通过 stdin 管道传递消息
$ echo "Summarize the open issues in this repo" | docker agent run --exec agent.yaml -

# 多条消息按顺序作为多轮对话处理
$ docker agent run --exec agent.yaml "question 1" "question 2" "question 3"
```

请参阅 [`docker agent run --exec`](/ai/docker-agent/features/cli/#docker-agent-run---exec) 获取完整的标志参考。

## 选择大输入策略

Docker Agent 有几种不相关的机制，用于将大型文档、文件或数据集呈现给 Agent。哪种适合取决于内容是否位于运行 Docker Agent 的机器本地、需要重新访问的频率，以及您是通过 CLI/TUI 还是通过某个 HTTP 服务器驱动 Agent：

| 您有... | 使用... | 备注 |
| --- | --- | --- |
| 磁盘上的文件，用于一个交互轮次 | TUI 中的 `@path` 或 `/attach`（请参阅[文件附件](/ai/docker-agent/features/tui/#file-attachments)），启动时使用 `--attach`（像 `--exec` 一样为交互式 TUI 运行播种），或 `--exec` 下的 `/attach` | 从本地文件系统读取，并在通过本地准入检查后内联到消息中。对于本地（非 `--remote`）运行或 `--remote` 运行的*第一条*消息，这永远不会跨越 Docker Agent 自己的入站 HTTP 边界——但添加到同一远程运行的*后续*消息的本地解析附件确实会跨越它；请参阅下面的远程运行时行。准入检查本身以及拒绝的报告方式因入口点而异；请参阅下面的读取时限制。 |
| 每个 Agent 轮次都应看到的指令/上下文 | Agent 配置中的 `add_prompt_files`，或 CLI 上的 `--prompt-file`（请参阅[提示文件](/ai/docker-agent/configuration/agents/#prompt-files)） | 每轮**完整**从磁盘重新读取并作为指令上下文注入；本地的，不是 HTTP 上传，不受上述附件内联检查的约束——内存和模型的上下文窗口是实际上限。 |
| **本地**无界面运行的一次性文本 | stdin，不带 `--remote`（请参阅上面的 [`--exec` 模式基础](#--exec-模式基础)） | 管道文本直接成为消息；它永远不会跨越 Docker Agent 自己的入站 HTTP 边界，本身没有大小上限，尽管 Docker Agent 仍可能通过 HTTP 将该内容转发给模型/提供商。 |
| 驱动**远程**运行时的一次性文本 | 带有 `docker agent run --remote ... -` 的 stdin | CLI 将该 stdin 文本序列化为原生 API 运行请求，发送到 `--remote` 地址指向的任何 Docker Agent 服务器——`serve api` 进程或另一个运行的 [`--listen`](/ai/docker-agent/features/api-server/#listen) 控制平面，永远不是 `serve chat`，它使用不同的协议——因此它针对该服务器自己的限制进行测量：`serve api` 的可配置 `--max-request-size`，或 `--listen` 控制平面的固定、不可配置的 1 MiB 上限。请参阅下面的 HTTP 正文限制。该*初始*请求仅携带消息文本：转换目前在发送前删除第一条消息的任何本地解析附件（`@path`/`/attach`、`--attach`）。同一远程运行的*后续*消息——在 Agent 仍然忙碌时发送，通过默认转向行为或显式后续（Alt+Enter）——确实将本地解析的附件作为该原生 API 请求的一部分转发，因此它计入相同的限制，可能像任何其他过大请求一样触发 413。客户端 `--prompt-file` 值也**不会**以任何方式转发到远程运行时；Agent 本身配置的提示文件（`add_prompt_files`）仍然解析，但在服务器的文件系统上。 |
| 您将重复查询的文档集合，或太大而无法内联的文档 | [`rag` 工具集](/ai/docker-agent/tools/rag/) | 在后台索引一次；每个查询仅将相关块检索到上下文中，而不是整个集合。 |
| 通过 HTTP 驱动 Docker Agent 的 OpenAI 兼容客户端 | [聊天服务器](/ai/docker-agent/features/chat-server/) | 接受 OpenAI 风格的 `text` 和 [`image_url`](/ai/docker-agent/features/chat-server/#image-inputs) 内容部分。整个请求作为单个 HTTP 正文传输，受该服务器的 `--max-request-size` 限制；数据 URL 的字节计入其中，而远程 `http(s)://` 图像 URL 被传递给提供商而不是由聊天服务器获取，仅当该提供商/模型支持它时才有效。 |
| 驱动 Docker Agent 自己的会话/控制协议的原生集成 | [API 服务器](/ai/docker-agent/features/api-server/) | 通过单个受限 HTTP 正文支持文档化的会话、运行和事件流流程；请参阅下面关于此*不*提供的上传契约的说明。 |
| 驱动已运行交互式会话的监督进程 | 附加运行的 [`--listen`](/ai/docker-agent/features/api-server/#listen) 控制平面 | 暴露与 API 服务器相同的会话/后续/事件流 API，但具有固定的、不可配置的 1 MiB 请求正文上限且没有 `--auth-token`——此表面没有 `--max-request-size` 或 `--auth-token` 标志。仅接受回环 TCP 和本地套接字。如果需要远程访问，身份验证反向代理可以连接到该本地监听器。 |

三个独立的上限适用，触及一个并不说明其他的：

1. **HTTP 正文限制** — 适用于到达 Docker Agent 三个入站 HTTP 表面之一的任何请求：`docker agent serve api`、`docker agent serve chat` 或交互式运行的 [`--listen`](/ai/docker-agent/features/api-server/#listen) 控制平面。`docker agent run --remote ... -` 从 stdin 构建原生运行请求并发送到 `--remote` 地址指向的任何 Docker Agent 服务器——`serve api` 进程或另一个运行的 `--listen` 控制平面，永远不是 `serve chat`，它使用不同的协议——因此它像任何其他请求一样针对该服务器自己的限制进行测量（`serve api` 的可配置 `--max-request-size`，或 `--listen` 控制平面的固定 1 MiB 上限）。请参阅[故障排除：HTTP 413](/ai/docker-agent/guides/troubleshooting/#http-413-request-body-too-large) 了解如何诊断和解决它。本地（非 `--remote`）stdin 和提示文件永远不会跨越此边界；对于远程运行的初始消息，本地解析的 `@path`/`/attach`/`--attach` 附件也不会——但在同一远程运行的后续转向或后续消息中添加的附件会——请参阅上面的远程运行时行。
2. **本地读取时限制，因路径而异** — TUI 和非 TUI（CLI/`--exec`）消息组装不共享一个文本/二进制规则。TUI（`/attach` 和输入的 `@path` 引用）在查看文件类型*之前*对每个文件引用运行一个扁平的大小上限；非 TUI 组装——CLI 的 `--attach` 标志和 `--exec` 自己的 `/attach` 解析——将文本内联到自己的上限，并将支持的二进制文件（图像、PDF）交给具有更高上限的单独路径，因此对 `--attach`/`--exec` 没问题的二进制文件对于 TUI 更扁平、更低的上限可能仍然太大。无论如何，过大的文件被拒绝而不是被静默截断或允许耗尽内存，但是否实际告诉您取决于表面：只有交互式 TUI 的 `/attach` 命令显示可见的错误通知（带有文件选择器回退），而裸露的 `@path` 引用仅在您键入时投机检查——那里的拒绝仅在调试级别记录，引用作为纯文本留在您的消息中，没有屏幕通知。在交互式 TUI 之外，CLI 的 `--attach` 标志和 `--exec` 的 `/attach`（它重用与 `--attach` 相同的非 TUI 组装和拒绝路径，而不是 TUI 的通知流）在正常运行输出中不会打印任何关于拒绝附件的内容——消息只是回退到纯文本，原因仅在启用 `--debug` 时在调试日志中可见。提示文件（`add_prompt_files`/`--prompt-file`）没有等效的保护——它们每轮完整读取，无论大小如何，因此内存和模型的上下文窗口实际上是限制它们的。
3. **模型/提供商上下文和媒体限制** — 即使通过前两层的内容仍然必须适合模型的 token/上下文窗口，二进制附件（图像、PDF、音频、视频）仅在模型声明支持该媒体类型时才有效（请参阅[附件能力覆盖](/ai/docker-agent/configuration/models/#attachment-capability-overrides)）。超出上下文窗口是与上述任一限制分开的失败——请参阅[上下文窗口超出](/ai/docker-agent/guides/troubleshooting/#context-window-exceeded)。

> [!NOTE]
> **没有文件上传端点**
>
> Docker Agent 的三个入站 HTTP 表面——API 服务器、聊天服务器或附加运行的 `--listen` 控制平面——都没有暴露多部分文件上传端点，它们也不会代您获取远程 URL——聊天服务器的 `image_url` 支持仅将远程 URL 传递给提供商（请参阅上表）。内容通过本地方式（`@path`/`/attach`、提示文件、`rag`）或直接嵌入在这些服务器已文档化的 HTTP 消息正文中到达 Agent；它们中的任何一个都没有单独的附件通道。

## 机器的结构化输出

两个独立的东西使 `--exec` 运行的输出易于解析：记录的发出方式，以及模型自己的答案采用的形状。

**`--json`** 将记录本身从人类可读的文本切换为换行分隔的 JSON：每个运行时事件（消息、工具调用、工具结果、错误...）一个 JSON 对象，而不是与工具调用框交织的格式化文本。将其管道到 `jq` 或任何 NDJSON 感知的日志处理器：

```bash
$ docker agent run --exec agent.yaml --json "List the 5 largest files in this repo" | jq -c 'select(.type == "agent_choice")'
```

**`--last`** 跳过记录，仅在所有轮次完成后打印最终 Agent 答案，不包括思考、工具调用/结果或中间响应：

```bash
$ docker agent run --exec --last agent.yaml "Generate a report"
$ docker agent run --exec --last --json agent.yaml "Generate a report" > report.json
```

使用 `--last --json`，结构化 JSON 答案直接作为 JSON 值发出；纯文本答案编码为 JSON 字符串。没有 `--json`，答案作为文本打印。这适用于原生和工具模式结构化输出。失败的运行不打印部分答案。与 `--json` 一样，`--last` 拒绝待处理的工具确认和引出，而不是提示；为工具使用配置无人值守安全策略或权限允许列表。

**`structured_output`** 将*模型自己的响应*约束为您在 Agent 上定义的 JSON schema，独立于 `--json`。当下游代码需要模型的答案具有可预测的形状（发现列表、分类...）而不是自由形式的散文时使用它。请参阅[结构化输出](/ai/docker-agent/configuration/structured-output/)获取完整的字段参考——在 `--exec` 中将其与 `--json` 结合使用，以获得可解析的记录和经过 schema 验证的最终答案。

## 响应事件

`--on-event <type>=<cmd>` 在给定类型的事件触发时运行 shell 命令，事件的 JSON 有效负载管道到命令的 stdin。使用 `*=<cmd>` 匹配每种事件类型。该标志可重复。

> [!WARNING]
> **`--on-event` 在 `--exec` 下不起作用**
>
> 事件钩子安装在交互式 App 的事件总线上。`docker agent run --exec` 运行在该连接发生之前返回，因此 `--on-event` 在那里静默地是 no-op——没有错误，钩子从不运行。在正常交互式运行或 `--lean`（它仍然安装钩子；它只是跳过备用屏幕）中使用 `--on-event`。对于无界面 `--exec` 运行，通过自己解析 `--json` NDJSON 流并在您关心的事件上执行 shell 来获得相同的效果——例如 `stream_stopped`，它在轮次正常结束时触发。

```bash
# 当 Agent 完成一轮时发布 Slack 通知（仅交互式或 --lean）
$ docker agent run agent.yaml --lean --on-event stream_stopped="./notify-slack.sh" "Fix the failing test"

# 将每个事件记录到文件以供以后检查
$ docker agent run agent.yaml --lean --on-event "*=cat >> events.ndjson" "Fix the failing test"

# 无界面等效：捕获 --json NDJSON 流，然后自己响应
$ docker agent run --exec agent.yaml --json "Fix the failing test" | tee events.ndjson
$ jq -e 'select(.type == "stream_stopped")' events.ndjson >/dev/null && ./notify-slack.sh
```

钩子异步运行且永远不会被等待：每个都从运行自己的上下文中分离生成，一旦运行完成进程就退出（`os.Exit`），而不等待或发信号给仍在运行的任何钩子子进程。钩子自己的失败被记录但永远不会使运行失败——并且，独立于此，它在进程退出时的命运是未指定的：它可能作为孤立进程继续运行，或者可能被监督作业的任何东西（CI 运行器拆除其容器、shell 杀死其进程组...）拆除，这取决于您的环境而不是 docker-agent 保证的任何东西。不要依赖 `--on-event` 做任何必须在进程退出前明显完成的事情；让钩子脚本本身分离（例如 `nohup`/`disown`）和/或如果您需要证明它运行了就写自己的完成标记。

## 在 CI 中无人值守运行

交互式地，TUI 在工具调用运行之前提示确认，除非它被 `allow` 权限模式覆盖。在 CI 中没有人来回答该提示，因此无人值守的 `--exec` 运行需要明确的策略来说明什么可以在不询问的情况下运行——否则模型尝试的每个工具调用都会被直接拒绝（没有 stdin 来提示，所以没有权限的 `--exec` 只是代您回答"否"；请参阅上面的 [`--json` 自动拒绝行为](#机器的结构化输出)）。

这里出现两个不同的问题，值得将它们分开：

- **什么被允许在不询问的情况下运行？** — 安全模式（`--safety strict|balanced|restricted|autonomous`，`--yolo` 是 `autonomous` 的旧拼写）和权限允许列表回答这个问题。
- **如果模型运行了它不应该运行的东西会怎样？** — 只有 `--sandbox` 回答这个问题。本节的其余部分解释原因，并将这种区分作为全部要点。

### `--sandbox`：隔离边界

对于不受信任或自主的 Agent——任何在没有人类观察批准的情况下行动的东西——**`--sandbox` 是要达到的隔离边界**，而不是更聪明的允许列表。它在 [`sbx`](/ai/sandboxes/) 管理的 VM 内运行整个 Agent，包括 shell 调用：行为不端或成功提示注入的 Agent 无法触及已挂载工作目录之外的任何东西或到达其他主机/CI 状态，无论它运行什么命令。该 VM 不是一次性或临时的——匹配当前工作区和挂载集的沙盒在后续运行中保留和重用，而不是在会话结束时拆除（请参阅[工作原理](/ai/docker-agent/configuration/sandbox/#how-it-works)）。请参阅[沙盒模式](/ai/docker-agent/configuration/sandbox/)获取完整的标志参考、`sbx` 要求、网络允许列表和工具包暂存行为。

```bash
$ docker agent run --sandbox --exec agent.yaml --json "Fix the failing test"
```

因为爆炸半径由 VM 边界包含，`--sandbox` 也使在 CI 中无人值守操作变得合理——它默认就是这样：除非您已经传递了自己的 `--yolo` 或 `--safety` 标志，`--sandbox` 为它在 VM 内运行的 Agent 进程注入 `--yolo`，所以上面的命令已经在没有确认提示的情况下无人值守运行。显式传递 `--yolo`（`--sandbox --yolo --exec ...`）是等效的，可以使脚本中的意图更清楚，但它是可选的。要即使在沙盒内也保留确认提示，选择更严格的模式（`--sandbox --safety strict`）或使用 `--yolo=false` 选择退出旧默认值——`--sandbox` 仅在两个安全标志都未设置时才填入 `--yolo`。

如果您的 CI 提供商已经在自己的一次性 VM 或容器中运行每个作业——许多托管运行器这样做——并且一旦作业结束运行器上的任何东西都不重要，这可能已经给您自己一个隔离边界。`--sandbox` 仍然独立于 CI 提供商给您相同的保证，一旦 Agent 在持久的自托管运行器、长期容器或您自己的工作站上运行就开始变得重要。

### 纵深防御，而不是边界：权限和 shell 命令匹配

权限允许列表（Agent 上的 `permissions.allow`，或全局的 `settings.permissions.allow`——请参阅[权限](/ai/docker-agent/configuration/permissions/)）和平衡安全模式的 shell 分类器（请参阅[安全模式](/ai/docker-agent/configuration/permissions/#safety-modes)）缩小了什么在不询问的情况下运行。用得好，它们减少了您被提示的频率，并在明显破坏性的调用运行之前捕获它们。它们**不是**安全边界：

- 两者都通过匹配 shell 命令**字符串**（或者，对于 `permissions`，工具的参数）工作。分类器的安全列表拒绝为任何携带 shell 元字符（`;`、`&`、`|`、`<`、`>`、反引号、`$(`、换行符——有空格或没有）的命令担保，所以 `ls && rm -rf ~`、`grep foo|rm -rf /` 和 `grep x > /etc/passwd` 都会落入确认而不是继承安全裁决。但字符串匹配仍然无法推断命令实际上*做*什么——请参阅下一点。
- 一般而言，命令字符串和参数匹配无法推断命令实际上做什么；动态构建的字符串、不寻常的引用形式或包装脚本可以绕过任何固定的模式集。

对于无人值守运行，`restricted` 安全模式将这种立场打包为默认失败关闭：分类器安全的调用运行，每个其他不匹配的调用被**直接拒绝**，而不是落入没有人会回答的确认提示。将其与作用域到作业实际需要的允许列表配对——显式 `allow` 规则仍然胜过模式，所以作业的已知良好命令运行，即使分类器不能为它们担保：

```yaml
# agent.yaml — 允许列表覆盖 restricted 对这些调用的拒绝
permissions:
  allow:
    - "shell:cmd=go test*"
    - "shell:cmd=go build*"
```

```bash
# 安全和允许列表的调用运行；每个其他调用在不提示的情况下被拒绝
$ docker agent run --exec --safety restricted agent.yaml --json "Fix the failing test"
```

像允许列表本身一样，`restricted` 是纵深防御，而不是安全边界：它缩小了什么无人值守运行，但只有 `--sandbox` 包含行为不端的 Agent 可以用允许的调用做什么。

将权限和平衡/受限模式视为减少提示疲劳和捕获明显情况的方式，与最小权限 CI 凭据配对——永远不要将其作为 CI 作业安全无人值守运行的理由。为此，使用 `--sandbox`。

> [!WARNING]
> **没有 `--sandbox` 的 `--yolo` 在没有边界的情况下运行不受信任的无人值守代码**
>
> CI 作业正是失控或被误导的 Agent 在任何人注意到之前造成最大损害的环境——没有人在键盘旁捕获糟糕的 `shell` 调用在它运行之前，并且，如上所述，权限允许列表或 shell 分类器不能被信任捕获所有东西。如果您不能添加 `--sandbox`，优先使用作用域到作业实际需要的权限允许列表的 `--safety restricted` 而不是全面的 `--yolo`，并为 Agent 的工具集的凭据和爆炸半径编制预算，就好像作业本身被入侵一样——请参阅 [`examples/permissions.yaml`](https://github.com/docker/docker-agent/blob/main/examples/permissions.yaml) 获取一个工作的允许/拒绝列表。

> [!NOTE]
> **工作树也不是安全边界**
>
> [`--worktree`](/ai/docker-agent/features/cli/#docker-agent-run) 隔离 Agent 修改的*哪个分支和检出*——它给 Agent 自己的工作目录和分支，这样您的主检出保持不变——但 shell 工具集仍然作为主机上的原生进程运行，工作树与您其他检出的基础对象存储共享仓库。这是检出隔离，不是安全边界。只有 `--sandbox` 提供那个。

## 在 CI 中提供密钥

永远不要将提供商 API 密钥或 MCP 令牌放在 Agent 配置文件中。从 CI 提供商的密钥存储注入它们作为环境变量，或通过 `--env-from-file` 使用在作业启动时具体化的文件。请参阅[管理密钥](/ai/docker-agent/guides/secrets/)获取每种支持的方法，包括 Docker Compose 密钥和 1Password 引用——两者都可以干净地映射到 CI 密钥存储。

## 禁用遥测

Docker Agent 的匿名使用遥测默认启用。在 CI 中您可能希望关闭它：

```bash
$ TELEMETRY_ENABLED=false docker agent run --exec agent.yaml "..."
```

请参阅[遥测](/ai/docker-agent/configuration/telemetry/)了解确切收集了什么（以及没有收集什么）。

## 示例：GitHub Actions

裸露的 OCI 注册表引用（`myorg/coder`）没有您控制的本地配置，因此安全敏感的 CI 作业应该检入一个小的 Agent 配置。此示例针对正在构建的仓库非交互式运行检入的审查 Agent：

```yaml
# .github/agents/review-agent.yaml
agents:
  root:
    model: anthropic/claude-sonnet-4-5
    description: Reviews the changes in a pull request for bugs and security issues
    instruction: Review the changes in this PR for bugs and security issues.
    toolsets:
      - type: shell
```

```yaml
# .github/workflows/agent-review.yml
name: Agent code review
on:
  pull_request:

permissions:
  contents: read

jobs:
  review:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
        with:
          persist-credentials: false

      - name: Install docker-agent
        run: |
          curl -L "https://github.com/docker/docker-agent/releases/latest/download/docker-agent-linux-amd64" -o docker-agent
          chmod +x docker-agent
          sudo mv docker-agent /usr/local/bin/

      - name: Run the review agent
        env:
          ANTHROPIC_API_KEY: ${{ secrets.ANTHROPIC_API_KEY }}
          TELEMETRY_ENABLED: "false"
        run: |
          docker-agent run --exec --yolo .github/agents/review-agent.yaml --json \
            "Review the changes in this PR for bugs and security issues" \
            | tee agent-events.ndjson

      - name: Upload transcript
        if: always()
        uses: actions/upload-artifact@v4
        with:
          name: agent-events
          path: agent-events.ndjson
```

此作业自动批准审查 Agent 进行的每个 shell 调用（`--yolo`），而不是尝试允许列出代码审查可能需要的每个 `git`/`grep`/`cat` 调用——"审查此差异"的读取表面是开放的，固定模式列表正是[前一节](#纵深防御而不是边界权限和-shell-命令匹配)所说的不要依赖的 shell 匹配边界类型。如果您的 CI 环境安装并配置了 `sbx`（GitHub 托管的 `ubuntu-latest` 不会开箱即用地提供它），添加 `--sandbox` 并在该 `--yolo` 周围获得真正的隔离边界：

```bash
$ docker-agent run --sandbox --exec --yolo .github/agents/review-agent.yaml --json "..."
```

没有 `--sandbox`，此工作流的安全性反而依赖于最小权限密钥（仅注入 `ANTHROPIC_API_KEY`——没有仓库写入令牌）、顶级 `permissions: contents: read` 块和检出步骤上的 `persist-credentials: false`（它们一起意味着作业永远不会持有具有写入能力的 `GITHUB_TOKEN`，也永远不会将其持久化到磁盘以供 `git` 获取），以及作业在作业后丢弃的 GitHub 托管的临时运行器上运行。

此示例省略了本指南早期版本中显示的 GitHub MCP 工具集（`docker:github-official`）：该服务器需要此工作流不提供的 `GITHUB_PERSONAL_ACCESS_TOKEN`，并且——因为上面的工具集没有 `name:` 字段——其工具将以其原始 MCP 名称（`get_file_contents`、`search_code`...）暴露，而不是 `github_*` 风格的限定名称，所以针对该前缀编写的权限模式无论如何都不会匹配任何东西。如果您的审查 Agent 需要 GitHub API 访问，使用显式 `name: github` 添加工具集回来，从仓库密钥通过 `env:` 连接 `GITHUB_PERSONAL_ACCESS_TOKEN`，并针对它实际暴露的工具名称编写任何 `permissions` 模式（`github_get_*` 仅在工具集携带该 `name:` 时才有效）。

为您自己的交换模型、工具集和提供商密钥——形状（检出、安装二进制文件、针对检入配置使用 `--json` 运行 `--exec`、上传记录）泛化到任何可以运行 shell 步骤的 CI 提供商。
