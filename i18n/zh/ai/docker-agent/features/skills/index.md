---
title: 技能
description: 技能提供专门的指令，代理可以在任务匹配技能描述时按需加载。
---

# 技能

_技能提供专门的指令，代理可以在任务匹配技能描述时按需加载。_

## 技能如何工作

1. Docker Agent 扫描标准目录中的 `SKILL.md` 文件
2. 技能元数据（名称、描述）被注入到代理的系统提示中
3. 当用户请求匹配技能时，代理读取完整的指令
4. 代理按照技能的详细指令完成任务

## 启用技能

```yaml
agents:
  root:
    model: openai/gpt-4o
    instruction: You are a helpful assistant.
    skills: true
```

> [!TIP]
> 技能非常适合编码跨项目适用的团队特定工作流（PR 审查、部署、编码标准）。

## 过滤技能

`skills` 字段也接受列表，让您可以将代理限制为特定的技能子集，而不是暴露每个发现的技能。列表项自动分类：

- `"local"` 或任何 `http://` / `https://` URL → 要加载技能的**来源**
- 任何其他字符串 → 要包含的技能**名称**

当只给出名称时，默认使用本地来源。

```yaml
agents:
  # 加载每个发现的本地技能（与 `skills: true` 相同）。
  full:
    skills: true

  # 加载本地技能，但只暴露 "commit" 和 "poem"。
  scoped:
    skills:
      - commit
      - poem

  # 将明确的来源与名称过滤器结合。
  remote_filtered:
    skills:
      - https://skills.example.com
      - commit

  # 完全禁用技能。
  none:
    skills: false
```

不匹配任何发现技能的名称在启动时记录为警告，但在其他方面被忽略。

## GitHub 技能来源

直接从公共 GitHub 仓库加载技能，无需安装 Git 或外部技能 CLI：

```yaml
agents:
  root:
    model: openai/gpt-4o-mini
    skills:
      - local
      - https://github.com/docker/skills
    toolsets:
      - type: filesystem
      - type: shell
```

仓库 URL 使用默认分支。要选择分支、标签、提交 SHA 或子目录，请使用 GitHub 树 URL 或查询参数：

```yaml
skills:
  - https://github.com/docker/skills/tree/main/skills
  # 替代示例（使用一个来源，不是全部）：
  # - https://github.com/docker/skills?ref=v0.3.0
  # - https://github.com/docker/skills?ref=<full-40-character-commit-sha>
  # - https://github.com/owner/repo?ref=feature%2Fskills&path=skills
```

树 URL 将 `/tree/` 后的第一段视为修订版，其余部分视为目录。对于包含 `/` 的分支或标签名称，使用 `?ref=...&path=...`，或将斜杠 URL 编码为 `%2F`。短提交哈希通过 API 解析；使用完整的 40 字符 SHA 进行不可变固定。

没有选定目录时，发现检查 `skills/**/SKILL.md`，然后是 `.agents/skills/**/SKILL.md`，然后是根 `SKILL.md`，使用包含技能的第一个布局。明确的目录被递归搜索而不回退。完整的技能目录（包括支持文件）被缓存。

### 身份验证和缓存

只支持 **github.com 上的公共仓库**。可选的 `GITHUB_TOKEN` 来自配置的环境提供商，包括 OS 环境变量、env 文件和秘密。它提高 GitHub API 速率限制；它不是必需的或提示的，也不启用私有仓库。令牌只发送到 `api.github.com`，从不发送到存档主机。

默认分支、命名分支和标签被解析为提交 SHA 并缓存**五分钟**。下载的快照是不可变的，按仓库、SHA 和目录缓存。热加载不发出网络请求；五分钟后重新检查可变修订版。完整 SHA 来源一旦缓存就不需要进一步的网络请求。所有文件来自同一个提交。

存档从 `codeload.github.com` 获取。下载限制为压缩后 32 MiB、展开后 128 MiB 和 4,096 个选定文件，每个技能文件限制为 1 MiB，选定内容总计 32 MiB。失败的下载永远不会发布部分快照；来源失败显示为加载时警告。过期的可变修订版在网络错误时不会被静默重用。

### 信任和沙箱行为

缓存的 GitHub 技能保持**远程**：嵌入的 `` !`command` `` 表达式不会展开。远程前置事项 `model` 和 `toolsets` 覆盖被忽略。Fork 技能继承父级的模型和工具，`allowed-tools` 能够限制继承的工具。选定技能目录内的符号链接和其他非常规条目被拒绝；Git 子模块不会被获取。

在沙箱模式下，GitHub 来源在 VM 内部获取，而不是作为本地技能暂存。允许网络访问 `api.github.com` 和 `codeload.github.com`，并通过沙箱的环境提供商使任何可选令牌可用。

请参阅 [`examples/skills_github.yaml`](https://github.com/docker/docker-agent/blob/main/examples/skills_github.yaml) 了解完整配置。

## 内联技能

除了（或与）从文件和 URL 加载技能外，您还可以直接在代理配置中定义技能。内联技能是 `skills` 列表中的映射项，可以与上面的字符串项自由混合：

```yaml
agents:
  root:
    model: openai/gpt-4o
    instruction: You are a helpful assistant.
    skills:
      - name: changelog
        description: Write a concise changelog entry from a diff or description.
        instructions: |
          Produce a single changelog entry in Keep a Changelog style.
          Pick the right category (Added, Changed, Fixed, Removed) and write
          one imperative sentence summarising the user-visible change.

      # fork 模式内联技能在隔离的子代理中运行。
      - name: triage
        description: Triage a bug report in an isolated context.
        context: fork
        instructions: |
          Restate the problem, list likely root causes most-probable-first,
          and propose the smallest reproduction and next concrete action.

      # 内联技能可以与来源和名称过滤器自由混合。
      - local
    toolsets:
      - type: filesystem
```

内联技能在配置本身中携带其主体，因此它们不需要 `SKILL.md` 文件，也不需要文件系统来源。它们**始终暴露**——名称过滤器只适用于基于文件和 URL 的技能。内联技能也**优先于**同名的发现技能：配置是明确的，而本地技能是从[搜索路径](#搜索路径)中碰巧存在的内容获取的。被遮蔽的技能被丢弃，启动时记录警告。因为内联技能在代理 YAML 内部传播，它们也可以在 `--sandbox` 模式下工作，无需任何 kit 暂存，并且可以通过 `share push` 与代理一起共享。

### 内联技能字段

| 字段            | 必需 | 描述                                                                     |
| --------------- | ---- | ------------------------------------------------------------------------ |
| `name`          | 是   | 由 `read_skill` / `run_skill` 和 `/<name>` 命令使用的技能标识符。不能包含空格 |
| `description`   | 是   | 显示给代理用于技能匹配的简短描述                                         |
| `instructions`  | 是   | 技能主体（`SKILL.md` 在其前置事项下面包含的内容）                         |
| `context`       | 否   | 设置为 `fork` 以作为隔离的子代理运行技能                                  |
| `model`         | 否   | 覆盖运行 fork 模式技能时使用的模型                                        |
| `allowed_tools` | 否   | 对于 fork 模式技能，将子会话限制为名称与条目匹配的父工具（glob 或精确）。请参阅[限定 fork 技能的工具范围](#限定-fork-技能的工具范围)。 |
| `toolsets`      | 否   | 对于 fork 模式技能，要在子会话中暴露的顶级 [`toolsets`](/ai/docker-agent/configuration/overview/#reusable-toolsets-toolsets) 名称，在继承的工具之上。 |

> [!NOTE]
> **内联与基于文件的技能**
>
> 内联技能支持适合 YAML 的 SKILL.md 格式子集。它们不能捆绑支持文件（没有 `read_skill_file`），因此对于需要捆绑资源的技能，请改用 `SKILL.md` 目录。它们确实支持[嵌入命令](#嵌入命令)。

## SKILL.md 格式

<!-- yaml-lint:skip -->
```yaml
---
name: create-dockerfile
description: Create optimized Dockerfiles for applications
license: Apache-2.0
metadata:
  author: my-org
  version: "1.0"
---

# Creating Dockerfiles

When asked to create a Dockerfile:

1. Analyze the application type and language
2. Use multi-stage builds for compiled languages
3. Minimize image size by using slim base images
4. Follow security best practices (non-root user, etc.)
```

### 前置事项字段

| 字段             | 必需 | 描述                                                                     |
| ---------------- | ---- | ------------------------------------------------------------------------ |
| `name`           | 是   | 唯一技能标识符                                                           |
| `description`    | 是   | 显示给代理用于技能匹配的简短描述                                         |
| `context`        | 否   | 设置为 `fork` 以作为隔离的子代理运行技能（见下文）                        |
| `model`          | 否   | 覆盖作为子代理运行技能时使用的模型（仅 fork）                             |
| `allowed-tools`  | 否   | 对于 fork 模式技能，将子会话限制为名称与条目匹配的父工具（YAML 列表或逗号分隔字符串）。请参阅[限定 fork 技能的工具范围](#限定-fork-技能的工具范围)。 |
| `toolsets`       | 否   | 对于 fork 模式技能，要在子会话中暴露的顶级 [`toolsets`](/ai/docker-agent/configuration/overview/#reusable-toolsets-toolsets) 名称（YAML 列表或逗号分隔字符串）。 |
| `license`        | 否   | 许可证标识符（例如 `Apache-2.0`）                                         |
| `compatibility`  | 否   | 自由文本兼容性说明                                                       |
| `metadata`       | 否   | 任意键值对（例如 `author`、`version`）                                    |

### 嵌入命令

本地技能——无论是从 `SKILL.md` 文件加载还是在代理配置中[内联定义](#内联技能)——可以使用 `` !`command` `` 语法将命令的输出注入其主体：

```markdown
Current branch: !`git branch --show-current`
```

这些命令在您的机器上运行，因此代理通过 `read_skill` 或 `run_skill` 加载的命令作为 `shell` 工具调用发出，并在运行之前经过正常的批准策略——分类、权限规则和安全模式。实际上，这意味着确认提示，除非策略已经允许该命令（`allow` 规则、自主模式或平衡模式下的只读命令）。拒绝命令会在其位置留下错误注释；技能的其余部分仍然加载。

对于远程技能（其主体是从第三方通过网络获取的），完全跳过扩展。当技能直接用 `/<name>` 调用时也会跳过：输入解析没有父工具调用来拥有批准提示，因此命令被报告为跳过而不是不经宣布地运行。

> [!WARNING]
> 内联技能的命令来自代理配置本身，因此您没有编写的代理 YAML——例如用 `docker-agent run myorg/agent:tag` 从注册表拉取的——可以携带它们。该配置还选择代理的指令、工具集和 `permissions` 规则，因此将第三方代理配置视为您对待任何其他不受信任代码的方式，在运行之前阅读它。

## 支持文件

技能可以在其目录中捆绑引用、脚本和其他资源。`read_skill_file` 工具使用相对于该技能目录的路径按需读取这些内容。绝对路径和包含 `..` 的路径被拒绝。指向技能目录内文件或目录的相对符号链接是允许的；逃逸的符号链接和所有绝对符号链接（即使指向内部目标）都被拒绝。此边界适用于支持文件读取，而不是任意文件系统工具或命令。

## 作为子代理运行技能

默认情况下，当代理调用技能时，它会将指令内联读取到自己的对话中。对于复杂的多步骤技能，这可能消耗代理上下文窗口的大部分，并用中间工具调用污染父对话。

在 SKILL.md 前置事项中添加 `context: fork` 告诉代理改为在**隔离的子代理**中运行技能：

<!-- yaml-lint:skip -->
```yaml
---
name: bump-go-dependencies
description: Update Go module dependencies one by one
context: fork
---

# Bump Dependencies

1. List outdated deps
2. Update each one, run tests, commit or revert
3. Produce a summary table
```

当代理遇到与 `context: fork` 技能匹配的任务时，它使用 `run_skill` 工具而不是 `read_skill`。这：

- **生成一个子会话**，技能内容作为系统提示，调用者的任务作为用户消息
- **隔离上下文窗口** — 子代理有自己的对话历史，因此冗长的工具调用链不会消耗父级的令牌预算
- **折叠结果** — 只有子代理的最终答案作为工具结果返回给父级
- **继承父级的模型和工具** — 子代理可以使用父代理可用的所有工具（使用 `allowed_tools` / `toolsets` 限定范围，请参阅[限定 fork 技能的工具范围](#限定-fork-技能的工具范围)）

> [!TIP]
> **何时使用 context: fork**
>
> 对于涉及许多步骤、大量工具使用或不应该使主对话混乱的技能，使用 `context: fork`——例如依赖项升级、大型重构或代码生成管道。

### 覆盖 fork 技能的模型

Fork 技能可以在其前置事项中声明 `model` 字段，以在子会话期间使用与父代理不同的模型。当技能最好由更快、更便宜或更专业的模型处理时，这很有用——例如，用于重构的强大推理模型，或用于常规记账工作的快速模型。覆盖仅在技能运行时适用；父代理保留自己的模型。

`model` 值接受来自代理配置的命名模型或内联 `provider/model` 引用（以及与代理配置其余部分相同的逗号分隔合金语法）：

<!-- yaml-lint:skip -->
```yaml
---
name: bump-go-dependencies
description: Update Go module dependencies one by one
context: fork
model: openai/gpt-4o-mini
---

# Bump Dependencies

1. ...
```

如果模型引用无法解析（未知名称、缺少凭据、运行时未配置为模型切换等），技能回退到代理当前活动的模型（其配置的默认值，或用户先前通过模型选择器设置的任何覆盖），并记录警告。

当技能完成时，代理先前的模型被恢复——但前提是在此期间没有其他人更改模型。如果用户在 fork 技能运行时通过 TUI 模型选择器切换模型，他们的选择被保留（延迟恢复变为空操作）。

### 限定 fork 技能的工具范围

默认情况下，fork 技能继承父代理的整个工具集。两个可选字段让您可以限定子会话可以使用的内容。两者**仅适用于 fork 模式技能**，无论技能是内联的还是从 `SKILL.md` 文件加载的，工作方式相同。

`allowed_tools`（前置事项：`allowed-tools`）是继承工具上的**允许列表**：只有名称与条目匹配的工具被保留，其他所有内容对子会话隐藏。条目支持 glob 模式（例如 `read_*`），否则精确匹配。这是 Claude-Code 兼容的 `allowed-tools` 字段，现在对 fork 技能强制执行而不仅仅是记录。

`toolsets` 通过名称引用可重用的[顶级工具集](/ai/docker-agent/configuration/overview/#reusable-toolsets-toolsets)。引用的工具集在继承的工具**之上**暴露在子会话中，它们绕过 `allowed_tools` 过滤器（技能明确要求它们）。

```yaml
toolsets:
  web:
    type: fetch

agents:
  root:
    model: openai/gpt-4o
    instruction: You are a helpful assistant.
    toolsets:
      - type: filesystem
      - type: shell
    skills:
      # 继承父工具但在运行时限制为只读文件系统
      # 访问——shell 和写入工具被隐藏。
      - name: audit
        description: Review the repository layout without modifying anything.
        context: fork
        allowed_tools:
          - read_file
          - list_directory
          - directory_tree
        instructions: Inspect the repository structure and summarise it.

      # 在父工具之上引入顶级 `web` 工具集。
      - name: research
        description: Research a topic using web fetches in an isolated context.
        context: fork
        toolsets:
          - web
        instructions: Research the requested topic and summarise with links.
```

`SKILL.md` 文件中的等效项使用前置事项列表：

<!-- yaml-lint:skip -->
```yaml
---
name: research
description: Research a topic using web fetches
context: fork
allowed-tools:
  - fetch
toolsets:
  - web
---
```

> [!NOTE]
> **仅 fork**
>
> 当设置在非 fork 技能上时，配置验证会拒绝这两个字段，不解析为顶级工具集的 `toolsets` 条目是加载时错误。

## 搜索路径

技能从以下位置发现（后者覆盖前者）：

### 全局

| 路径                | 搜索类型                           |
| ------------------- | ---------------------------------- |
| `~/.codex/skills/`  | 递归（搜索所有子目录）             |
| `~/.claude/skills/` | 扁平（仅直接子目录）               |
| `~/.agents/skills/` | 递归（搜索所有子目录）             |

### 项目（从 git 根目录到当前目录）

| 路径              | 搜索类型                                        |
| ----------------- | ----------------------------------------------- |
| `.claude/skills/` | 扁平（仅 cwd）                                  |
| `.github/skills/` | 扁平（从 git 根目录到 cwd 的每个目录）          |
| `.agents/skills/` | 扁平（从 git 根目录到 cwd 的每个目录）          |

## 调用技能

技能可以通过多种方式调用：

- **自动：** 代理检测到您的请求何时匹配技能的描述并自动加载它
- **明确：** 在您的提示中引用技能名称："使用 create-dockerfile 技能来..."
- **斜杠命令：** 使用 `/{skill-name}` 直接调用技能

```bash
# 在 TUI 中，直接调用技能：
/create-dockerfile

# 或在您的消息中提及它：
"Create a dockerfile for my Python app (use the create-dockerfile skill)"
```

## 优先级

当多个技能共享相同名称时：

1. 全局技能首先加载
2. 项目技能随后加载，从 git 根目录向当前目录
3. 更接近当前目录的技能覆盖更远的
4. 在同一目录级别，`.agents/skills/` 覆盖 `.github/skills/`
5. [内联技能](#内联技能)覆盖任何同名的发现技能

## 沙箱模式中的技能

当您使用 [`--sandbox`](/ai/docker-agent/configuration/sandbox/) 运行代理时，沙箱 VM 有自己的文件系统，无法访问主机的技能目录。Docker Agent 通过 [auto-kit](/ai/docker-agent/configuration/sandbox/#auto-kit) 透明地处理这一点：每个发现的本地技能都暂存到主机上的每代理 kit 中，经过尽力而为的秘密编辑（请参阅 [auto-kit](/ai/docker-agent/configuration/sandbox/#secret-redaction) 文档），并以只读方式绑定挂载到沙箱中，因此代理在 VM 内部看到与主机上相同的技能。无需配置——只有在您明确想要在没有任何主机技能的情况下运行沙箱时才使用 `--no-kit`。

## 创建技能

```bash
# 创建技能目录
$ mkdir -p ~/.agents/skills/create-dockerfile

# 编写 SKILL.md 文件
$ cat > ~/.agents/skills/create-dockerfile/SKILL.md << 'EOF'
---
name: create-dockerfile
description: Create optimized Dockerfiles for applications
---

# Creating Dockerfiles

When asked to create a Dockerfile:

1. Analyze the application type and language
2. Use multi-stage builds for compiled languages
3. Use slim base images to minimize size
4. Run as non-root user for security
EOF
```

技能将自动对任何启用技能的代理可用（`skills: true`，或针对其名称的列表——请参阅[过滤技能](#过滤技能)）。

> [!NOTE]
> **另请参阅**
>
> 技能在[代理配置](/ai/docker-agent/configuration/agents/)中使用 `skills` 属性（布尔值或列表）启用。有关基于工具的功能，请参阅[工具](/ai/docker-agent/concepts/tools/)。
>
> 示例配置：[`examples/skills_inline.yaml`](https://github.com/docker/docker-agent/blob/main/examples/skills_inline.yaml)（内联技能定义）、[`examples/skills_fork_toolsets.yaml`](https://github.com/docker/docker-agent/blob/main/examples/skills_fork_toolsets.yaml)（限定 fork 技能的工具范围）、[`examples/skills_filter.yaml`](https://github.com/docker/docker-agent/blob/main/examples/skills_filter.yaml)（过滤加载的技能）。

### 筛选技能内容

配置 [`skill_content_guard`](/ai/docker-agent/configuration/hooks/#skill-content-guard) 以在命令扩展或传递之前拒绝不安全的技能文本，包括分叉技能、斜杠命令和支持文件读取。模型评判者使用内置的 `guard_decision` 架构；失败在每种安全模式下都拒绝加载。这检查技能加载器读取，而不是任意文件系统访问或技能元数据，也不替代工具权限或沙箱。

分叉技能内部的交接保持在该分叉内：明确的 `handoff` 和配置的 `force_handoff` 可以选择另一个代理而不更改父对话的活动代理。后台会话保持硬固定并拒绝明确的交接。
