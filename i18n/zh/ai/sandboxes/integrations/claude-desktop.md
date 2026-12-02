---
title: 将 Claude Desktop 连接到 sandbox
description: 通过 SSH 从 Claude Desktop 针对 Docker Sandbox 运行 Claude Code。
---

# 将 Claude Desktop 连接到 sandbox

> **可用性：** 正式发布  
> **要求：** Docker Sandboxes 0.37.0 或更高版本

这些连接说明使用本地 sandbox。有关云端 SSH 设置，请参阅
[使用 SSH 连接](/ai/sandboxes/cloud/usage#connect-with-ssh)。

Claude Desktop 可以通过 SSH 在远程机器上运行 Claude Code。将其指向 sandbox，这样代理就可以在隔离环境中工作，而不是在您的主机上。

> [!NOTE]
> 本页介绍 Claude Desktop 通过 SSH 连接到 sandbox。要直接在 sandbox 内运行 Claude Code CLI，请参阅
> [Claude Code](/ai/sandboxes/agents/claude-code)。

## 前提条件

- 在 Docker Sandboxes 中配置的 Claude 凭据。请参阅
  [Claude Code 身份验证](/ai/sandboxes/agents/claude-code#authentication)。
- 已设置 SSH 访问。请参阅[编辑器和应用集成](/ai/sandboxes/integrations/#enable-ssh-access)。
- 已安装 Claude Desktop。

使用 Claude 代理类型创建的 sandbox。Claude sandbox 模板为远程 Claude Code 会话配置凭据注入和网络访问。您必须在连接前提供凭据。

> [!WARNING]
> Claude Desktop 可以在 OAuth 刷新期间直接将 Anthropic 凭据写入 sandbox。发生这种情况时，请求使用这些凭据而不是代理凭据注入。凭据会暴露在 sandbox 内部，降低隔离保证。

## 连接

有关首次连接时创建的专用 sandbox，请参阅
[设置桌面应用连接](/ai/sandboxes/integrations/#set-up-desktop-app-connections)。
以下步骤连接到具有挂载主机工作区的 sandbox。

如果您还没有，请为当前目录创建一个命名的 Claude sandbox：

```console
$ sbx create --name demo claude .
```

确认您可以从终端连接到 sandbox：

```console
$ ssh demo.sbx
```

在 Claude Desktop 中，在开始会话前打开环境下拉菜单并选择 **+ Add SSH connection**。输入连接名称，并在 **SSH Host** 中输入 sandbox 主机名，例如 `demo.sbx`。将 **SSH Port** 和 **Identity File** 留空，因为托管的 SSH 配置会提供它们。

从环境下拉菜单中选择连接，然后使用远程文件夹选择器来
[选择挂载的工作区](/ai/sandboxes/integrations/#select-the-workspace-folder)。选择器可能最初会打开 `/home/agent`。

有关更多连接选项，请参阅 Claude Desktop 的说明
[SSH 会话](https://code.claude.com/docs/en/desktop#ssh-sessions)。

## 排查令牌刷新后断开的 SSH 连接

当 Anthropic 令牌过期需要刷新时，SSH 连接会断开。要解决此问题，请从主机手动运行 sandbox：

```console
$ sbx run --name <sandbox-name>
```

## 排查 Windows 上的 SSH 连接超时

Claude Desktop 在 Windows 上需要 Git。如果 SSH 连接超时且 Claude Desktop 日志包含 `ProxyCommand error: spawn sh ENOENT`，请安装
[Git for Windows](https://git-scm.com/download/win)。

如果 Git 已安装，请验证 `sh.exe` 在您的 `PATH` 中可用：

```powershell
PS> where.exe sh
```

如果命令找不到 `sh.exe`，请将 Git `bin` 目录添加到您的用户 `Path`。默认目录是 `C:\Program Files\Git\bin`。更新 `Path` 后退出并重新启动 Claude Desktop。

## 相关内容

- [编辑器和应用集成](/ai/sandboxes/integrations/) — SSH 访问如何工作以及如何设置
- [Claude Code](/ai/sandboxes/agents/claude-code) — 在 sandbox 内运行 Claude Code CLI
