---
title: 本地 Docker 沙盒快速开始
description: 配置代理凭证并完成您的第一个本地 Docker 沙盒会话。
---

# 本地 Docker 沙盒快速开始

本演练使用本地沙盒。有关云凭证和第一个云会话，请参阅[云沙盒快速开始](/ai/sandboxes/cloud/#get-started)。

Docker 沙盒在隔离的微虚拟机沙盒中运行 AI 编程代理。每个沙盒都有自己的 Docker 守护进程、文件系统和网络——代理可以构建容器、安装软件包和修改文件，而无需访问您共享之外的主机资源。

本页将引导您完成第一个会话：在沙盒中运行代理，了解沙盒如何隔离它，控制它可以在网络上访问什么，并清理。

## 前提条件

- [安装 `sbx` CLI](/ai/sandboxes/install) 并登录 Docker
- 为您要使用的代理配置身份验证方法。大多数代理需要其模型提供商的 API 密钥。有关特定提供商的说明，请参阅[代理页面](/ai/sandboxes/agents/)。

## 验证您的代理

对于使用 Claude 订阅（Max、Team 或 Enterprise）的 Claude Code，不需要预先设置——使用沙盒内的 `/login` 命令通过 OAuth 登录。会话令牌保留在主机上，永远不会存储在沙盒内。

如果您更喜欢使用 API 密钥进行身份验证，请参阅[凭证](/ai/sandboxes/configuration/credentials)了解如何使用 `sbx secret set` 存储密钥。

要让代理访问 GitHub 以创建拉取请求或与仓库交互：

```console
$ sbx secret set github --command 'gh auth token'
```

## 运行您的第一个沙盒

选择一个项目目录并使用 [`sbx run`](/reference/cli/sbx/run) 启动代理：

```console
$ cd ~/my-project
$ sbx run --name my-sandbox claude
```

在交互式终端中，如果全局网络策略尚未初始化，CLI 会提示您选择预设。选择 **Balanced** 以允许流量到常见开发服务，同时阻止其他目的地，除非您批准它们。如果策略已配置，CLI 将使用它而不提示。

要在没有交互式提示的情况下初始化策略，请在 `sbx run` 之前运行 `sbx policy init balanced`。有关可用预设以及如何更改现有策略，请参阅[从预设开始](/ai/governance/local/#start-from-a-preset)。

将 `claude` 替换为您要使用的代理——有关完整列表，请参阅[代理](/ai/sandboxes/agents/)。

第一次运行需要更长时间来拉取代理镜像。后续运行重用缓存的镜像，几秒钟内启动。

这会将您连接到沙盒内运行的代理。给它一个真实的任务——要求它添加功能、安装依赖项或构建并运行您的项目。代理拥有完整的 Linux 环境和自己的 Docker 守护进程，因此它可以在工作时自行安装软件包、构建镜像和启动容器。

## 查看代理可以访问什么

从另一个终端，列出您的沙盒：

```console
$ sbx ls
SANDBOX      AGENT    STATUS      PORTS   WORKSPACE      CREATED
my-sandbox   claude   ● running           ~/my-project   2m
```

每行显示沙盒的名称、代理、状态、[已发布的端口](/ai/sandboxes/usage#publish-ports)、工作空间和创建时间。工作空间是共享到沙盒中的主机目录，是代理可以看到的机器的唯一部分。

当您从项目目录运行 `sbx run` 而不传递工作空间路径时，当前目录以读写方式挂载。代理和主机看到相同的文件。代理对项目所做的编辑在写入时出现在您的工作树中，您在提交之前将它们作为普通 Git diff 审查。

其他一切都在微虚拟机内运行，与主机隔离：

- 代理有自己的文件系统、Docker 守护进程和网络。
- 它安装的软件包、拉取的镜像和启动的容器都保留在沙盒内。您的主机系统不受影响，删除沙盒会丢弃它们。

如果您不希望代理触及您的工作树——例如，在一个仓库上运行多个代理时——使用[克隆模式](/ai/sandboxes/usage#clone-mode)，它会给代理一个私有克隆。

## 控制代理可以访问什么

隔离不仅仅是关于文件系统。您还可以控制沙盒可以在网络上访问什么。您可以随时检查或调整活动策略。

检查哪些规则生效：

```console
$ sbx policy ls
```

允许特定主机：

```console
$ sbx policy allow network registry.npmjs.org
```

使用 Balanced，默认允许常见开发服务。使用 Locked Down，目的地需要您或工具包的允许规则。内置代理工具包可以为其模型提供商添加规则。有关完整规则集和自定义方法，请参阅[本地策略](/ai/governance/local/)。

## 清理

沙盒在代理退出后持续存在，因此您可以停止一个沙盒并稍后从中断处继续：

```console
$ sbx stop my-sandbox
```

已安装的软件包、Docker 镜像和配置更改在重启后保留。当您完成沙盒时，删除它以回收磁盘空间：

```console
$ sbx rm my-sandbox
```

删除沙盒会删除其中的所有内容——已安装的软件包、Docker 镜像，以及如果您使用了克隆模式，则包括沙盒内的 Git 克隆。主机工作树中的文件不受影响。

## 下一步

您已经运行了代理，了解了沙盒如何隔离它，并控制了它的网络访问。从这里有几个方向。

不带参数运行 `sbx` 打开交互式仪表板：所有沙盒的实时视图，您可以在一个地方连接代理、打开 shell 和管理网络规则。

![显示沙盒状态、资源使用和网络治理控制的交互式仪表板。](/assets/sandboxes-cli/images/sbx-dashboard.png)

然后探索：

- [使用指南](/ai/sandboxes/usage)——基本命令、重新连接、工作空间和端口发布。
- [工作流程模式](/ai/sandboxes/workflows/)——Git 策略、本地服务、CI 和经过身份验证的工具。
- [沙盒环境文件](/ai/sandboxes/configuration/environment-files)——使用 `sbxenv.yaml` 声明和共享可重复的本地沙盒配置。
- [使用工具包自定义](/ai/sandboxes/customize/)——将代理、其工具和网络规则打包成可重用的定义，使用单个标志启动。
- [代理](/ai/sandboxes/agents/)——支持的代理完整列表以及如何配置每个代理。
- [沙盒治理](/ai/governance/)——集中管理团队的网络、文件系统和 MCP 策略。
