---
title: 将 T3 Code 连接到 sandbox
description: 通过 SSH 针对 Docker Sandbox 运行 T3 Code。
---

# 将 T3 Code 连接到 sandbox

> **可用性：** 正式发布  
> **要求：** Docker Sandboxes 0.37.0 或更高版本

这些连接说明使用本地 sandbox。有关云端 SSH 设置，请参阅
[使用 SSH 连接](/ai/sandboxes/cloud/usage#connect-with-ssh)。

T3 Code 的 SSH 集成让桌面应用可以在 sandbox 内驱动编码代理。T3 Code 没有专用的 Docker Sandboxes 集成——它将 sandbox 视为普通的 SSH 主机，连接到它，并在内部启动一个 T3 服务器，该服务器通过隧道返回到应用。

## 前提条件

- 在 Docker Sandboxes 中为您计划运行的任何 AI 代理配置的模型提供商凭据。请参阅[配置代理凭据](/ai/sandboxes/integrations/#configure-agent-credentials)。
- 已设置 SSH 访问。请参阅[编辑器和应用集成](/ai/sandboxes/integrations/#enable-ssh-access)。
- 已安装 T3 Code。

首次连接会在 sandbox 中安装 T3 服务器。`t3` 为 Linux 提供预构建的原生模块，因此不需要编译，但这些二进制文件链接到 `libatomic1`。Docker 提供的模板包含它。

[`t3code` 套件](https://github.com/docker/sbx-kits-contrib/tree/main/t3code)更进一步：它在创建 sandbox 时安装 `t3` npm 包，如果基础镜像缺少 `libatomic1` 也会安装，因此首次连接启动的服务器已经存在。将其与任何提供 Node.js 18 或更高版本的代理基础镜像配对，所有标准代理模板都是这样：

```console
$ sbx run claude --kit docker.io/sbx/t3code-kit:latest
```

从没有 `libatomic1` 的自定义[基础镜像](/ai/sandboxes/customize/author/base-images)构建的 sandbox 需要在首次连接前安装它，除非您应用上面的套件，它会为您安装：

```console
$ sbx exec <sandbox> -- sudo apt-get update
$ sbx exec <sandbox> -- sudo DEBIAN_FRONTEND=noninteractive apt-get install -y libatomic1
```

验证它已就位：

```console
$ sbx exec <sandbox> -- sh -lc 'ldconfig -p | grep libatomic.so.1'
```

## 连接

确认您可以从终端连接到 sandbox：

```console
$ ssh demo.sbx
```

在 T3 Code 中，添加 SSH 环境并输入 sandbox 主机名，例如 `demo.sbx`，作为主机。首次连接会在 sandbox 内安装 T3 服务器，除非 `t3code` 套件已预装，因此可能需要一些时间。之后的连接会更快。

然后添加新项目，从列表中选择 SSH 环境，并[选择挂载的工作区](/ai/sandboxes/integrations/#select-the-workspace-folder)作为 sandbox 内的项目目录。

## 排查服务器永远无法就绪的问题

T3 Code 可能无法连接，显示类似以下的错误，此处为了可读性进行了换行。它将连接失败与 sandbox 内 npm 的安装输出合并到单个错误对话框中：

```text
Could not prepare the SSH environment: ... SshCommandError: Connecting to
sandbox "sandboxes"… Remote T3 server did not become ready on
127.0.0.1:3773. npm WARN EBADENGINE Unsupported engine { package:
'ini@7.0.0', required: { node: '^22.22.2 || ^24.15.0 || >=26.0.0' },
current: { node: 'v22.22.1', npm: '9.2.0' } }
```

`npm WARN EBADENGINE` 行是关于传递依赖 `ini` 的警告，与失败是分开的：npm 仅在设置 `engine-strict` 时强制执行引擎要求，默认情况下是关闭的，因此仅此警告仍然允许安装继续。

最常见的原因是缺少共享库和磁盘已满。手动安装 `t3` 并运行它以区分它们：

```console
$ sbx exec <sandbox> -- sh -lc \
  'rm -rf /tmp/t3probe && mkdir -p /tmp/t3probe && cd /tmp/t3probe \
   && npm init -y >/dev/null && npm install t3@latest 2>&1 | tail -20 \
   && ./node_modules/.bin/t3 --version'
```

缺少 `libatomic1` 会让安装完成，但留下一个无法启动的二进制文件：

```text
node_modules/@t3code/t3-linux-x64/t3: error while loading shared libraries:
libatomic.so.1: cannot open shared object file: No such file or directory
```

按照[前提条件](#prerequisites)中的说明安装它。

磁盘已满会导致安装本身失败，显示 `ENOSPC`：

```text
npm ERR! code ENOSPC
npm ERR! nospc ENOSPC: no space left on device
```

检查可用磁盘空间：

```console
$ sbx exec <sandbox> -- df -h /
```

sandbox 可能同时存在两个问题。修复一个仍然会留下相同的顶级错误，因此在确定 sandbox 已准备好之前，请检查库和磁盘空间。根据需要释放空间或安装 `libatomic1`，然后重新连接。

## 排查 `turn/setPermissionMode failed`

如果您的组织使用策略文件管理 Claude Code，本地 T3 Code 线程可能无法启动，显示 `turn/setPermissionMode failed`。T3 Code 的默认运行时模式是完全访问，对应 Claude Agent SDK 的 `bypassPermissions` 模式。禁用该模式的托管策略会拒绝该请求。

在 macOS 上，检查这是否适用于您：

```console
$ cat "/Library/Application Support/ClaudeCode/managed-settings.json"
```

如果 `permissions.disableBypassPermissionsMode` 设置为 `disable`，请将 T3 Code 切换到不同的运行时模式，例如 Supervised、Auto-accept edits 或 Auto，然后启动新线程。权限模式在线程启动时捕获一次，因此在已失败的线程中切换模式不会恢复它。

此限制适用于运行 Claude Code 的主机，而不是 sandbox。连接到 sandbox 的线程不受主机托管策略的约束，因此完全访问在那里正常工作。

## 相关内容

- [编辑器和应用集成](/ai/sandboxes/integrations/) — SSH 访问如何工作以及如何设置
