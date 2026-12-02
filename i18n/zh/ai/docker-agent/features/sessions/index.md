---
title: 会话
description: Docker Agent 如何存储对话、跨运行恢复它们以及跟踪其令牌成本。
---

# 会话

_Docker Agent 如何存储对话、跨运行恢复它们以及跟踪其令牌成本。_

## 什么是会话

每个 `docker agent run` 创建或恢复一个**会话**：对话的记录，包括每条消息、工具调用、子代理运行和成本。会话使 `/undo`、`/sessions`、`--session <id>` 和成本跟踪成为可能——代理本身在运行之间是无状态的，但会话不是。

会话只有在有内容（添加第一条消息）后才会持久化到磁盘，因此在发送任何内容之前取消的运行永远不会留下空会话。

## 会话存储位置

会话存在于 SQLite 数据库 `session.db` 中，位于[数据目录](/ai/docker-agent/features/cli/#global-flags)下（默认为 `~/.cagent`）：

```bash
$ ls ~/.cagent/session.db
```

使用 `-s`/`--session-db` 覆盖位置，或使用 `--data-dir` 或 `DOCKER_AGENT_DATA_DIR` 覆盖数据目录本身（`--data-dir` 优先）：

```bash
# 使用项目本地会话数据库而不是全局数据库
$ docker agent run agent.yaml --session-db ./sessions.db

# 在自定义数据目录下存储会话和提示历史
$ DOCKER_AGENT_DATA_DIR=/path/to/data docker agent run agent.yaml
```

## 生成的媒体文件

某些模型（例如 Gemini 图像输出模型）可以生成图像作为回复的一部分。Docker Agent 将每个生成的图像作为普通的未跟踪文件保存到会话的工作区中。在文件及其清单条目保存后，它在 `session.db` 中存储一个便携副本。因此，重新打开或移动会话可以呈现原始生成的字节，即使工作区文件已被编辑、移动或删除。如果便携副本写入失败，工作区文件会保留，回合会携带警告。普通的后续回合用元数据占位符替换生成的媒体部分，而不是重新发送字节。用户附件不受影响；明确附加文件或通过工具读取它可以将其内容发送到模型。工作区文件仍然是您的，可以编辑、提交或删除。

现有会话数据库在较新的 Docker Agent 打开它们时会就地升级。数据库现在携带便携的生成媒体字节以及会话记录；旧的二进制文件可能不理解升级后的架构。不要假设被较新版本打开的数据库仍然可被旧版本读取。在引入便携副本之前创建的会话继续通过其清单门控的工作区文件呈现。工作区外文件的历史清单条目被拒绝。未记录的路径永远不会被读取。每次解析都会重新检查当前清单，因此删除会话会撤销其引用，即使工作区来源被缓存。被删除、被符号链接替换、变为无效或无法读取的遗留工作区文件显示为简短的"不可用"注释。清单和包含检查不验证普通文件内容的完整性，这些内容可能已更改。生成媒体存储和解析没有字节上限。删除会话也会删除其存储的生成媒体 blob。有关命名、冲突处理和渲染详情，请参阅[生成媒体](/ai/docker-agent/features/tui/#generated-media)。

## 恢复会话

传递 `--session <id>` 以继续之前的对话而不是开始新的：

```bash
# 通过明确的会话 ID 恢复
$ docker agent run agent.yaml --session 3f9c1e2a-...

# 恢复最近创建的会话
$ docker agent run agent.yaml --session -1

# 恢复在那之前创建的会话
$ docker agent run agent.yaml --session -2
```

`--session` 接受两种引用：

- **相对偏移**（`-1`、`-2`、……）：会话按**创建时间**排序，最新的在前——`-1` 是最近*创建*的会话，`-2` 是在它之前创建的会话，依此类推。这是创建顺序，不是最后使用顺序：使用 `--session <id>` 恢复旧会话不会使其成为新的 `-1`；下一个 `-1` 仍然解析为最近创建的会话。没有匹配会话的相对偏移（例如空数据库中的 `-1`）是错误的。
- **明确的 ID**：如果具有该 ID 的会话已存在，则恢复它。如果它还不存在，docker agent **使用该 ID 创建它**而不是失败。这让主管（例如看板或脚本）可以预先选择会话 ID 并在运行之间重用它——第一次运行创建会话，以后的运行恢复它。

## 只读会话

添加 `--session-read-only` 以打开会话进行查看而不发送新消息——对于查看过去的对话而不意外继续它很有用：

```bash
$ docker agent run agent.yaml --session -1 --session-read-only
```

`--session-read-only` 需要 TUI：它不能与 `--exec` 组合，因为没有 TUI 就没有什么可显示的。

## 在 TUI 中浏览会话

按 `/sessions` 打开会话浏览器：搜索和过滤过去的对话，查看哪些是在当前工作目录（"此工作区"）启动的，哪些是在其他地方（"其他位置"），并用 <kbd>Enter</kbd> 恢复一个。恢复会话会在其原始工作目录中重新打开它。有关会话浏览器和会话标题功能（加星、通过编辑过去的消息分支等）的完整集合，请参阅[终端 UI 文档](/ai/docker-agent/features/tui/#session-management)中的会话管理。

### 标签页

<kbd>Ctrl</kbd>+<kbd>T</kbd> 打开一个新标签页，在当前标签页旁边运行一个额外的代理会话；<kbd>Ctrl</kbd>+<kbd>N</kbd>/<kbd>Ctrl</kbd>+<kbd>P</kbd> 在标签页之间循环，<kbd>Ctrl</kbd>+<kbd>W</kbd> 关闭当前标签页。默认情况下，下次启动 TUI 时不会恢复标签页。在您的用户配置中设置 `restore_tabs: true` 以在下次启动时重新打开相同的标签页（及其会话）：

```yaml
# ~/.config/cagent/config.yaml
settings:
  restore_tabs: true
```

## 会话标题

Docker Agent 使用对代理自己模型的一次性调用，从您的第一条消息自动生成每个会话的简短标题。使用模型定义上的 `title_model` 将该调用指向更小、更便宜的模型：

```yaml
# examples/title_model.yaml
models:
  primary:
    provider: anthropic
    model: claude-sonnet-4-5
    # 使用更便宜的 Haiku 模型而不是 Sonnet 生成会话标题。
    title_model: fast
  fast:
    provider: anthropic
    model: claude-haiku-4-5

agents:
  root:
    model: primary
    description: An assistant that generates session titles with a cheaper model.
    instruction: You are a helpful assistant.
```

省略 `title_model` 时，标题生成重用代理自己的模型。在 TUI 中使用 `/title` 设置或重新生成标题（请参阅[会话标题编辑](/ai/docker-agent/features/tui/#session-title-editing)）——重新生成会发送到目前为止会话中的每条用户消息，而不仅仅是第一条——或从命令行生成一个而根本不启动会话：

```bash
$ docker agent debug title agent.yaml "How do I configure a fallback model?"
```

有关详情，请参阅 [`docker agent debug title`](/ai/docker-agent/features/cli/#docker-agent-debug)。

## 使用和成本跟踪

每个跟踪的模型调用——主要对话回合和压缩调用——更新会话的累积输入/输出令牌计数和成本。随时使用 TUI 中的 `/cost` 检查它们，或者如果您不想将模型的调用计入（例如，免费的本地模型），则使用 `track_usage: false` 按模型禁用跟踪。运行时代表您进行的辅助一次性调用（如自动会话标题生成）直接调用模型，不计入此总数。

默认情况下，成本是从 [models.dev](https://models.dev/) 定价目录计算的。对于目录不知道的自定义端点、私有部署或协商的企业费率，使用模型的 `cost:` 块明确声明定价：

```yaml
# examples/custom-pricing.yaml
models:
  internal-gpt:
    provider: internal-llm
    model: gpt-4o
    cost:
      input: 1.25 # 每 1M 输入令牌 USD
      output: 5.00 # 每 1M 输出令牌 USD
      cache_read: 0.125 # 每 1M 缓存输入令牌 USD
      cache_write: 1.5625 # 每 1M 缓存写入令牌 USD
```

全零的 `cost:` 表意味着"有定价，免费"——与根本没有 `cost:` 的模型不同，后者回退到目录（对于目录不知道的模型计费 $0）。

> [!NOTE]
> **成本永不减少**
>
> 会话的累积成本是在每次*跟踪的*模型调用后更新的运行总计——与上面描述的相同的主要对话回合和压缩调用。压缩对话（使用 `/compact` 手动，或自动——请参阅[代理配置参考](/ai/docker-agent/configuration/agents/)中代理的 `session_compaction`/`compaction_threshold` 字段）重塑发送回模型的消息历史，但永远不会触及此运行总计。辅助一次性调用（如自动会话标题生成）不被跟踪，不反映在此总计中：`/cost` 涵盖会话的跟踪调用花费的所有内容，而不是运行时代表您进行的字面上每个模型调用。

## 恢复到工作树

在 `--worktree` 运行期间创建的会话记住它使用的工作树。使用 `--session` 恢复它会自动重新附加到相同的工作树目录和分支——您不需要再次传递 `--worktree`。有关完整的工作树生命周期，请参阅 CLI 参考中的 [`--worktree`](/ai/docker-agent/features/cli/#docker-agent-run)。
