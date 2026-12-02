---
title: 共享智能体技能
description: 从 Git 仓库添加技能或从支持的宿主智能体导入技能到与 Docker Sandboxes 共享的存储中。
---

# 共享智能体技能

共享智能体技能允许你从 Git 仓库安装技能，或从宿主机上支持的智能体导入技能，以便在本地沙箱中使用。`sbx` 会将已安装的技能保存在持久化存储中，该存储在沙箱删除后仍然保留，并且默认情况下会与运行支持智能体的新沙箱共享。

> [!NOTE]
> 共享智能体技能是实验性功能。

## 从仓库添加技能

从 Git 仓库添加所有技能：

```console
$ sbx skills add anthropics/skills
```

该仓库必须包含一个或多个有效的 `SKILL.md` 文件。你可以使用 GitHub `owner/repository` 简写或 Git URL，包括 HTTPS 和 SSH URL。

要添加特定技能，请对每个名称使用 `--skill`，或传递一个逗号分隔的列表：

```console
$ sbx skills add https://github.com/anthropics/skills --skill frontend-design --skill pdf
```

当已经安装了同名技能时，`sbx` 会在替换之前提示确认。使用 `--force` 可以不经提示直接替换现有技能。

## 管理已安装的技能

列出共享存储中的技能：

```console
$ sbx skills ls
```

更新从仓库安装的所有技能：

```console
$ sbx skills update
```

要更新特定技能，传递一个或多个名称：

```console
$ sbx skills update frontend-design pdf
```

`sbx skills update` 仅刷新使用 `sbx skills add` 安装的技能。要刷新从宿主机导入的技能，请再次运行 `sbx skills import`。要使用 `sbx skills update` 管理它，请改为从仓库安装它。

删除一个或多个已安装的技能：

```console
$ sbx skills rm frontend-design pdf
```

在删除正在运行的智能体可能正在使用的技能之前，`sbx` 会要求确认。在脚本中使用 `--force` 可以跳过确认。

## 从宿主机导入技能

预览 `sbx` 找到的技能而不复制它们：

```console
$ sbx skills import --dry-run
```

预览会按以下顺序扫描宿主机来源。该表还显示了支持的智能体在沙箱内读取共享存储的位置：

| 智能体       | 宿主机来源         | 沙箱挂载目标          |
| ----------- | ------------------- | ----------------------------- |
| Codex 和 Devin | `~/.agents/skills` | `/home/agent/.agents/skills` |
| Claude Code | `~/.claude/skills`  | `/home/agent/.claude/skills`  |
| OpenCode | `~/.config/opencode/skills` | `/home/agent/.config/opencode/skills` |
| Copilot     | `~/.copilot/skills` | `/home/agent/.copilot/skills` |
| Cursor      | `~/.cursor/skills`  | `/home/agent/.cursor/skills`  |
| Droid       | `~/.factory/skills` | `/home/agent/.factory/skills` |

所有导入的技能都进入同一个存储，无论其来源如何。如果多个来源包含具有相同目录名称的技能，表中第一个来源的技能将优先，`sbx` 会警告其他技能。

将技能复制到共享存储：

```console
$ sbx skills import
```

导入会复制每个技能目录，包括通过源目录顶级符号链接到达的目录。它会跳过技能目录内的符号链接和源目录中的松散文件。如果技能依赖于链接的文件，请在导入之前将这些链接替换为文件。

最终输出会报告共享存储路径。默认位置为：

| 平台 | 共享存储路径                                                           |
| -------- | --------------------------------------------------------------------------- |
| macOS    | `~/Library/Application Support/com.docker.sandboxes/sandboxes/agent-skills` |
| Linux    | `~/.local/state/sandboxes/sandboxes/agent-skills`                           |
| Windows  | `%LOCALAPPDATA%\DockerSandboxes\sandboxes\state\agent-skills`               |

在 Linux 上，当设置了 `XDG_STATE_HOME` 并且你以普通用户身份运行时，`sbx` 使用 `$XDG_STATE_HOME/sandboxes/sandboxes/agent-skills`。在 Unix 上以 root 身份运行时，`sbx` 使用 root 注册主目录下的默认路径。参见[以 root 身份运行时使用的存储路径](/ai/sandboxes/faq#which-storage-paths-are-used-when-running-as-root)。

当存储中已存在技能时，`sbx` 会在替换之前提示确认。使用 `--force` 可以不经提示直接替换现有技能。导入会替换完整的技能目录，而不是合并文件。当你想从宿主机复制更新时，再次运行导入命令。如果导入替换了从仓库安装的技能，`sbx` 将不再将该技能与其仓库关联，因此 `sbx skills update` 将不会刷新它。

## 共享存储行为

运行 `sbx reset` 会清除共享存储。

为支持的智能体创建的沙箱默认以只读方式挂载共享存储。这些沙箱在每次启动时都会挂载存储的内容，因此你可以在创建它们之前或之后安装技能。

在创建沙箱时，使用 `sbx run` 或 `sbx create` 的 `--skills` 选项来选择访问模式：

- `readonly`：挂载存储，使智能体可以读取技能但不能修改它们。
- `readwrite`：挂载存储，使智能体可以读取和修改共享技能。
- `off`：省略共享存储挂载。

例如，创建一个不带共享存储的沙箱：

```console
$ sbx run --skills=off claude
```

要更改未来沙箱的默认设置，请将 [`skills.defaultMode`](/ai/sandboxes/configuration/settings#skillsdefaultmode) 设置为 `off`、`readonly` 或 `readwrite`：

```console
$ sbx settings set skills.defaultMode readonly
```

该模式仅在创建沙箱时应用。升级 `sbx` 或更改 `skills.defaultMode` 不会改变现有沙箱的挂载。删除并重新创建沙箱以更改其模式。没有共享技能创建的沙箱也需要重新创建才能挂载存储。

> [!WARNING]
> 具有 `readwrite` 访问权限的沙箱可以修改其他沙箱加载的技能，包括具有 `readonly` 访问权限的沙箱。只读访问可以防止该沙箱的写入，但不会将其与存储的更改隔离。该存储是专用的沙箱状态，因此这本身不会在你的宿主机上执行修改后的技能。在创建沙箱时使用 `--skills=off` 可以使其保持在此共享信任边界之外。

某些智能体在会话启动时扫描技能。如果已安装的技能没有出现在现有会话中，请启动另一个智能体会话。
