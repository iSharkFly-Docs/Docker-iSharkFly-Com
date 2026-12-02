---
title: LSP 工具
description: 连接到语言服务器协议服务器以获取代码智能。
---

# LSP 工具

_连接到语言服务器协议服务器以获取代码智能。_

## 概述

LSP 工具将您的智能体连接到任何语言服务器协议（LSP）服务器，提供全面的代码智能功能，如跳转到定义、查找引用、诊断等。

> [!NOTE]
> **什么是 LSP？**
>
> [语言服务器协议](https://microsoft.github.io/language-server-protocol/)是提供语言功能（如自动完成、跳转到定义和诊断）的标准。大多数编程语言都有可用的 LSP 服务器。

## 可用工具

LSP 工具集为智能体提供以下工具：

| 工具                    | 描述                                   | 只读 |
| ----------------------- | --------------------------------------------- | --------- |
| `lsp_workspace`         | 获取工作区信息和可用功能 | ✓         |
| `lsp_hover`             | 获取符号的类型信息和文档  | ✓         |
| `lsp_definition`        | 查找符号定义位置                | ✓         |
| `lsp_references`        | 查找符号的所有引用               | ✓         |
| `lsp_document_symbols`  | 列出文件中的所有符号                    | ✓         |
| `lsp_workspace_symbols` | 在工作区中搜索符号           | ✓         |
| `lsp_diagnostics`       | 获取文件的错误和警告            | ✓         |
| `lsp_code_actions`      | 获取可用的快速修复和重构    | ✓         |
| `lsp_rename`            | 在工作区中重命名符号          | ✗         |
| `lsp_format`            | 格式化文件                                 | ✗         |
| `lsp_call_hierarchy`    | 查找传入/传出调用                  | ✓         |
| `lsp_type_hierarchy`    | 查找超类型/子类型                      | ✓         |
| `lsp_implementations`   | 查找接口实现                | ✓         |
| `lsp_signature_help`    | 获取调用点的函数签名           | ✓         |
| `lsp_inlay_hints`       | 获取类型注释和参数名称      | ✓         |

## 配置

```yaml
agents:
  developer:
    model: anthropic/claude-sonnet-4-5
    description: 具有 LSP 支持的代码开发者
    instruction: 你是一名软件开发者。
    toolsets:
      - type: lsp
        command: gopls
        args: []
        file_types: [".go"]
      - type: filesystem
      - type: shell
```

## 属性

| 属性      | 类型   | 必需 | 描述                                                                                                                  |
| ------------- | ------ | -------- | ---------------------------------------------------------------------------------------------------------------------------- |
| `command`     | string | ✓        | LSP 服务器可执行命令                                                                                                |
| `args`        | array  | ✗        | LSP 服务器的命令行参数                                                                                    |
| `env`         | object | ✗        | LSP 进程的环境变量                                                                                    |
| `file_types`  | array  | ✗        | 此 LSP 处理的文件扩展名（例如 `[".go", ".mod"]`）                                                                   |
| `working_dir` | string | ✗        | LSP 服务器进程的工作目录。相对路径相对于智能体的工作目录解析。省略时默认为智能体的工作目录。 |
| `version`     | string | ✗        | 用于[自动安装](/ai/docker-agent/configuration/tools/#auto-installing-tools)命令二进制文件的包引用 |

## 常见 LSP 服务器

以下是流行语言的配置：

### Go (gopls)

```yaml
toolsets:
  - type: lsp
    command: gopls
    version: "golang/tools@v0.21.0" # 可选：如果不在 PATH 中则自动安装
    file_types: [".go"]
```

如果您的 Go 模块位于子目录中（例如 monorepo 中 `go.mod` 在 `./backend` 下），设置 `working_dir` 以便从模块根目录启动 `gopls`：

```yaml
toolsets:
  - type: lsp
    command: gopls
    file_types: [".go"]
    working_dir: ./backend # gopls 必须从模块根目录启动
```

### TypeScript/JavaScript (typescript-language-server)

```yaml
toolsets:
  - type: lsp
    command: typescript-language-server
    args: ["--stdio"]
    file_types: [".ts", ".tsx", ".js", ".jsx"]
```

### Python (pylsp)

```yaml
toolsets:
  - type: lsp
    command: pylsp
    file_types: [".py"]
```

### Rust (rust-analyzer)

```yaml
toolsets:
  - type: lsp
    command: rust-analyzer
    file_types: [".rs"]
```

### C/C++ (clangd)

```yaml
toolsets:
  - type: lsp
    command: clangd
    file_types: [".c", ".cpp", ".h", ".hpp"]
```

## 多个 LSP 服务器

您可以为不同的文件类型配置多个 LSP 服务器：

```yaml
agents:
  polyglot:
    model: anthropic/claude-sonnet-4-5
    description: 多语言开发者
    instruction: 你是一名全栈开发者。
    toolsets:
      - type: lsp
        command: gopls
        file_types: [".go"]
      - type: lsp
        command: typescript-language-server
        args: ["--stdio"]
        file_types: [".ts", ".tsx", ".js", ".jsx"]
      - type: lsp
        command: pylsp
        file_types: [".py"]
      - type: filesystem
      - type: shell
```

## 工作流指令

LSP 工具包含内置指令，指导智能体如何有效使用它。智能体学会：

1. 从 `lsp_workspace` 开始了解可用功能
2. 使用 `lsp_workspace_symbols` 查找相关代码
3. 在修改任何符号之前使用 `lsp_references`
4. 在每次代码更改后检查 `lsp_diagnostics`
5. 编辑完成后应用 `lsp_format`

> [!TIP]
> **最佳实践**
>
> 始终将 `filesystem` 工具与 LSP 一起包含。智能体需要文件系统访问来读写代码文件，而 LSP 提供关于代码的智能。

## 功能检测

并非所有 LSP 服务器都支持所有功能。在 `initialize` 握手期间，Docker Agent 读取服务器的 `ServerCapabilities` 并**过滤掉服务器未宣传的 `lsp_*` 工具**。模型永远不会看到，例如，针对不支持它的服务器的 `lsp_inlay_hints`，因此它不会浪费一个回合调用只会失败的工具。

智能体使用 `lsp_workspace` 来发现可用的功能：

```text
Workspace Information:
- Root: /path/to/project
- Server: gopls v0.14.0
- File types: .go

Available Capabilities:
- Hover: Yes
- Go to Definition: Yes
- Find References: Yes
- Rename: Yes
- Code Actions: Yes
- Formatting: Yes
- Call Hierarchy: Yes
- Type Hierarchy: Yes
...
```

## 自动重启和生命周期

LSP 工具集由与 MCP 工具集相同的监督器管理，因此崩溃的 `gopls`（或任何其他语言服务器）会以指数退避自动重新连接。使用 [`lifecycle`](/ai/docker-agent/configuration/tools/#toolset-lifecycle) 块按工具集调整策略——例如，如果您的 CI 流程需要它可用，将 `gopls` 标记为 `strict`，或从 TUI 使用 `/toolset-restart gopls` 在服务器卡住时强制重新连接。

**启动失败行为：**缺少二进制文件和错误配置的失败会快速失败——每个回合立即重试，没有人为延迟。崩溃循环的语言服务器（默认在 1 分钟内崩溃 3 次）不同：监督器停止自动重启并报告循环。下次尝试使用工具集（回合开始、工具调用或 `/toolset-restart`）会显示该报告而不是重新启动服务器，然后退避门控以与速率受限的 MCP 服务器相同的方式（15 秒，加倍到 5 分钟）控制后续尝试——因此在每次重启后立即死亡的服务器不再以全速重新启动。这适用于任何 `profile`：即使是 `strict` 工具集也会在其窗口过期后在下一个回合重试，而不是保持停止直到明确的 `/toolset-restart`。

```yaml
toolsets:
  - type: lsp
    command: gopls
    file_types: [".go"]
    lifecycle:
      profile: resilient # 默认：崩溃时以指数退避自动重启
```

## 位置格式

所有 LSP 工具使用 **1 为基准**的行和字符位置：

- 第 1 行是文件的第一行
- 字符 1 是一行的第一个字符

```json
{
  "file": "/path/to/file.go",
  "line": 42,
  "character": 15
}
```

> [!TIP]
> **自动安装**
>
> 如果在 PATH 中找不到 LSP 服务器，Docker Agent 可以自动下载和安装。使用 `version` 属性指定包，或让 Docker Agent 从命令名称自动检测。请参阅[自动安装工具](/ai/docker-agent/configuration/tools/#auto-installing-tools)了解详情。
