---
title: 在云中继续本地工作
description: 在本地沙箱中准备有界代理任务，将其文件系统移动到云端，并检索结果。
---

# 在云中继续本地工作

在本地准备示例审查，然后让代理在你的计算机断开连接时在云中完成它。在删除任一沙箱之前检索报告。

## 开始之前

你需要 [CLI 和支持的本地运行时](/ai/sandboxes/install)，版本 0.45.0 或更高版本、一个有效的 [Docker 智能代理平台订阅](/agentic-platform/signup#activate-cloud-access)，以及用于云中 Claude Code 的 Anthropic API 密钥。你可以在本地使用 Claude 订阅，但云沙箱需要 API 密钥。本指南在两个环境中都使用 API 密钥。

即使断开连接，目标运行时 Docker 也会计费云计算费用。Anthropic 单独计费推理费用。公共示例不需要 GitHub 令牌。使用托管凭证存储，以便密钥不在文件系统快照中：

```console
$ sbx login
$ sbx --cloud diagnose
$ sbx secret set anthropic
$ sbx --cloud secret set anthropic
```

本地和云密钥存储是分开的。请参阅[云凭证](/ai/sandboxes/cloud/credentials)。

## 在本地沙箱内准备文件

在你的计算机上，通过省略工作区参数创建一个无挂载沙箱。在其中克隆项目，以便文件传输到云端。从你的计算机挂载的目录和克隆模式卷在沙箱文件系统之外，不包括在移动中：

```console
$ sbx create --name handoff-local --cpus 2 --memory 4g claude
$ sbx policy allow network github.com:443 --sandbox handoff-local
$ sbx exec handoff-local git clone https://github.com/docker/welcome-to-docker.git /home/agent/workspace/project
$ sbx run --name handoff-local
```

要求本地代理准备任务而不执行它：

```text
阅读 /home/agent/workspace/project。不要修改它或安装依赖项。
记录完整的 git HEAD 修订版本并确认工作树是干净的。
将该基线、项目路径和以下剩余任务写入 /home/agent/workspace/HANDOFF.md：
审查 package.json 和 Dockerfile。解释构建和启动命令，
识别应用程序的监听端口，并推荐一个小的改进，
包括源路径和原因。不要修改应用程序或安装任何东西。
将审查保存到 /home/agent/workspace/review.md。包括基线修订版本、
读取的文件和限制。不要声称已运行应用程序。
暂时不要开始这个审查。
```

在准备完成后退出本地代理。在快照之前，删除保存在文件系统文件中的任何凭证，包括交互式登录文件。托管密钥不会被复制，但普通凭证文件会被复制。

## 移动文件系统

从你的计算机运行：

```console
$ sbx move handoff-local --to cloud --ttl 2h --on-timeout stop
```

移动会停止本地源以进行捕获并创建一个单独的目标。使用其打印的 `sbx_` 前缀 ID 代替 `<CLOUD_ID>`。移动还会创建一个模板：用于创建目标的文件系统镜像，包括 `HANDOFF.md`。它在你删除沙箱后保留。

云沙箱同时支持 `linux/amd64` 和 `linux/arm64`。目标与你的本地沙箱的架构匹配；移动不会在它们之间转换。

明确的超时请求目标在两小时后停止并保留其文件；如果不支持停止，该命令将失败。在首先安排保存工作之前，不要替换删除。

移动传输文件系统快照。运行中的进程、内存、打开的套接字、工作区挂载、克隆模式卷和托管密钥不会传输。本地网络规则也不会传输。已发布的 TCP 沙箱端口可以使用云 URL 重新发布；被拒绝的端口会产生警告。有关传输详细信息，请参阅[移动沙箱](/ai/sandboxes/cloud/move)。

## 在控制台中继续

打开[控制台](https://agentic-platform.docker.com)并使用你用于 CLI 的相同 Docker 帐户登录。打开**沙箱**并使用移动打印的 ID 选择目标。使用其浏览器终端继续任务；本地代理进程未传输。

在开始工作之前，确认目标的架构、计算大小和到期时间符合你的期望。检查你的云 Anthropic 凭证是否已设置。此任务不需要发布的端口；删除任何意外的暴露。验证[云网络策略](/ai/sandboxes/cloud/network-policy)允许模型提供商；本地网络规则不会传输。

在其他 shell 中，检查传输的交接：

```console
$ cat /home/agent/workspace/HANDOFF.md
```

预期记录的基线、项目路径和剩余任务。返回代理的终端以重新启动工作。

给它这个提示：

```text
阅读 /home/agent/workspace/HANDOFF.md。在进行剩余审查之前确认基线修订版本和干净的
工作树。停止并报告不匹配。
仅完成记录的任务并保存 /home/agent/workspace/review.md。
```

## 断开连接并检索结果

一旦代理启动，关闭浏览器选项卡以断开连接。云代理可以在你的计算机断开连接时继续工作。计时器仍然适用；在沙箱停止后，在你恢复它之前不会运行进一步的工作。

返回到控制台中的**沙箱**并重新打开目标。如果它已暂停，请选择**恢复以连接**。恢复会启动一个新的计时器。在浏览器终端中查看代理的响应。

> [!TIP]
> 如果重新连接后终端似乎卡住，请尝试通过调整浏览器窗口大小来调整其大小。这可以使代理界面重新绘制。

当报告准备就绪时，返回到你计算机的终端并复制两个文件：

```console
$ sbx --cloud ttl <CLOUD_ID>
$ sbx --cloud cp <CLOUD_ID>:/home/agent/workspace/review.md ./review.md
$ sbx --cloud cp <CLOUD_ID>:/home/agent/workspace/HANDOFF.md ./HANDOFF.md
```

阅读本地副本。预期报告识别记录的基线，用文件引用解释构建和启动命令，并声明应用程序未运行。将其与源代码进行比较，而不是将代理的声明视为已验证。移动后文件不会同步：复制这些结果是将它们带回你的计算机的方法。

## 清理两个沙箱

在验证保存的文件后，删除目标、其模板和本地源。首先检查目标以识别其支持模板，然后列出模板。找到匹配的条目，通常命名为 `moved-handoff-local-<SUFFIX>`，并使用其 ID 作为 `<TEMPLATE_ID>`。对照检查的沙箱检查 ID，以便仅删除此移动的快照：

```console
$ sbx --cloud inspect <CLOUD_ID>
$ sbx --cloud template ls
```

在删除其支持模板之前删除云沙箱：

```console
$ sbx --cloud rm <CLOUD_ID>
$ sbx --cloud template rm <TEMPLATE_ID>
$ sbx rm handoff-local
$ sbx --cloud ls
$ sbx --cloud template ls
$ sbx ls
```

确认两个沙箱和模板都不存在。模板包含捕获的文件系统，因此仅删除沙箱会使该快照保持存储状态。删除会删除仅存储在这些资源中的文件。如果改为保留云目标，请停止它并使用 `sbx --cloud ls` 确认其状态以停止计算费用。在任何恢复后再次检查到期时间。请参阅[停止或删除沙箱](/ai/sandboxes/cloud/usage#stop-or-remove-a-sandbox)。
