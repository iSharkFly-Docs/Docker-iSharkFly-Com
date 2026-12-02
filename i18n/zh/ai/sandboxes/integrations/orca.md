---
title: 将 Orca 连接到 sandbox
description: 通过 SSH 针对 Docker Sandbox 运行 Orca 的编码代理和终端。
---

# 将 Orca 连接到 sandbox

> **可用性：** 正式发布  
> **要求：** Docker Sandboxes 0.37.0 或更高版本

这些连接说明使用本地 sandbox。有关云端 SSH 设置，请参阅
[使用 SSH 连接](/ai/sandboxes/cloud/usage#connect-with-ssh)。

Orca 并行运行编码代理，每个代理在自己的 git 工作树中。Orca 没有专用的 Docker Sandboxes 集成：它将 sandbox 视为普通的 SSH 主机，在其中安装一个小型中继器，并在那里运行代理、终端和 git，而编辑器和差异视图保留在您的主机上。

## 前提条件

- 在 Docker Sandboxes 中为您计划运行的任何 AI 代理配置的模型提供商凭据。请参阅[配置代理凭据](/ai/sandboxes/integrations/#configure-agent-credentials)。
- 已设置 SSH 访问。请参阅[编辑器和应用集成](/ai/sandboxes/integrations/#enable-ssh-access)。
- 已安装 Orca。

Orca 的远程终端需要 `node-pty`，它仅为 macOS 和 Windows 提供预构建的二进制文件。在 Linux sandbox 上，它从源代码编译，该构建需要 C++ 编译器。Docker 提供的模板包含编译器，因此从模板创建的 sandbox 已准备好连接。

从没有编译器的自定义[基础镜像](/ai/sandboxes/customize/author/base-images)构建的 sandbox 仍然可以连接，文件、git 和编辑器都可以工作，但远程终端无法启动。将工具链添加到镜像，或在运行的 sandbox 中安装，直到您可以这样做：

```console
$ sbx exec <sandbox> -- sudo apt-get update
$ sbx exec <sandbox> -- sudo DEBIAN_FRONTEND=noninteractive apt-get install -y build-essential
```

## 连接

确认您可以从终端连接到 sandbox：

```console
$ ssh demo.sbx
```

1. 在 Orca 中，打开 **Settings → SSH** 并选择 **Add Target**。
2. 输入 sandbox 主机名，例如 `demo.sbx`，作为主机，`_default_user_` 作为用户名。保持默认端口并将身份文件留空。
3. 选择 **Test** 检查连接，然后选择 **Save**。
4. 创建工作树并在 **Run on** 下选择 sandbox。

首次连接会在 sandbox 内安装 Orca 的中继器，因此可能需要一些时间。之后的连接会更快。

`_default_user_` 是 `sbx setup ssh` 写入的托管 SSH 配置中的保留用户名。它告诉守护进程以 sandbox 镜像的默认用户运行。任何其他用户名都被字面理解为 sandbox 内的用户。

## 运行代理

Orca 启动您为工作树选择的代理；sandbox 不会为您启动代理。Orca 为新启动预填每个代理的权限绕过标志，例如 Claude Code 的 `--dangerously-skip-permissions`，这与 `sbx run` 启动相同代理的方式相同。

Orca 只提供它在连接的主机上找到已安装的代理，因此使用您计划驱动的代理创建 sandbox：

```console
$ sbx create --name demo claude .
```

凭据保留在您的主机上。如果您将它们存储为[凭据](/ai/sandboxes/configuration/credentials)，当代理发出请求时，sandbox 代理会注入它们，因此代理可以进行身份验证，而值永远不会进入 sandbox。

## 相关内容

- [编辑器和应用集成](/ai/sandboxes/integrations/) — SSH 访问如何工作以及如何设置
