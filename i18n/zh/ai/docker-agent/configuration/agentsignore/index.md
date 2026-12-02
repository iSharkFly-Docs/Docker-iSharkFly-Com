---
title: 忽略文件
description: 使用 .agentsignore 文件对代理隐藏文件，语法与 .gitignore 相同。
---

# 忽略文件

_使用 `.agentsignore` 文件对代理隐藏文件，语法与 `.gitignore` 相同。_

## 概述

在项目中放置 `.agentsignore` 文件后，代理将不再看到其中列出的路径。匹配的文件不会出现在目录列表和搜索结果中，针对这些文件的读取、写入和编辑操作都会被拒绝。

```text
# .agentsignore
secrets.env
*.key
.env.*
build/
docs/**/*.draft.md
!public.key
```

无需额外配置。文件的存在即表示启用，它会被 [文件系统工具集](/ai/docker-agent/tools/filesystem/) 自动识别。

## 语法

模式使用 go-git 的 `.gitignore` 解析器，而非 Git 自身的解析器或 Docker 的 `.dockerignore` 解析器。支持的形式包括：

| 模式 | 匹配内容 |
| --- | --- |
| `secrets.env` | 任意深度的该名称（`secrets.env`、`config/secrets.env`） |
| `/secrets.env` | 仅项目根目录下的该名称 |
| `*.key` | 任何具有该扩展名的文件 |
| `build/` | 该目录及其下所有内容 |
| `docs/**/*.draft.md` | 通过 `**` 进行嵌套匹配 |
| `!public.key` | 重新包含之前被排除的路径 |
| `# comment` | 忽略，空行同样被忽略 |

## 文件位置

使用工作目录或其上层目录中最近的 `.agentsignore` 文件，因此在子目录中启动运行时仍会遵循项目的文件规则。模式锚定到包含该文件的目录，与 git 锚定到包含 `.gitignore` 的目录完全相同。

与 `.gitignore` 不同，**不需要 git 仓库** — `.agentsignore` 在任何目录中都可以工作。

## 影响范围

| 行为 | 效果 |
| --- | --- |
| `list_directory`、`directory_tree` | 匹配的条目被省略 |
| `search_files_content` | 匹配的文件被跳过 |
| `read_file`、`read_multiple_files` | 被拒绝 |
| `write_file`、`edit_file` | 被拒绝，包括尚不存在的文件 |
| `create_directory`、`remove_directory` | 被拒绝 |
| `permissions` | 自动派生匹配的拒绝规则，因此 `/permissions` 会显示它们 |

路径在匹配前会被解析 — 符号链接、`./` 前缀和 `..` 段都会被规范化 — 因此被忽略的文件无法通过不同的拼写方式访问。

当 `.agentsignore` 包含至少一个有效模式时，文件系统工具集也会隐藏该文件本身。空文件或仅包含注释的文件不会创建匹配器，因此不会被隐藏。

> [!NOTE]
> `.agentsignore` 与文件系统工具集的 [`ignore_vcs`](/ai/docker-agent/configuration/tools/) 选项是独立的。设置 `ignore_vcs: false` 会关闭 `.gitignore` 过滤，但**不会**取消隐藏 `.agentsignore` 条目。

## 与 `.gitignore` 的关系

它们是分开的，执行的工作量也不同。

`.gitignore` 默认会被遵守（`ignore_vcs`），但仅作为**显示过滤器**：被 gitignore 的文件在列表和搜索中被隐藏，而 `read_file` 仍然可以打开它们。这对于构建输出是合理的，因为它们是噪音而非机密。

`.agentsignore` 用于代理根本不应该拥有的内容，因此它也会阻止读取和写入。使用 `.gitignore` 过滤噪音，使用 `.agentsignore` 保护机密。

## 限制

> [!WARNING]
> `.agentsignore` 管理文件系统工具集。它**不是**沙箱。
>
> 拥有 [`shell`](/ai/docker-agent/tools/shell/) 工具集的代理仍然可以运行 `cat secrets.env`，因为 shell 运行的命令不会被工具集检查。任何自行访问文件系统的工具集也是如此，例如 [`lsp`](/ai/docker-agent/tools/lsp/)。
>
> 将 `.agentsignore` 视为一个强默认值，用于将敏感文件排除在代理的视野和上下文之外 — 而非针对主动尝试访问它们的代理的边界。当您需要真正的边界时，请将其与限制 `shell` 的 [权限](/ai/docker-agent/configuration/permissions/) 结合使用，或在 [沙箱模式](/ai/docker-agent/configuration/sandbox/) 下运行。

由于相同原因，派生的权限规则是尽力而为的：权限模式匹配模型编写的参数字符串，而不是先解析它，因此 `./secrets.env` 可以绕过为 `secrets.env` 编写的规则。文件系统工具集自己的检查会先解析路径，这才是实际执行的部分。

## 示例

```text
# .agentsignore

# 机密文件
.env
.env.*
secrets.env
*.pem
*.key
# 这个可以安全读取
!public.key

# 凭证目录
.aws/
.ssh/

# 代理不需要的大型构建输出
build/
dist/
node_modules/
```
