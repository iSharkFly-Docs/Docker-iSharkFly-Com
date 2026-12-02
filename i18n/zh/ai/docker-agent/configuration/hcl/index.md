---
title: HCL 配置
description: 使用 HCL 而不是 YAML 编写 Docker Agent 配置，使用标记块、heredoc 和相同的底层架构。
---

# HCL 配置

_使用 HCL 而不是 YAML 编写 Docker Agent 配置。它映射到相同的 Docker Agent 架构和验证规则。_

`docker-agent` 在支持 `.yaml` 或 `.yml` 文件的任何地方都支持 `.hcl` 配置文件。如果您更喜欢标记块、更少的标点符号和用于长提示的 heredoc，HCL 会很有用。

> [!TIP]
> **相同的配置模型，不同的语法**
>
> YAML 和 HCL 只是相同 Docker Agent 配置模型的两种语法。Docker Agent 在内部将 HCL 转换为等效的 YAML 结构，然后运行正常的架构验证和加载管道。

## 最小示例

```hcl
#!/usr/bin/env docker agent run

agent "root" {
  model       = "openai/gpt-5"
  description = "一个有帮助的助手"
  instruction = <<-EOT
  你是一个有帮助的助手。
  EOT

  toolset "think" {}
}
```

像 YAML 配置一样运行它：

```bash
$ docker agent run agent.hcl
$ docker agent run --exec agent.hcl "总结这个仓库"
$ docker agent serve api ./agents/   # 目录可以混合 .yaml、.yml 和 .hcl 文件
```

> [!TIP]
> **另请参阅**
>
> HCL 改变了语法，而不是字段的含义。有关每个字段的作用，请参阅 [代理配置](/ai/docker-agent/configuration/agents/)、[模型配置](/ai/docker-agent/configuration/models/) 和 [工具配置](/ai/docker-agent/configuration/tools/)。

## YAML 与 HCL

这两个配置是等效的：

```yaml
models:
  claude:
    provider: anthropic
    model: claude-sonnet-4-5

agents:
  root:
    model: claude
    description: 编码助手
    instruction: 你帮助进行软件开发。
    toolsets:
      - type: filesystem
      - type: shell
```

```hcl
model "claude" {
  provider = "anthropic"
  model    = "claude-sonnet-4-5"
}

agent "root" {
  model       = "claude"
  description = "编码助手"
  instruction = "你帮助进行软件开发。"

  toolset "filesystem" {}
  toolset "shell" {}
}
```

## 核心约定

HCL 遵循一些简单的映射规则：

| HCL 语法 | YAML 形状 |
| --- | --- |
| `agent "root" { ... }` | `agents.root` |
| `model "claude" { ... }` | `models.claude` |
| `provider "team" { ... }` | `providers.team` |
| `mcp "github" { ... }` | `mcps.github` |
| `rag "docs" { ... }` | `rag.docs` |
| 代理内的 `command "fix" { ... }` | `commands.fix` |
| `toolset "shell" {}` | `toolsets` 中带有 `type: shell` 的列表项 |
| `metadata { ... }`、`permissions { ... }` | 具有相同顶级名称的单例块 |

### 顶级键控映射变为标记块

在 YAML 中，几个部分是按名称键控的映射。在 HCL 中，它们变成标记块：

```hcl
model "claude" {
  provider = "anthropic"
  model    = "claude-sonnet-4-5"
}

agent "root" {
  model       = "claude"
  description = "主助手"
  instruction = "你很有帮助。"
}
```

支持的顶级标记块包括：

- `agent`
- `model`
- `provider`
- `mcp`
- `rag`
- `command`
- `toolsets`
- `budgets`
- `flavors`

支持的顶级单例块包括：

- `metadata`
- `permissions`
- `runtime`
- `budget`

### 工具集使用块标签作为 `type`

HCL 使用 `toolset` 块，其标签成为工具类型，而不是编写带有 `type: ...` 的列表条目：

```hcl
agent "root" {
  model       = "openai/gpt-5"
  description = "开发助手"
  instruction = "你可以检查和修改代码。"

  toolset "filesystem" {}

  toolset "mcp" {
    ref = "docker:github-official"
  }
}
```

### 命令也使用标记块

在 HCL 中编写代理命令通常更方便，因为每个命令都有自己的块：

```hcl
agent "root" {
  model       = "openai/gpt-5"
  description = "构建助手"
  instruction = "你帮助进行构建。"

  command "fix-lint" {
    description = "修复 lint 问题"
    instruction = "运行 linter，然后修复任何问题。"
  }
}
```

## 字符串和 Heredoc

对短值使用带引号的字符串，对长提示、欢迎消息或嵌入的 JSON 使用 heredoc。

```hcl
agent "root" {
  model       = "openai/gpt-5"
  description = "友好的助手"

  instruction = <<-EOT
  你是一个有帮助的助手。

  保持答案简洁实用。
  EOT
}
```

### 转义字面 `${...}`

HCL 将字符串和 heredoc 内的 `${...}` 视为模板插值。如果您需要提示中的字面文本 `${...}`，请将其转义为 `$${...}`。

这对于有意显示 Docker Agent 模板片段的命令提示很重要：

```hcl
command "fix-lint" {
  instruction = <<-EOT
  运行 linter 并检查结果：

  $${shell({cmd: "task lint"})}
  EOT
}
```

模型将收到字面文本 `${shell({cmd: "task lint"})}`。

## 使用 `file()` 加载文件

`file()` 函数读取 UTF-8 文本文件并将其内容作为字符串返回。相对路径从 HCL 配置文件的目录解析，读取仅限于该目录。

这将长提示保留在配置之外：

```hcl
agent "root" {
  model       = "openai/gpt-5"
  description = "编码助手"
  instruction = file("prompts/coding.md")
}
```

使用单个参数时，文件内容完全按原样返回 — 文件中的任何 `${...}` 保持字面，因此像 `${shell({cmd: "..."})}` 这样的运行时片段不受影响。

### 将文件渲染为模板

传递一个对象作为第二个参数，将文件渲染为 HCL 模板。每个键成为文件内可用的变量：

```hcl
agent "reviewer" {
  model       = "openai/gpt-5"
  description = "Go 审查员"
  instruction = file("prompts/reviewer.md", {
    language   = "Go"
    strictness = "high"
  })
}

agent "py_reviewer" {
  model       = "openai/gpt-5"
  description = "Python 审查员"
  instruction = file("prompts/reviewer.md", {
    language   = "Python"
    strictness = "relaxed"
  })
}
```

其中 `prompts/reviewer.md` 包含：

```markdown
你以 ${strictness} 的严格程度审查 ${language} 代码。
```

模板支持完整的 HCL 模板语法，包括 `%{ for }` 和 `%{ if }` 指令：

```markdown
规则：
%{ for rule in rules ~}
- ${rule}
%{ endfor ~}
```

需要注意两点：

- 引用不在对象中的变量是错误。
- 模板内部没有可用的函数，因此模板不能再次调用 `file()`。如果文件在作为模板渲染时需要字面 `${...}`，请在文件内部将其转义为 `$${...}`。

## 重复块变为列表

一些 YAML 部分是列表。在 HCL 中，它们被写成重复的块。

例如，模型路由规则变成重复的 `routing { ... }` 块：

```hcl
model "smart_router" {
  provider = "openai"
  model    = "gpt-5"

  routing {
    model    = "anthropic/claude-sonnet-4-5"
    examples = [
      "编写详细的技术文档",
      "审查此代码的安全问题",
    ]
  }

  routing {
    model    = "openai/gpt-5"
    examples = [
      "生成一些创意想法",
      "帮我头脑风暴",
    ]
  }
}
```

相同的想法适用于其他列表形状的部分，如 RAG `strategy` 块和钩子事件条目。

## 与 Terraform 的重要区别

Docker Agent 使用 HCL 作为配置语法，而不是作为 Terraform：

- 没有模块、`locals` 或 `variable` 块。
- 表达式中可用的唯一函数是 [`file()`](#使用-file-加载文件)；Terraform 的函数库（包括 `templatefile()`，由带有 vars 对象的 `file()` 替代）不可用。
- 优先使用普通字面值：字符串、数字、布尔值、列表、对象和嵌套块。
- 转换后，结果与等效的 YAML 配置完全相同地验证。

如果您已经了解 Terraform，请将 Docker Agent HCL 视为现有配置架构之上的薄块语法。

## 示例

请参阅仓库中的这些真实配置：

- [`examples/pirate.hcl`](https://github.com/docker/docker-agent/blob/main/examples/pirate.hcl)
- [`examples/gopher.hcl`](https://github.com/docker/docker-agent/blob/main/examples/gopher.hcl)
- [`examples/instructions_from_file.hcl`](https://github.com/docker/docker-agent/blob/main/examples/instructions_from_file.hcl)
