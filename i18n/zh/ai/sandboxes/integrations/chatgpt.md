---
title: 将 ChatGPT 连接到 sandbox
description: 通过 SSH 在 ChatGPT 桌面应用中针对 Docker Sandbox 运行 Codex。
---

# 将 ChatGPT 连接到 sandbox

> **可用性：** 正式发布  
> **要求：** Docker Sandboxes 0.37.0 或更高版本

这些连接说明使用本地 sandbox。有关云端 SSH 设置，请参阅
[使用 SSH 连接](/ai/sandboxes/cloud/usage#connect-with-ssh)。

通过 SSH 将 ChatGPT 桌面应用连接到 sandbox，让 Codex 在隔离环境中工作，而不是在您的主机上。

> [!NOTE]
> 本页介绍在连接到 sandbox 的 ChatGPT 桌面应用中通过 SSH 运行 Codex。要直接在 sandbox 内运行 Codex CLI，请参阅
> [Codex](/ai/sandboxes/agents/codex)。

## 前提条件

- 在 Docker Sandboxes 中配置的 Codex 凭据。请参阅
  [Codex 身份验证](/ai/sandboxes/agents/codex#authentication)。
- 已设置 SSH 访问。请参阅[编辑器和应用集成](/ai/sandboxes/integrations/#enable-ssh-access)。
- 已安装 ChatGPT 桌面应用。

ChatGPT 的远程服务器需要 sandbox 中的 `codex` 命令。以下部分中使用的 Codex sandbox 模板包含此命令。

## 连接

有关首次连接时创建的专用 sandbox，请参阅
[设置桌面应用连接](/ai/sandboxes/integrations/#set-up-desktop-app-connections)。
以下步骤连接到具有挂载主机工作区的 sandbox。

如果您还没有，请为当前目录创建一个命名的 Codex sandbox：

```console
$ sbx create --name demo codex .
```

确认您可以从终端连接到 sandbox：

```console
$ ssh demo.sbx
```

在 ChatGPT 桌面应用中，打开**设置 > 连接**并手动添加 SSH 连接。输入 sandbox 主机名，例如 `demo.sbx`，作为主机，然后使用远程文件夹选择器来
[选择挂载的工作区](/ai/sandboxes/integrations/#select-the-workspace-folder)作为远程项目。

有关更多连接选项，请参阅 OpenAI 的说明
[连接到 SSH 主机](https://learn.chatgpt.com/docs/remote-connections#connect-to-an-ssh-host)。

## 完全访问仍会提示批准

ChatGPT 独立于 Docker Sandbox 控制 Codex 权限。要在没有 Codex 批准提示的情况下运行命令，请从远程聊天的权限菜单中选择**完全访问**。在**设置 > 通用**下启用**完全访问**仅将该模式添加到权限菜单。它不会更改现有聊天。

如果聊天在显示**完全访问**时继续请求批准，请更新 ChatGPT 桌面应用，然后停止并重新启动活动任务。重新连接后返回的批准提示可能表示
[Codex 远程权限同步问题](https://github.com/openai/codex/issues/29054)。

## 相关内容

- [编辑器和应用集成](/ai/sandboxes/integrations/) — SSH 访问如何工作以及如何设置
- [Codex](/ai/sandboxes/agents/codex) — 在 sandbox 内运行 Codex CLI
