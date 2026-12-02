---
title: 非市场扩展
description: 扩展
---

# 非市场扩展

## 安装市场中不可用的扩展

> [!WARNING]
>
> 在市场之外安装的扩展未经过 Docker 的审查过程。像所有 Docker 扩展一样，它们以主机级权限运行。它们可以安装二进制文件、访问 Docker 引擎、调用命令以及访问你机器上的文件。只有在你信任发布者并验证了来源的情况下才安装。

扩展市场是在 Docker Desktop 中安装扩展的可信和官方场所。这些扩展已经过 Docker 的审查过程。但是，如果你信任扩展作者，也可以在 Docker Desktop 中安装其他扩展。

鉴于 Docker 扩展的性质（即 Docker 镜像），你可以在其他地方找到用户发布其扩展源代码的地方。例如在 GitHub、GitLab 上，甚至托管在像 DockerHub 或 GHCR 这样的镜像注册表中。
你可以安装由社区或公司内部团队成员开发的扩展。你不限于仅从市场安装扩展。

> [!NOTE]
>
> 确保选项 **仅允许通过 Docker 市场分发的扩展** 已禁用。否则，这将阻止通过扩展 SDK 工具安装任何未在市场中列出的扩展。
> 你可以在 **设置** 中更改此选项。

要安装市场中不存在的扩展，你可以使用 Docker Desktop 附带的扩展 CLI。

在终端中，输入 `docker extension install IMAGE[:TAG]` 以通过其镜像引用和可选标签安装扩展。使用 `-f` 或 `--force` 标志以避免交互式确认。

转到 Docker Desktop 仪表板以查看已安装的新扩展。

## 列出已安装的扩展

无论扩展是从市场安装还是使用扩展 CLI 手动安装，你都可以使用 `docker extension ls` 命令显示已安装扩展的列表。
作为输出的一部分，你将看到扩展 ID、提供者、版本、标题以及它是否运行后端容器或已将二进制文件部署到主机，例如：

```console
$ docker extension ls
ID                  PROVIDER            VERSION             UI                    VM                  HOST
john/my-extension   John                latest              1 tab(My-Extension)   Running(1)          -
```

转到 Docker Desktop 仪表板，选择 **添加扩展**，然后在 **已管理** 选项卡上查看已安装的新扩展。
请注意，会显示一个 `未发布` 标签，表明该扩展未从市场安装。

## 更新扩展

要更新市场中不存在的扩展，在终端中输入 `docker extension update IMAGE[:TAG]`，其中 `TAG` 应与已安装的扩展不同。

例如，如果你使用 `docker extension install john/my-extension:0.0.1` 安装了扩展，你可以通过运行 `docker extension update john/my-extension:0.0.2` 来更新它。
转到 Docker Desktop 仪表板以查看已更新的新扩展。

> [!NOTE]
>
> 未通过市场安装的扩展不会从 Docker Desktop 收到更新通知。

## 卸载扩展

要卸载市场中不存在的扩展，你可以导航到市场中的 **已管理** 选项卡并选择 **卸载** 按钮，或者从终端输入 `docker extension uninstall IMAGE[:TAG]`。
