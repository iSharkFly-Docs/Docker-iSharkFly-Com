---
title: 编辑器和应用集成
description: 通过 SSH 将编辑器和桌面应用连接到 Docker Sandbox。
---

# 编辑器和应用集成

> **可用性：** 正式发布  
> **要求：** Docker Sandboxes 0.37.0 或更高版本

这些集成使用本地 sandbox SSH 访问。云端 sandbox 使用不同的 SSH 配置和地址：请参阅
[使用 SSH 连接](/ai/sandboxes/cloud/usage#connect-with-ssh)。

您可以通过 SSH 将外部编辑器或桌面应用连接到正在运行的 sandbox。这让您可以使用已经熟悉的工具——VS Code、Cursor、Claude Desktop 等——同时代码在隔离的 sandbox 中运行、构建和执行，而不是在主机上。

每个 sandbox 可通过 `<name>.sbx` 访问，其中 `<name>` 是 sandbox 名称。
SSH 设置完成后，`<name>.sbx` 的行为与任何其他 SSH 主机相同，因此任何支持通过 SSH 进行远程开发的工具都可以连接到它。

## 前提条件

- 已安装并登录 `sbx` CLI。请参阅[快速开始](/ai/sandboxes/get-started)。
- SSH 客户端。macOS 和大多数 Linux 发行版都包含 OpenSSH。在 Windows 上，请安装 OpenSSH 客户端。
- 您要连接的编辑器或应用，并已安装其远程 SSH 支持。

## 配置代理凭据

在设置运行 AI 代理的集成之前，请在 Docker Sandboxes 中为该代理配置模型提供商凭据。通过 SSH 连接编辑器或桌面应用不会向 sandbox 提供凭据。
使用[存储的密钥](/ai/sandboxes/configuration/credentials#stored-secrets)存储 API 密钥，或完成代理支持的 OAuth 登录流程。有关身份验证说明，请参阅
[代理页面](/ai/sandboxes/agents/)。

## 启用 SSH 访问

运行 SSH 设置命令：

```console
$ sbx setup ssh
```

如果需要，该命令会启动 Docker Sandboxes 守护进程并配置您的 SSH 客户端。升级 CLI 后，请重新运行此命令以刷新生成的 SSH 配置。

## 设置桌面应用连接

在 macOS 和 Windows 上，Docker Sandboxes 可以为 ChatGPT 和 Claude Desktop 添加连接，在首次使用时创建专用 sandbox。此工作流使用 sandbox 内部的工作区。要直接使用挂载的主机项目，请[创建 sandbox](#create-or-identify-a-sandbox) 并连接到其主机名。

此设置需要 Docker Sandboxes v0.48.0 或更高版本。至少启动每个已安装的应用一次，然后在运行以下命令前退出应用：

```console
$ sbx setup ssh --auto-create
```

设置会将以下连接添加到应用并配置其 SSH 主机名。当使用这些连接时会创建 sandbox。

| 应用 | 连接名称 | SSH 主机名 | Sandbox 名称 |
| --- | --- | --- | --- |
| ChatGPT | Docker Sandbox (Codex) | `codex.sbx` | `ssh-codex` |
| Claude Desktop | Docker Sandbox (Claude) | `claude.sbx` | `ssh-claude` |

重新打开每个应用并选择其添加的连接。首次连接会创建相应的 sandbox。之后的连接会重用该 sandbox 及其文件，如果已停止则会启动它。

这些 sandbox 没有挂载主机工作区。在 sandbox 内克隆您的项目，并在应用的远程文件夹选择器中选择其目录。更改会保留在 sandbox 内，直到您将它们推送到远程仓库或复制出来。

使用 `sbx rm` 移除 sandbox 会保留应用连接可用。下次连接会创建一个替代 sandbox，但不会恢复已删除的文件。

如果设置报告某个应用正在运行，请退出它并重新运行 `sbx setup ssh`。如果缺少 Docker 或代理身份验证，设置还会提供登录指导。

### 移除桌面应用连接

退出 ChatGPT 和 Claude Desktop，然后运行：

```console
$ sbx setup ssh remove
```

这会移除托管的 SSH 配置和应用连接。它会保留现有 sandbox 的运行或停止状态不变。如果不再需要，请使用 `sbx rm` 单独移除 sandbox。

## 创建或识别 sandbox

要使用 sandbox 名称作为 `<name>.sbx` 进行连接，请先创建 sandbox。
ChatGPT 和 Claude Desktop 还支持[在首次连接时创建专用 sandbox](#set-up-desktop-app-connections)。
要为当前目录创建一个命名的 shell sandbox：

```console
$ sbx create --name demo shell .
```

要识别现有 sandbox，请列出您的 sandbox：

```console
$ sbx ls
```

## 通过 SSH 连接到 sandbox

使用带有 `.sbx` 后缀的 sandbox 名称。例如，要连接到名为 `demo` 的 sandbox：

```console
$ ssh demo.sbx
```

## 选择工作区文件夹

将应用连接到 sandbox 会选择远程环境，但可能不会自动打开主工作区。初始文件夹取决于客户端。交互式 SSH shell 在 sandbox 工作区中启动，与 `sbx exec` 匹配。编辑器的远程文件夹选择器可能会打开 sandbox 用户的主目录 `/home/agent`。请在编辑器中明确选择预期的文件夹，而不是依赖其初始位置。

在远程文件夹选择器中，选择 sandbox 内工作区的路径。
从 `/Users/bob/src/my-project` 挂载的工作区默认使用相同的路径。自定义挂载目标如 `/workspace/data` 是在编辑器中打开的路径。

Docker 提供的代理模板对于无挂载 sandbox 使用 `/home/agent/workspace` 作为工作区文件夹。

## 连接特定工具

- [VS Code](/ai/sandboxes/integrations/vscode)
- [Cursor](/ai/sandboxes/integrations/cursor)
- [Claude Desktop](/ai/sandboxes/integrations/claude-desktop)
- [ChatGPT](/ai/sandboxes/integrations/chatgpt)
- [T3 Code](/ai/sandboxes/integrations/t3-code)
- [Orca](/ai/sandboxes/integrations/orca)

## SSH 连接工作原理

### 托管的 SSH 配置

`sbx setup ssh` 写入托管的 SSH 配置，并向您的 SSH 配置添加 `Include`：在 macOS 和 Linux 上是 `~/.ssh/config`，在 Windows 上是 `%USERPROFILE%\.ssh\config`。在 macOS 和 Linux 上，生成的配置块类似于以下内容（路径取决于您的安装）：

```text
# >>> docker sandboxes (managed) >>>
Match originalhost "*.sbx,!*'*"
    User _default_user_
    ProxyCommand "sbx" ssh proxy '%n'
    IdentityAgent none
    IdentityFile /dev/null
    IdentitiesOnly yes
    ControlMaster no
    ControlPath none
    UserKnownHostsFile "~/.ssh/sbx_known_hosts"
    KnownHostsCommand "sbx" ssh known-hosts %H
    StrictHostKeyChecking yes
# <<< docker sandboxes (managed) <<<
```

您不需要手动编辑此块。其关键条目的工作原理如下：

- `Match originalhost "*.sbx,!*'*"` 选择在 SSH 命令行中输入的 sandbox 主机名，并排除包含单引号的名称。
- 在配置集成时手动输入主机名，例如 `demo.sbx`。列出 `Host` 条目的主机选择器不会列出这些 `Match` 块。
- `User _default_user_` 告诉守护进程使用 sandbox 镜像的默认用户，因此您的主机用户名永远不会被发送。

### 连接和身份验证

连接不使用网络端口或 SSH 密钥：

- `ProxyCommand` 通过其本地套接字（macOS 和 Linux 上的 Unix 域套接字，Windows 上的命名管道）将 SSH 流中继到守护进程。
- 仅当您有活动的 Docker 登录时，守护进程才会接受连接。身份验证与您的登录绑定，而不是存储的密钥。
- 每次连接都会验证主机密钥，因此轮换的守护进程密钥永远不会触发主机密钥不匹配。

由于 SSH 在守护进程处终止，因此 sandbox 内部没有运行 SSH 服务器。
对于普通的 `<name>.sbx` 连接，请先创建 sandbox。
[桌面应用连接](#set-up-desktop-app-connections)会在首次使用时创建其专用 sandbox。如果 sandbox 已停止，连接会自动启动它。

### 环境变量

SSH 连接不会将客户端环境变量转发到 sandbox 中。
守护进程会确认 SSH 环境请求以保持兼容性，但会忽略其名称和值。

### 端口转发

SSH 客户端可以使用本地端口转发，使在 sandbox 回环接口上监听的服务在主机上可用。例如，远程开发客户端可以将 sandbox 中的 `127.0.0.1:4321` 映射到主机上的 `127.0.0.1:55565`，自动选择可用的主机端口。
流量通过 SSH 连接传递，而不是发布的 Docker 端口。

sandbox 守护进程仅接受转发到 sandbox 中回环地址的连接，包括 `localhost`、`127.0.0.0/8` 和 `::1`。SSH 客户端选择主机上监听器的绑定地址。绑定到 `127.0.0.1` 或 `::1` 的监听器只能从主机访问。配置为绑定到非回环地址的客户端可以使转发的服务从其他机器可访问，这取决于主机的网络和防火墙配置。
