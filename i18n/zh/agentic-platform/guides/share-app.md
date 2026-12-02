---
title: 从云沙箱共享应用程序
description: 在云沙箱中构建公共示例，共享其 HTTPS URL，并在完成后关闭端口。
---

# 从云沙箱共享应用程序

在云沙箱中运行欢迎使用 Docker 应用程序，并共享预览，无需在计算机上设置项目。

## 开始之前

你需要一个浏览器和一个有效的 [Docker 智能代理平台订阅](/agentic-platform/signup#activate-cloud-access)。此公共示例不需要 GitHub 令牌、模型 API 密钥或 MCP 工具。使用非敏感数据：预览 URL 是公开的，Docker 帐户身份验证不会保护它。在共享私有内容或更改数据的操作之前，请为你的应用程序添加身份验证。

在沙箱运行期间（包括在你断开连接时），Docker 会计费计算费用。在启动之前查看计算价格和计时器。选择**停止**作为超时操作以保留文件；**删除**会删除它们。已停止的应用程序无法为访问者提供服务。请参阅[沙箱生命周期](/agentic-platform/sandboxes#manage-the-lifecycle)。

## 启动 shell

1. 打开[控制台](https://agentic-platform.docker.com/)并选择 **+ 新建沙箱**。
2. 选择 **shell** 工具包。取消选择保存的凭证和 MCP 工具。
3. 选择**平衡**以访问 GitHub、Docker Hub 和 npm。取消选择**开放**（如果已选择）；将其与平衡组合不会限制开放的访问。
4. 查看计算大小、**运行时长**和**时间到期时**操作，然后选择**运行**。

浏览器终端在沙箱内打开一个 Bash shell。本地文件不会挂载到那里。如果你的帐户应用了其他限制，请参阅[网络策略](/agentic-platform/policies)。

## 构建和运行示例

在沙箱终端中，将公共项目克隆到沙箱文件系统中：

```console
$ git clone https://github.com/docker/welcome-to-docker.git project
$ cd project
$ docker build -t welcome-to-docker .
$ docker run -d --name welcome-to-docker -p 3000:3000 welcome-to-docker
```

构建应该成功完成，最后一个命令应该返回一个容器 ID。检查正在运行的容器：

```console
$ docker ps --filter name=welcome-to-docker
```

预期容器在沙箱中运行，端口 `3000` 已发布。仅此容器端口映射不会创建公共云 URL。

## 打开并共享预览

1. 在沙箱详细信息页面上，选择**连接**。
2. 在**通过端口连接**下，输入 `3000` 并选择**打开端口**。
3. 在未登录到 Docker 的单独私人浏览器会话中打开生成的 HTTPS URL。预期看到欢迎使用 Docker 应用程序。
4. 仅在检查页面并确认它不包含私有数据后才共享 URL。拥有 URL 的任何人都可以访问公开的应用程序。

服务在沙箱内运行。关闭浏览器会使其保持运行状态，直到你停止它或计时器操作生效。

## 撤销访问并保存工作

使用**连接**中端口 `3000` 旁边的关闭操作。在单独的浏览器会话中，重新加载 URL 并确认应用程序不再可访问。如果撤销未成功，请勿进一步共享 URL；停止沙箱并在继续之前进行调查。

在沙箱终端中停止容器：

```console
$ docker stop welcome-to-docker
```

项目保留在 `/home/agent/workspace/project`。要将更改保留在沙箱外部，请[复制文件](/ai/sandboxes/cloud/usage#transfer-files)或使用适当范围的 [GitHub 凭证](/agentic-platform/secrets#github-credential)将它们推送到你控制的仓库。在删除沙箱之前验证你保存的副本；文件不会自动同步。

## 清理

在**沙箱**中，暂停沙箱并确认其暂停状态以停止计算费用，同时保留文件。恢复会以原始持续时间启动一个新的计时器。在保存你需要的任何内容后删除沙箱；删除会删除仅存储在那里的文件。

有关 CLI 端口控件、计时器和文件传输，请参阅[使用云沙箱](/ai/sandboxes/cloud/usage)。
