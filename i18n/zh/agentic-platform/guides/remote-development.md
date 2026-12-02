---
title: 在云沙箱中远程开发
description: 通过 SSH 将 VS Code 或 Cursor 连接到云沙箱，编辑和预览示例，并保存你的工作。
---

# 在云沙箱中远程开发

在你的计算机上使用 VS Code 或 Cursor 时，将项目文件和开发工具保留在云沙箱中。

## 开始之前

你需要一个有效的 [Docker 智能代理平台订阅](/agentic-platform/signup#activate-cloud-access)、[Docker Sandboxes CLI](/ai/sandboxes/install) 版本 0.45.0 或更高版本、SSH 客户端以及 VS Code 或 Cursor。公共示例不需要 GitHub 令牌或模型 API 密钥。在 CLI 和控制台中使用相同的 Docker 帐户。

你的编辑器窗口在本地运行。项目文件、终端命令和编辑器的远程服务器在沙箱内运行。文件不会同步到你的计算机。即使编辑器断开连接，沙箱运行时 Docker 也会计费计算费用。

## 创建远程项目

1. 打开[控制台](https://agentic-platform.docker.com/)并选择 **+ 新建沙箱**。
2. 选择 **shell**，取消选择保存的凭证和 MCP 工具，并选择**开放**以便编辑器可以下载其远程服务器和依赖项。开放允许不受限制的出站网络访问；在这里将其与公共示例和无保存凭证一起使用。
3. 查看计算价格和计时器。在**时间到期时**下选择**停止**以保留文件，然后选择**运行**。
4. 在沙箱的浏览器终端中，克隆示例：

   ```console
   $ git clone https://github.com/docker/welcome-to-docker.git project
   ```

预期 `/home/agent/workspace/project` 包含示例源代码和 Dockerfile。本地工作区不会挂载到云沙箱中。

## 配置和测试 SSH

在你计算机上的终端中，运行：

```console
$ sbx login
$ sbx --cloud setup ssh
$ sbx --cloud ls
```

从列表中复制沙箱的 `sbx_` 前缀 ID，然后测试连接：

```console
$ ssh <SANDBOX_ID>@sbx_cloud
$ ls /home/agent/workspace/project
$ exit
```

预期在沙箱内看到 shell 和项目文件。`exit` 会将你返回到计算机。使用 ID 而不是沙箱的显示名称进行 SSH。有关代理故障排除，请参阅[使用 SSH 连接](/ai/sandboxes/cloud/usage#connect-with-ssh)。

## 连接你的编辑器

选择适合你的编辑器的说明：

- 在 VS Code 中，安装 [Remote - SSH 扩展](https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.remote-ssh)。打开命令面板并运行 **Remote-SSH: Connect to Host**。
- 在 Cursor 中，安装其 Remote - SSH 支持。打开命令面板并运行 **Remote-SSH: Connect to Host**。

使用你测试过的 ID 输入 `<SANDBOX_ID>@sbx_cloud`。在远程窗口中，打开 `/home/agent/workspace/project`。第一次连接会在沙箱内安装编辑器的服务器。预期编辑器显示远程连接和你通过 SSH 列出的相同项目文件。

有关本地沙箱集成，请参阅单独的 [VS Code](/ai/sandboxes/integrations/vscode) 和 [Cursor](/ai/sandboxes/integrations/cursor) 页面。

## 远程编辑和预览

在远程编辑器中，在应用程序源代码中找到一个可见的标题，更改其文本并保存文件。在编辑器的远程终端中，构建并运行：

```console
$ cd /home/agent/workspace/project
$ docker build -t welcome-to-docker .
$ docker run -d --name welcome-to-docker -p 3000:3000 welcome-to-docker
```

在控制台中，选择**连接**，在**通过端口连接**下输入 `3000`，然后选择**打开端口**。打开生成的 HTTPS URL，预期看到你更改的标题。此 URL 是公开的：Docker 帐户身份验证不会保护它。对于私有内容，请使用非敏感数据和应用程序身份验证。在检查预览后在**连接**中关闭端口，并重新加载 URL 以验证应用程序不再可访问。

## 重新连接并保留你的工作

关闭远程编辑器窗口，然后使用相同的主机条目再次连接并打开相同的目录。预期你保存的更改仍然存在。断开连接不会暂停沙箱。如果计时器停止了它，请在重新连接之前在控制台中恢复它；检查新的计时器，并在需要时重新启动工作负载。

从你计算机上的终端，将项目复制出来：

```console
$ sbx --cloud cp <SANDBOX_ID>:/home/agent/workspace/project ./cloud-project
```

检查复制的源代码并确认你的编辑存在。或者，提交并推送到你控制的仓库。在启动该工作流程的沙箱之前，配置具有所需仓库权限的 [GitHub 凭证](/agentic-platform/secrets#github-credential)。

## 清理

在**沙箱**中，暂停沙箱并确认其暂停状态以停止计算费用并保留文件。恢复的沙箱会获得具有原始持续时间的新计时器。一旦验证了保存的副本，如果不再需要，请删除沙箱。删除会删除远程文件和编辑器服务器。请参阅[生命周期操作](/agentic-platform/sandboxes#manage-the-lifecycle)。
