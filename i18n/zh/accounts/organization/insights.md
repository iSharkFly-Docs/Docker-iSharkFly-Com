---
title: 查看组织的 Docker Desktop 洞察
description: 在洞察中查看您的组织的 Docker Desktop 使用情况，包括活跃用户、构建、容器、镜像和扩展。
---

# 查看组织的 Docker Desktop 洞察

> **订阅：** Business  
> **适用对象：** 管理员

洞察向组织管理员显示其组织中的人员如何使用 Docker Desktop。使用它来跟踪采用情况、发现版本和平台模式，并查看构建、容器、镜像和扩展的使用情况。

> [!TIP]
>
> 在[升级到 Docker Business](https://www.docker.com/pricing?ref=Docs&refAction=DocsAdminInsights) 后，您必须联系您的 Docker 客户团队为您的组织启用洞察。

## 前提条件

要使用洞察，您必须满足以下要求：

- Docker Business 订阅
- 管理员必须为用户[强制执行登录](/desktop/enterprise/enforce-sign-in/)
- Docker Desktop 用户必须启用[发送使用统计信息](/desktop/enterprise/hardened-desktop/settings-management/settings-reference#send-usage-statistics)（`analyticsEnabled`）。您可以通过[设置管理](/desktop/enterprise/hardened-desktop/settings-management/)为每个用户设置此选项。

## 查看洞察 {#view-insights-for-organization-users}

1. 登录到 [Docker Home](https://app.docker.com/) 并选择您的组织。
1. 选择 **Docker Desktop**，然后选择 **Desktop insights**（桌面洞察）。
1. 选择时间段：**1 Week**（1 周）、**1 Month**（1 个月）或 **3 Months**（3 个月）。数据可能会延迟 24–48 小时。**Last updated**（上次更新）显示同步日期。

## 导出 Docker Desktop 用户数据

1. 登录到 [Docker Home](https://app.docker.com/) 并选择您的组织。
1. 选择 **Docker Desktop**，然后选择 **Desktop insights**（桌面洞察）。
1. 选择 **Export Docker Desktop users**（导出 Docker Desktop 用户）。CSV 文件会自动下载。它包括标准的[成员 CSV 字段](/accounts/organization/manage/members#export-a-member-list-csv)，以及以下洞察列：

   | 列                 | 描述                                                                                                                                                                                 |
   | :--------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
   | Last Logged-in Date    | 上次浏览器登录到 Docker Hub 或 Docker Home 的日期                                                                                                                                           |
   | Docker Desktop Version | 用户运行的最后一个 Docker Desktop 版本                                                                                                                                                    |
   | Last Seen Date         | 用户上次运行 Docker Desktop 的时间                                                                                                                                                       |
   | Opted Out Analytics    | 用户是否关闭了[发送使用统计信息](/desktop/enterprise/hardened-desktop/settings-management/settings-reference#send-usage-statistics) |

## 参考

洞察仪表板分为多个部分，捕获 Docker Desktop 活动的每个领域。当值看起来不符合预期时、当您需要向其他人解释指标时，或当您决定哪个部分回答有关采用、构建健康或镜像使用的问题时，请参考这些表格。

<details class="details custom-block">
<summary>Docker Desktop 用户</summary>

Docker Desktop 用户部分显示您的组织中有多少人运行 Docker Desktop 以及该数字如何随时间变化。使用它来衡量采用情况并查找活跃计数中缺少的用户。活跃计数仅包括发送分析的用户。

| 数据 | 描述 |
| :--------------------------- | :---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Active members | 使用 Docker Desktop 并使用您的组织中的许可账户登录的用户，或使用与您的组织关联的域的电子邮件地址登录的用户。 |
| Total org members | 使用过 Docker Desktop 的用户，无论其洞察活动如何。 |
| Members opted out of analytics | 选择不发送分析的组织成员。 |
| Registered users | 链接到未关联机器的用户，Docker 捕获了这些电子邮件地址，并且这些电子邮件在您的组织域之外。 |
| Active users (graph) | 一段时间内的总活跃用户。 |

</details>

<details class="details custom-block">
<summary>构建</summary>

构建部分显示用户构建镜像的频率、构建花费的时间以及成功的次数。使用它来发现整个组织中缓慢或失败的构建，并衡量您的 Docker Desktop 使用情况中有多少是构建活动。

| 数据 | 描述 |
| :--------------------- | :--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Average build per user | 每个活跃用户的平均构建次数。构建包括用户运行以下任何一项的任何时间：`docker buildx bake`、`docker buildx build`、`docker buildx f`、`docker builder build`、`docker builder f`、`docker compose build` 或 `docker image build`。 |
| Average build time | 每次构建的平均构建时间。 |
| Build success rate | 正常退出的构建百分比。失败的构建是异常退出的任何构建。 |
| Total builds (graph) | 一段时间内成功的构建与失败的构建。 |

</details>

<details class="details custom-block">
<summary>容器</summary>

容器部分显示活跃用户运行的容器数量以及该活动如何随时间变化。使用它来查看您的组织在运行工作负载而不仅仅是构建工作负载方面对 Docker Desktop 的依赖程度。

| 数据 | 描述 |
| :------------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Total containers run | 活跃用户在 Docker Desktop GUI 中、使用 `docker run` 或使用 `docker compose` 运行的容器。 |
| Average number of containers run | 每个活跃用户运行的平均容器数。 |
| Containers run by active users (graph) | 活跃用户随时间运行的容器。 |

</details>

<details class="details custom-block">
<summary>Docker Desktop 使用情况</summary>

Docker Desktop 使用情况部分显示您的用户运行哪些版本、操作系统和界面。使用它来规划升级、查找使用过时版本的用户，并了解您的组织主要是通过 CLI 还是 GUI 工作。

| 数据 | 描述 |
| :-------------------------------- | :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Most used version | 您的组织中最常用的 Docker Desktop 版本。 |
| Most used OS | 最常用的操作系统。 |
| Versions by active users (graph) | 每个 Docker Desktop 版本的活跃用户。请参阅 [Docker Desktop 发行说明](/desktop/release-notes)。 |
| Interface by active users (graph) | 按界面划分的活跃用户。CLI 用户运行过 `docker` 命令。GUI 用户使用过 Docker Desktop 图形界面。 |

</details>

<details class="details custom-block">
<summary>Docker Hub 镜像</summary>

Docker Hub 镜像部分显示您的用户拉取和推送哪些镜像，以及频率如何。使用它来查看哪些镜像对您的组织最重要，并确认用户从您期望的来源拉取。镜像数据仅涵盖 Docker Hub。排除第三方注册表和镜像。

| 数据 | 描述 |
| :----------------- | :------------------------------------------------------------------------------------------------------ |
| Total pulled images | 活跃用户拉取的镜像。 |
| Total pushed images | 推送的镜像。 |
| Top pulled images | 拉取次数最多的镜像，以及每个镜像的拉取次数。 |

</details>

<details class="details custom-block">
<summary>扩展</summary>

扩展部分显示 Docker Desktop 扩展在您的组织中的使用情况以及用户安装最多的扩展。使用它来查找值得支持的流行工具，并发现您不期望的扩展。

| 数据 | 描述 |
| :---------------------------------------- | :-------------------------------------------------------------------------------------------------------------------------------- |
| Percentage of org with extensions installed | 至少安装了一个扩展的用户百分比。 |
| Top extensions installed in the organization | 安装次数最多的扩展，以及安装每个扩展的用户数量。 |

</details>

## 后续步骤

- [活动日志](/accounts/organization/activity-logs) 了解组织和仓库更改的记录。
- [洞察常见问题](/faqs/accounts#why-is-insights-data-missing-for-some-users) 以排除缺少数据的问题。
