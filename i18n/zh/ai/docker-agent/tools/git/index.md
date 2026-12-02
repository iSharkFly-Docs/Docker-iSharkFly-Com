---
title: Git 工具
description: 只读检查工作 git 仓库。
---

# Git 工具

_只读检查工作 git 仓库。_

## 概述

git 工具集为智能体提供结构化的**只读**访问工作仓库的能力——状态、历史、分支、提交的更改以及行级作者信息。它使用 go-git 实现，因此**不需要 `git` 二进制文件**。

与通过 `shell` 工具运行 `git` 相比，git 工具集返回模型可以可靠读取的干净、结构化输出，**设计上是安全的**（没有命令可以修改仓库），即使禁用了 `shell` 或未安装 `git` 二进制文件也能工作。

> [!NOTE]
> git 工具集是只读的。要暂存、提交或检出，请使用 [`shell`](/ai/docker-agent/tools/shell/) 工具。

## 配置

```yaml
toolsets:
  - type: git
```

无配置选项。仓库在智能体的工作目录打开；子目录仍然解析到仓库根目录。

> [!WARNING]
> **仓库通过向上遍历父目录来发现。**如果工作
> 目录本身不是仓库但某个祖先是（例如
> 作为 dotfiles 跟踪的主目录），工具集解析到该祖先，
> `git_show` / `git_blame` 可以暴露其完整历史和文件内容。
> 文件系统工具集的 allow/deny 列表在此**不适用**。仅在
> 周围的仓库可以安全读取时启用此工具集。

> [!NOTE]
> **性能。**go-git 是纯 Go，这在大型仓库上会牺牲速度：
> `git_status` 重新哈希整个工作树，`git_blame` 随历史
> 深度乘以文件大小而扩展——它的 400 行输出上限在完整
> 计算*之后*应用，所以它不会使 blame 大文件变得更便宜。

## 工具

| 工具 | 描述 |
| --- | --- |
| `git_status` | 当前分支和已更改的文件（已暂存 / 未暂存 / 未跟踪）。 |
| `git_log` | 最近的提交（哈希、日期、作者、主题）。 |
| `git_branches` | 本地分支，当前分支用 `*` 标记。 |
| `git_show` | 提交的元数据、消息和带有 +/- 计数的已更改文件。 |
| `git_blame` | 文件的逐行作者信息。 |

### `git_log`

| 参数 | 必需 | 描述 |
| --- | --- | --- |
| `limit` | 否 | 返回的最大提交数（默认 20）。 |
| `path` | 否 | 仅显示涉及此路径的提交。 |

### `git_show`

| 参数 | 必需 | 描述 |
| --- | --- | --- |
| `ref` | 否 | 要显示的提交哈希或修订版本（默认 HEAD）。 |

### `git_blame`

| 参数 | 必需 | 描述 |
| --- | --- | --- |
| `path` | 是 | 要 blame 的文件路径，相对于仓库根目录。 |
| `rev` | 否 | 要 blame 的提交或修订版本（默认 HEAD）。 |

## 示例

```yaml
agents:
  root:
    model: openai/gpt-5-mini
    description: 代码审查助手
    instruction: |
      审查工作更改：检查 git_status，然后 git_show 最新的
      提交，并总结更改了什么。
    toolsets:
      - type: git
      - type: filesystem
```

示例 `git_status` 输出：

```text
On branch master
1 changed file(s) [XY = staged/worktree; M=modified A=added D=deleted R=renamed ?=untracked]:
   M main.go
```

> [!TIP]
> **何时使用**
>
> 当智能体需要仓库上下文时使用 git 工具集——在编辑之前、审查最近的历史或查找谁最后修改了某行——而不暴露可写的 `shell` 表面。
