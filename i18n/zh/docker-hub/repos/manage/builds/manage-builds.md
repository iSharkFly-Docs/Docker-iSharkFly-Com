---
title: 管理自动构建
description: 如何在 Docker Hub 中管理自动构建
---

# 管理自动构建

> [!WARNING]
> Docker Hub 自动化构建是一个已弃用的功能。
> 它将在 2027 年 4 月 1 日完全退役。
> 请参阅[迁移指南](/docker-hub/repos/manage/builds/migrate)以迁移到受支持的 CI/CD 工作流。

> [!NOTE]
>
> 自动化构建需要 Docker Pro、Team 或 Business 订阅。


## 取消或重试构建

当构建在队列中或正在运行时，**General** 选项卡和 **Builds** 选项卡上的构建报告链接旁边会出现 **Cancel** 图标。您还可以在 **Build report** 页面或 **Timeline** 选项卡的日志显示中选择 **Cancel**。

## 检查活动构建

仓库的 **General** 选项卡和 **Builds** 选项卡上都会显示仓库构建的摘要。**Builds** 选项卡还显示构建队列时间和持续时间的彩色条形图。两个视图都显示仓库任何标签的待处理、进行中、成功和失败的构建。

从任一位置，您可以选择构建作业以查看其构建报告。构建报告显示有关构建作业的信息。这包括源仓库和分支或标签、构建日志、构建持续时间、创建时间和位置以及构建发生的用户帐户。

> [!NOTE]
>
> 当您刷新 **Builds** 页面时，您现在可以每 30 秒查看构建进度。通过进行中的构建日志，您可以在构建完成之前调试构建。

## 禁用自动化构建

自动化构建是按分支或标签启用的，可以禁用和重新启用。例如，当您对代码进行重大重构时，您可能只想手动构建一段时间。禁用自动构建不会禁用[自动测试](/docker-hub/repos/manage/builds/automated-testing)。

要禁用自动化构建：

1. 在 [Docker Hub](https://hub.docker.com) 中，转到 **My Hub** > **Repositories**，选择一个仓库，然后选择 **Builds** 选项卡。

2. 选择 **Configure automated builds** 以编辑仓库的构建设置。

3. 在 **Build Rules** 部分，找到您不再想要自动构建的分支或标签。

4. 选择配置行旁边的 **Autobuild** 切换。禁用时，切换为灰色。

5. 选择 **Save**。
