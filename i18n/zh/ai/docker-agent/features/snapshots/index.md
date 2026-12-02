---
title: 快照
description: 影子 git 快照在回合边界捕获您的工作区，以便您可以查看代理更改了什么并撤销它，而无需触及您的真实 git 历史。
---

# 快照

_影子 git 快照在回合边界捕获您的工作区，以便您可以查看代理更改了什么并撤销它，而无需触及您的真实 git 历史。_

## 概述

启用快照后，Docker Agent 会在代理运行时记录您的工作目录的状态。每个检查点存储在 Docker Agent 数据目录下保存的**影子 git 仓库**中——与项目自己的 `.git` 完全分开。这让您可以：

- **查看**代理在给定回合中触及了哪些文件。
- **撤销**使用 `/undo` 撤销最近的更改。
- **重置**工作区回到任何更早的检查点——或一直回到其代理前状态。

快照只会触及磁盘上的文件。它们永远不会向您的仓库写入提交，永远不会移动您的 `HEAD`，也永远不会出现在 `git log` 或 `git status` 中。

> [!NOTE]
> **仅限 Git 仓库**
>
> 快照机制在 git 工作树之外是无操作的。它需要一个 git 仓库来确定哪些文件属于您的项目，并镜像仓库的忽略规则。

## 启用快照

最简单的方法是在您的用户配置中为每个代理全局启用快照：

```yaml
# ~/.config/cagent/config.yaml
settings:
  snapshot: true
```

省略 `snapshot` 或将其设置为 `false` 以关闭自动快照。

您也可以将 [`snapshot` 内置钩子](/ai/docker-agent/configuration/hooks/#available-built-ins)连接到单个代理，而不是全局启用：

```yaml
hooks:
  turn_start:
    - type: builtin
      command: snapshot
  turn_end:
    - type: builtin
      command: snapshot
  session_end:
    - type: builtin
      command: snapshot
```

手动配置的快照钩子始终运行，即使 `settings.snapshot` 未设置。有关完整配置，请参阅 [`examples/snapshot_hooks.yaml`](https://github.com/docker/docker-agent/blob/main/examples/snapshot_hooks.yaml)。

## 在 TUI 中使用快照

启用快照后，[TUI](/ai/docker-agent/features/tui/) 暴露两个斜杠命令：

- **`/undo`** 从最近的快照恢复文件（后退一步）。
- **`/snapshots`** 打开一个对话框，列出每个捕获的快照和每个快照中的文件数量。使用 <kbd>↑</kbd>/<kbd>↓</kbd>（或 <kbd>j</kbd>/<kbd>k</kbd>）高亮显示条目，然后按 <kbd>r</kbd> 将工作区重置到该点。选择 `<original>` 以恢复每个快照并将工作区带回其代理前状态。<kbd>Esc</kbd> 关闭对话框而不更改任何内容。

这两个命令都不会从会话记录中删除消息——它们只触及磁盘上的文件。当快照关闭时，这两个命令（及其命令面板条目）都会隐藏。

## 工作原理

- **影子仓库。** 第一次为工作树拍摄快照时，Docker Agent 在数据目录下初始化一个单独的影子 git 目录（默认为 `~/.cagent/snapshot/...`），由工作树路径的哈希值作为键。影子仓库只存储树对象——它从不写入提交，也从不触及您的源仓库的 `.git`。
- **忽略规则被镜像。** 在每次捕获之前，源仓库的 `.gitignore` 和 `info/exclude` 规则被镜像到影子仓库中，因此被忽略的文件永远不会出现在快照中。
- **大文件被跳过。** 新添加的大于 2 MiB 的文件从快照中排除，以保持影子仓库小。
- **仅在更改时检查点。** 仅当文件实际更改时才记录检查点，因此最终的无操作模型响应不会隐藏最后一个有意义的快照。
- **范围限于工作目录。** 快照操作范围限于工作树中代理的工作目录，因此子目录代理只捕获和恢复该目录下的文件。
- **垃圾收集。** 将 `snapshot` 连接到 `session_end`（或全局启用它）会对影子仓库运行 `git gc`，以便随着时间的推移修剪旧的、未引用的对象。

## 另请参阅

- [钩子](/ai/docker-agent/configuration/hooks/) — `snapshot` 内置及其可以运行的事件。
- [终端 UI](/ai/docker-agent/features/tui/) — `/undo` 和 `/snapshots` 命令。
- [`examples/snapshot_hooks.yaml`](https://github.com/docker/docker-agent/blob/main/examples/snapshot_hooks.yaml) — 完整的快照钩子配置。
