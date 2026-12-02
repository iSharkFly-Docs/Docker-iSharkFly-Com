---
title: 将 VS Code 连接到 sandbox
description: 使用 VS Code Remote - SSH 在 Docker Sandbox 内进行开发。
---

# 将 VS Code 连接到 sandbox

> **可用性：** 正式发布  
> **要求：** Docker Sandboxes 0.37.0 或更高版本

这些连接说明使用本地 sandbox。有关云端 SSH 设置，请参阅
[使用 SSH 连接](/ai/sandboxes/cloud/usage#connect-with-ssh)。

使用 Remote - SSH 扩展打开一个在 sandbox 内运行的 VS Code 窗口。您的编辑器保留在主机上，而文件、终端和扩展在隔离的 sandbox 中运行。

## 前提条件

- 在 Docker Sandboxes 中为您计划运行的任何 AI 代理配置的模型提供商凭据。请参阅[配置代理凭据](/ai/sandboxes/integrations/#configure-agent-credentials)。
- 已设置 SSH 访问。请参阅[编辑器和应用集成](/ai/sandboxes/integrations/#enable-ssh-access)。
- 在 VS Code 中安装了 [Remote - SSH](https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.remote-ssh) 扩展 (`ms-vscode-remote.remote-ssh`)。

## 连接

确认您可以从终端连接到 sandbox：

```console
$ ssh demo.sbx
```

在 VS Code 中，打开命令面板并运行 **Remote-SSH: Connect to Host...**。
手动输入 sandbox 主机名，例如 `demo.sbx`。VS Code 连接后，使用远程文件夹选择器来
[选择挂载的工作区](/ai/sandboxes/integrations/#select-the-workspace-folder)。

有关更多连接选项，请参阅 VS Code 的说明
[连接到远程主机](https://code.visualstudio.com/docs/remote/ssh#_connect-to-a-remote-host)。

## 注意事项

- 首次连接会在 sandbox 内安装 VS Code 服务器，因此可能需要一些时间。之后的连接会更快。

### macOS 上的重连循环

受影响版本的 VS Code 可能会在 macOS 上进入无限重连循环。如果发生这种情况，请在 VS Code 用户设置中将 `remote.SSH.useLocalServer` 设置为 `false`：

```json
{
  "remote.SSH.useLocalServer": false
}
```

有关详细信息，请参阅
[microsoft/vscode-remote-release#11672](https://github.com/microsoft/vscode-remote-release/issues/11672)。

### SSH 主机密钥验证失败

VS Code 在您添加 SSH 主机后，可能会在 SSH 配置中留下重复或格式错误的托管块。如果 VS Code 连接报告 `KnownHostsCommand` 错误或 `Host key verification failed`，请删除 `# >>> docker sandboxes (managed) >>>` 和 `# <<< docker sandboxes (managed) <<<` 之间的所有 SSH 配置块，包括两个分隔符注释。

然后重新生成托管块：

```console
$ sbx setup ssh
```

从 VS Code 重新连接到 sandbox。

## 相关内容

- [编辑器和应用集成](/ai/sandboxes/integrations/) — SSH 访问如何工作以及如何设置
