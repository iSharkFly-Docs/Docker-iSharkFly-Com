---
title: 归档或取消归档仓库
description: 了解如何在 Docker Hub 上归档或取消归档仓库
outline:
  - 2
  - 3
---

# 归档或取消归档仓库

您可以在 Docker Hub 上归档仓库，将其标记为只读状态，表明该仓库不再处于积极维护中。这有助于防止在工作流中使用过时或不受支持的镜像。如有需要，已归档的仓库也可以取消归档。

Docker Hub 会突出显示超过一年未更新的仓库，在 [**Repositories（仓库）**页面](https://hub.docker.com/repositories/) 上这些仓库旁边会显示一个图标（![过时图标](/assets/docker-hub/repos/images/outdated-icon.webp)）。请考虑检查这些突出显示的仓库，必要时将其归档。

当仓库被归档时，会发生以下情况：

- 仓库信息无法修改。
- 无法向仓库推送新镜像。
- 公开仓库页面上会显示**已归档**标签。
- 用户仍然可以拉取镜像。

您可以取消归档已归档的仓库，以移除归档状态。取消归档后，会发生以下情况：

- 仓库信息可以修改。
- 可以向仓库推送新镜像。
- 公开仓库页面上的**已归档**标签会被移除。

## 归档仓库

1. 登录到 [Docker Hub](https://hub.docker.com)。
2. 选择 **My Hub** > **Repositories**。

   您的仓库列表会显示出来。

3. 选择一个仓库。

   仓库的**常规**页面会显示出来。

4. 选择 **Settings** 标签。
5. 选择 **Archive repository**。
6. 输入您的仓库名称以确认。
7. 选择 **Archive**。

## 取消归档仓库

1. 登录到 [Docker Hub](https://hub.docker.com)。
2. 选择 **My Hub** > **Repositories**。

   您的仓库列表会显示出来。

3. 选择一个仓库。

   仓库的**常规**页面会显示出来。

4. 选择 **Settings** 标签。
5. 选择 **Unarchive repository**。
