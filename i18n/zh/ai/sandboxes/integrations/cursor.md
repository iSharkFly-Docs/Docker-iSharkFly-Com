---
title: 将 Cursor 连接到 sandbox
description: 使用 Cursor 的 Remote - SSH 支持在 Docker Sandbox 内进行开发。
---

# 将 Cursor 连接到 sandbox

> **可用性：** 正式发布  
> **要求：** Docker Sandboxes 0.37.0 或更高版本

这些连接说明使用本地 sandbox。有关云端 SSH 设置，请参阅
[使用 SSH 连接](/ai/sandboxes/cloud/usage#connect-with-ssh)。

Cursor 基于 VS Code 构建，因此它以相同的方式连接到 sandbox，使用 Remote - SSH。您的编辑器保留在主机上，而文件、终端和扩展在隔离的 sandbox 中运行。

> [!NOTE]
> 本页介绍 Cursor 编辑器通过 SSH 连接到 sandbox。要在 sandbox 内运行 Cursor 代理 CLI，请参阅
> [Cursor 代理](/ai/sandboxes/agents/cursor)。

## 前提条件

- 在 Docker Sandboxes 中为您计划运行的任何 AI 代理配置的模型提供商凭据。请参阅[配置代理凭据](/ai/sandboxes/integrations/#configure-agent-credentials)。
- 已设置 SSH 访问。请参阅[编辑器和应用集成](/ai/sandboxes/integrations/#enable-ssh-access)。
- 已安装 Cursor 的 Remote - SSH 支持。

## 连接

确认您可以从终端连接到 sandbox：

```console
$ ssh demo.sbx
```

1. 打开命令面板并运行 **Remote-SSH: Connect to Host**。
2. 手动输入 sandbox 主机名 `<name>.sbx`。
3. Cursor 会打开一个连接到 sandbox 的新窗口。使用远程文件夹选择器来[选择挂载的工作区](/ai/sandboxes/integrations/#select-the-workspace-folder)。

## 注意事项

- 首次连接会在 sandbox 内安装编辑器服务器，因此可能需要一些时间。之后的连接会更快。

## 相关内容

- [编辑器和应用集成](/ai/sandboxes/integrations/) — SSH 访问如何工作以及如何设置
- [Cursor 代理](/ai/sandboxes/agents/cursor) — 在 sandbox 内运行 Cursor CLI
