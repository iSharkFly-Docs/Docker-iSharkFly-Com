---
title: Gordon
description: Docker 工作流的 AI 助手 - 执行任务、调试问题并通过智能辅助管理容器
---

# Gordon

> **要求：** Docker Desktop [4.74.0](/desktop/release-notes#4740) 或更高版本

Gordon 是一个 AI 驱动的助手，可以对您的 Docker 工作流执行操作。
它分析您的环境，提出解决方案，并在您的许可下执行命令。

## 探索文档

- [Docker Desktop](/ai/gordon/how-to/docker-desktop)：使用 Gordon 在 Docker Desktop 中操作容器。
- [CLI](/ai/gordon/how-to/cli)：通过 `docker ai` 命令在终端中使用 Gordon。
- [权限](/ai/gordon/how-to/permissions)：配置 Gordon 执行操作的审批方式。
- [配置工具](/ai/gordon/how-to/configure-tools)：配置 Gordon 可以使用的工具。
- [使用场景](/ai/gordon/use-cases)：探索可以与 Gordon 一起完成的 Docker 任务。
- [使用限制](/ai/gordon/usage-limits)：了解 Gordon 的计划限制。

## Gordon 的功能

Gordon 可以帮助您完成 Docker 任务：

- 解释 Docker 概念和命令
- 搜索 Docker 文档和网络资源以获取解决方案
- 按照最佳实践编写和修改 Dockerfile
- 通过读取日志并提出修复方案来调试容器故障
- 管理容器、镜像、卷和网络

Gordon 在执行之前会提议每个操作。由您决定批准哪些操作。

## 使用 Gordon 的场景

Gordon 可以在四个场景中使用：

- 从 Docker Desktop 侧边栏打开 Gordon 视图，在您的批准下运行 Docker 命令。
  参见[在 Docker Desktop 中使用 Gordon](/ai/gordon/how-to/docker-desktop)。
- 在终端中运行 `docker ai` 以从命令行使用完整的助手功能。
  参见[通过 CLI 使用 Gordon](/ai/gordon/how-to/cli)。
- 在 [hub.docker.com](https://hub.docker.com) 的任何仓库页面上选择 Gordon 图标，
  询问有关仓库镜像、标签和元数据的问题。可以切换到 Docker Desktop 执行操作。
- 在 [docs.docker.com](/) 的任何页面上选择 Gordon 图标来询问 Docker 问题。

Gordon 免费使用，有使用配额限制。Docker Desktop 和 CLI 的使用会计入您的 Docker 账户
[使用限制](/ai/gordon/usage-limits)。Docker Hub 和 docs.docker.com 上的 Gordon
不需要 Docker 账户或 Docker Desktop 安装。它有自己的共享公共使用限制，
不会访问您的 Docker 环境。

## 开始使用

### 前提条件

开始之前：

- Docker Desktop 4.74 或更高版本
- 登录您的 Docker 账户

> [!NOTE]
> 对于已登录的 Docker 用户，Gordon 默认启用。如果您的账户属于
> 拥有 Business 订阅的组织，访问需要两个额外步骤：
>
> 1. 联系 Docker 支持为您的组织激活 Gordon。Docker 将在激活完成后确认。
> 2. 确认后，组织管理员必须通过
>    [设置管理](/desktop/enterprise/hardened-desktop/settings-management/)启用 Gordon。
>    将**启用 Gordon**设置为**已启用**或**始终启用**。确保满足所有
>    设置管理的前提条件，以便设置在 Docker Desktop 客户端上生效。

### 快速开始

<Tabs :tabs="[{label:'Docker Desktop',value:'Docker Desktop'},{label:'CLI',value:'CLI'}]">

<TabItem value="Docker Desktop">

1. 打开 Docker Desktop。
2. 在侧边栏中选择 **Gordon**。
3. 选择您的项目目录。
4. 输入问题："哪些容器正在运行？"

   ![Gordon 在 Docker Desktop 中运行](/assets/ai/gordon/images/gordon_gui.avif)

5. 查看 Gordon 提议的操作并批准。

</TabItem>

<TabItem value="CLI">

1. 打开终端并运行：

   ```console
   $ docker ai
   ```

   这将打开 Gordon 的终端用户界面（TUI）。

2. 输入问题："哪些容器正在运行？"然后按 <kbd>Enter</kbd>。

   ![Gordon 在终端中运行](/assets/ai/gordon/images/gordon_tui.avif)

3. 查看 Gordon 提议的操作，输入 `y` 批准。

</TabItem>

</Tabs>

### 权限

默认情况下，Gordon 在执行操作之前会请求批准。您可以批准单个操作，
也可以允许当前会话的所有操作。

![Gordon 权限请求](/assets/ai/gordon/images/gordon_permissions_prompt.avif)

每个会话的权限都会重置。要配置默认权限或启用自动批准模式，
请参阅[权限](/ai/gordon/how-to/permissions)。

### 试试这些示例

容器检查：

```console
$ docker ai "显示我的 nginx 容器的日志"
```

Dockerfile 审查：

```console
$ docker ai "审查我的 Dockerfile 是否符合最佳实践"
```

镜像管理：

```console
$ docker ai "列出我的本地镜像及其大小"
```
