---
title: 安装 Docker Skills
description: 在兼容的编程代理、Docker Sandboxes 或 Docker Agent 中安装 Docker 官方 Skills，并验证您的代理是否可以使用它们。
---

# 安装 Docker Skills

选择由您的代理或组织管理的安装方法。原生插件、Gemini CLI 扩展和跨客户端的 skills CLI 是独立的选项；skills CLI 不是先决条件。

## Claude Code {#claude-code}

在 Claude Code 中，添加 Docker 的 marketplace，然后安装其插件：

```text
/plugin marketplace add docker/skills
/plugin install docker-skills@docker
```

有关 marketplace 设置，请参阅 [Claude Code 的插件文档](https://code.claude.com/docs/en/discover-plugins)。

<!-- vale off -->
## GitHub Copilot CLI {#github-copilot-cli}
<!-- vale on -->

在 GitHub Copilot CLI 中添加 Docker 的 marketplace，然后安装其插件：

```console
$ copilot plugin marketplace add docker/skills
$ copilot plugin install docker-skills@docker
```

有关 marketplace 设置，请参阅 [Copilot CLI 的插件文档](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/plugins-finding-installing)。

## Cursor {#cursor}

在 Cursor 中，基于仓库的 marketplace 需要 Teams 或 Enterprise 计划，以及有权限添加团队 marketplace 的人员（Enterprise 版本需要管理员）。请该人员打开 **Dashboard → Plugins & MCPs → Team Marketplaces → Add Marketplace**，选择 **Import from Repo**，输入 `https://github.com/docker/skills`，将 Docker 插件添加到 marketplace，并保存其访问设置。一旦 marketplace 对您可用，打开 **Customize**，找到 `docker-skills`，选择 **Install**，然后选择项目或用户范围。如果您的团队无法导入 marketplace，请使用 [skills CLI](#skills-cli)。有关 marketplace 权限和安装模式，请参阅 [Cursor 的插件说明](https://cursor.com/docs/plugins)。

## Codex {#codex}

在 Codex CLI 中，将 Docker 的仓库添加为插件 marketplace：

```console
$ codex plugin marketplace add docker/skills
```

在 Codex CLI 中输入 `/plugins`，在 Docker marketplace 中找到 `docker-skills` 插件，然后通过插件浏览器安装它。启动新会话以使用其 skills。插件在 Codex CLI 和 ChatGPT 桌面应用中可用，在 Codex IDE 扩展中不可用。如果您的客户端中没有插件，请使用 [skills CLI](#skills-cli)。请参阅 [Codex 插件说明](https://developers.openai.com/codex/plugins/)和 [marketplace 设置](https://developers.openai.com/codex/plugins/build/)。

## Gemini CLI {#gemini-cli}

将仓库作为 Gemini CLI 扩展安装：

```console
$ gemini extensions install https://github.com/docker/skills
```

有关扩展配置，请参阅 [Gemini CLI 扩展文档](https://geminicli.com/docs/extensions/)。

## Google Antigravity {#google-antigravity}

Antigravity 从您工作区的 `.agents/skills/` 读取标准的 `SKILL.md` 目录。从项目目录中，使用 [skills CLI](#skills-cli) 并选择 Antigravity 和您需要的 skills：

```console
$ npx skills add docker/skills --agent antigravity
```

或者，[克隆经过审查的 Docker Skills 标签](#git-clone-or-manual-copy)，并将其 `skills/` 文件夹中的每个选定目录复制到 `<workspace-root>/.agents/skills/<skill-folder>/`，保持其 `SKILL.md` 和支持文件在一起。有关其他发现位置，请参阅 Google 的 [Antigravity 代理 skills 文档](https://antigravity.google/docs/skills)。Gemini CLI 扩展是一种单独的安装方法，不是 Antigravity 插件。

## 其他支持的代理使用 skills CLI {#skills-cli}

从您的项目目录运行交互式安装程序：

```console
$ npx skills add docker/skills
```

在提示时选择您支持的代理和您需要的 skills。默认安装是项目范围的；使用 `--global` 表示用户范围。有关支持的代理和选项，请参阅 [skills CLI 文档](https://skills.sh/docs)。

## Docker Sandboxes {#docker-sandboxes}

> [!NOTE]
> `sbx skills` 安装程序是实验性的，可能会更改或删除。
> 在自动化之前，请在您安装的版本中检查 `sbx skills --help`。

从仓库安装到共享沙箱 skill 存储：

```console
$ sbx skills add docker/skills
```

有关共享存储管理、挂载行为和主机导入，请参阅[共享代理 skills](/ai/sandboxes/workflows/agent-skills)。

## Docker Agent {#docker-agent}

Docker Agent 使用其文档中记录的[发现路径](/ai/docker-agent/features/skills/)中安装的 skills；它不会安装或更新它们。使用 [skills CLI](#skills-cli) 或[复制选定的 skills](#git-clone-or-manual-copy) 到这些路径之一，然后在 `agent.yaml` 中选择它们：

```yaml
agents:
  root:
    model: dmr/ai/qwen3
    instruction: Help with Docker development tasks.
    skills: true
    toolsets:
      - type: filesystem
```

`skills: true` 包含所有发现的 skills；使用 skill 名称列表来限制选择。有关路径和配置，请参阅 [Docker Agent skill 发现](/ai/docker-agent/features/skills/)。

## Git 克隆或手动复制 {#git-clone-or-manual-copy}

当托管安装程序不适合您的客户端时，选择一个经过审查的 Docker Skills [标签版本](https://github.com/docker/skills/tags)，并将 `vX.Y.Z` 替换为该标签：

```console
$ git clone --branch vX.Y.Z --depth 1 https://github.com/docker/skills.git
```

将 `skills/` 下的每个选定目录复制到您的代理记录的发现路径中。保持其 `SKILL.md` 和所有支持文件在一起。

## 验证安装

首先，根据情况检查已安装插件或扩展视图、`npx skills list` 或 `sbx skills ls`。对于手动复制，检查目标是否包含可读的 `SKILL.md` 及其支持文件。这确认文件已安装，而不是代理加载了 skill。

启动新的代理会话并请求匹配的 Docker 任务，例如"检查我的 Dockerfile 的缓存效率和非 root 执行。告诉我您加载了哪个已安装的 skill，并显示其 `SKILL.md` 路径。"如果您的客户端显示 skill 活动，请检查它是否加载了预期的文件。否则，请求该文件中的特定指令，并与已安装的副本进行比较。如果 skill 不可用，请检查安装路径和范围。

## 更新和故障排除

- 使用其客户端更新原生插件和扩展，在匹配的范围内使用 `npx skills update` 更新 CLI 管理的 skills（添加 `--global` 表示用户范围），在可用时使用 `sbx skills update` 更新仓库安装的沙箱 skills。对于主机导入的沙箱 skills，更新主机文件并再次运行 `sbx skills import`，然后重启沙箱。Docker Agent 依赖于拥有其发现文件的安装程序。
- 对于固定快照，选择一个 [Docker Skills 标签](https://github.com/docker/skills/tags)并使用该标签版本而不是滚动仓库 URL。手动复制的目录不会自动更新；在移动到另一个经过审查的标签时替换完整目录。
- 如果插件或扩展没有出现，请检查它是否在预期范围内启用，以及您的组织是否允许该仓库。
- 如果代理找不到已安装的 skill，请检查其发现路径和选定的代理和范围，然后启动新会话。对于 Docker Agent，还要检查 `skills:` 过滤器；对于 Sandboxes，检查共享存储是否已挂载以及 skill 是否已添加或导入其中。
- 如果链接未被跟踪或支持文件丢失，请使用完整 skill 目录的物理副本重新安装。
