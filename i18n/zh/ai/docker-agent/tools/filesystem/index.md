---
title: 文件系统工具
description: 读取、写入、列出、搜索和导航文件和目录。
---

# 文件系统工具

_读取、写入、列出、搜索和导航文件和目录。_

## 概述

文件系统工具使智能体能够探索代码库、读取和编辑文件、创建新文件、跨文件搜索以及导航目录结构。

### 路径解析

路径相对于**工作目录**（智能体会话启动的目录，或使用 `--working-dir` 指定的目录）解析：

- **相对路径**（例如 `src/main.go`、`../README.md`）与工作目录连接。
- **绝对路径**按原样使用，采用主机操作系统自己的语法：
  - Unix/Linux/macOS：`/home/user/project/file.txt`
  - Windows：`C:\Users\user\project\file.txt` 或 `C:/Users/user/project/file.txt`
- **主目录展开**：以 `~` 或 `~/` 开头的路径展开为用户的主目录。

当找不到文件时，工具报告"not found"而不提供更多详细信息。

### 空目录检测

当 `list_directory` 遇到空目录或所有条目都被忽略模式隐藏的目录（例如，当 `ignore_vcs: true` 时只有 `.git` 文件夹），它会明确报告状态：

- **空目录**："Directory is empty: /path/to/dir"
- **所有条目被忽略**："Directory has no visible entries (N hidden by ignore patterns): /path/to/dir"

这帮助智能体区分空目录和工具故障，避免使用 shell 命令进行不必要的重试。

## 可用工具

| 工具                   | 描述                                                               |
| ---------------------- | ------------------------------------------------------------------------- |
| `read_file`            | 读取文件内容（整个文件，或文本文件的行范围）  |
| `read_multiple_files`  | 一次调用读取多个文件（比多次 `read_file` 更高效） |
| `write_file`           | 使用新内容创建或覆盖文件                               |
| `edit_file`            | 在现有文件中进行基于行的编辑（查找替换）。每次编辑必须指定非空的 `oldText` 进行匹配和替换；空的 `oldText` 值将被拒绝并返回错误。 |
| `list_directory`       | 列出给定路径下的文件和目录（明确报告空目录） |
| `directory_tree`       | 目录的递归树状视图                                        |
| `create_directory`     | 创建新目录（根据需要创建父目录）             |
| `remove_directory`     | 删除空目录                                                 |
| `search_files_content` | 跨文件搜索文本或正则表达式模式                            |

## edit_file 验证

`edit_file` 工具在内存中对文件应用一系列查找替换编辑，然后在每次编辑验证后一次性写入结果。每次编辑必须提供非空的 `oldText` 值：

- **有效**：`{"oldText": "line one", "newText": "LINE ONE"}`
- **无效**：`{"oldText": "", "newText": "INJECTED"}` — 拒绝并返回错误

空的 `oldText` 永远不是有意义的编辑：Go 的 `strings.Contains(s, "")` 总是 `true`，而 `strings.Replace(s, "", new, 1)` 静默地在偏移量 0 处插入。如果不进行验证，这将在文件前面添加内容，同时仍然报告成功。当编辑具有空的 `oldText` 时，工具现在返回明确的错误（"oldText must not be empty"），并且不会将任何更改写入磁盘。

当序列包含多个编辑且后面的一个被拒绝时，整个操作失败，文件保持不变——编辑在内存中应用，只在最后写入一次，因此不可能部分应用。

## 配置

```yaml
toolsets:
  - type: filesystem
```

### 选项

| 属性 | 类型 | 默认 | 描述 |
| --- | --- | --- | --- |
| `ignore_vcs` | boolean | `true` | 为 `true`（默认）时，`.git` 目录和 `.gitignore` 模式从列表和搜索中排除。设置为 `false` 以包含它们。 |
| `post_edit` | array | `[]` | 编辑匹配路径模式的文件后运行的命令 |
| `post_edit[].path` | string | — | 文件的 Glob 模式（例如 `*.go`、`src/*/*.ts`） |
| `post_edit[].cmd` | string | — | 要运行的命令（使用 `${file}` 表示编辑的文件路径） |
| `allow_list` | array | `[]` | 工具可以访问的目录。空 = 不受限制（默认）。 |
| `deny_list` | array | `[]` | 工具不得访问的目录。优先于 `allow_list`。 |

### 路径访问控制

默认情况下，文件系统工具不受限制：相对路径从
工作目录解析，但绝对路径和 `..` 遍历可以
到达智能体进程可以到达的任何地方。配置 `allow_list` 和/或
`deny_list` 以沙盒化工具集。

两个列表中的条目按如下方式展开：

- `"."`——智能体的工作目录
- `"~"` 或 `"~/..."`——用户的主目录
- `"$VAR"` / `"${VAR}"` / `"${env.VAR}"`——环境变量展开
- 绝对路径——按原样使用
- 相对路径——锚定在工作目录

在包含检查之前解析符号链接，因此允许的根目录内的符号链接
无法用于逃逸。当设置 `allow_list` 时，
每个条目作为 Go [`*os.Root`](https://pkg.go.dev/os#Root) 打开，以便
内核的根查找语义也在 I/O 时拒绝 `..` 和符号链接
逃逸，而不仅仅在解析时。配置任一列表时，
悬空符号链接被拒绝，包括在父目录中，而不是
被视为写入可以创建的缺失路径。

```yaml
toolsets:
  - type: filesystem
    # 将每个操作限制为工作目录和用户的
    # 主文件夹，然后从主文件夹中排除凭据。
    allow_list:
      - "."
      - "~"
    deny_list:
      - "~/.ssh"
      - "~/.aws"
```

当智能体提供的路径被拒绝时，工具返回
结构化错误而不是执行任何文件系统 I/O。这使
限制对模型可见，以便它可以调整其计划。

### 编辑后钩子

在智能体编辑文件后自动运行格式化、linting 或其他命令。命令在每次编辑操作（`write_file` 和 `edit_file`）后每个文件触发一次。使用 `${file}` 作为编辑文件绝对路径的占位符。

```yaml
toolsets:
  - type: filesystem
    ignore_vcs: false
    post_edit:
      - path: "*.go"
        cmd: "gofmt -w ${file}"
      - path: "*.ts"
        cmd: "prettier --write ${file}"
      - path: "src/*/*.py"
        cmd: "black ${file}"
```

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| `path` | string | 与文件路径匹配的 Glob 模式。`*.go` 匹配任何 `.go` 文件；`src/*/*.ts` 匹配 `src/` 内的 `.ts` 文件。 |
| `cmd` | string | 要运行的 Shell 命令。`${file}` 展开为刚编辑的文件的绝对路径。 |

编辑后命令使用与智能体相同的工作目录运行。如果命令以非零退出，工具报告写入或编辑成功但编辑后命令失败。编辑不会回滚。

请参阅 [`examples/post_edit.yaml`](https://github.com/docker/docker-agent/blob/main/examples/post_edit.yaml) 获取完整示例。
