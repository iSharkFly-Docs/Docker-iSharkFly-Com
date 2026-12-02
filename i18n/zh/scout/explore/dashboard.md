---
title: 仪表板
description: Docker Scout Dashboard 帮助审查和共享镜像分析结果。
---

# 仪表板

[Docker Scout Dashboard](https://scout.docker.com/) 帮助您与团队共享组织中镜像的分析结果。开发人员可以查看 Docker Hub 中所有镜像的安全状态概览，并随时获得修复建议。它帮助安全、合规和运营等角色的团队成员了解需要关注的漏洞和问题。

## 概览

**Overview** 选项卡提供所选组织中仓库的摘要。

在此页面顶部，您可以选择要查看的 **Environment**。默认情况下，显示最近推送的镜像。要了解有关环境的更多信息，请参阅[环境监控](/scout/integrations/environment/)。

漏洞图表显示所选环境中镜像随时间变化的漏洞总数。您可以使用下拉菜单配置图表的时间刻度。

使用网站顶部的标题菜单访问 Docker Scout Dashboard 的不同主要部分：

- **Images**：列出组织中所有启用 Docker Scout 的仓库，请参阅 [Images](#images)
- **Base images**：列出组织中仓库使用的所有基础镜像
- **Packages**：列出组织中仓库的所有软件包
- **Vulnerabilities**：列出组织镜像中的所有 CVE，请参阅 [Vulnerabilities](#vulnerabilities)
- **Settings**：管理仓库设置，请参阅 [Settings](#settings)

## Images

**Images** 视图显示所选环境中启用 Scout 的仓库中的所有镜像。您可以通过选择不同的环境或使用文本过滤器按仓库名称来过滤列表。

对于每个仓库，列表显示以下详细信息：

- 仓库名称（不带标签或摘要的镜像引用）
- 所选环境中镜像的最新标签
- 最新标签的操作系统和架构
- 最新标签的漏洞状态

选择仓库链接会转到该仓库中已分析的所有镜像的列表。从这里，您可以查看特定镜像的完整分析结果，并比较标签以查看包和漏洞的差异。

选择镜像链接会转到所选标签或摘要的详细信息视图。**Image layers** 选项卡显示镜像分析结果的详细分类。您可以全面了解镜像包含的漏洞，并了解它们是如何进入的。

## Vulnerabilities

**Vulnerabilities** 视图显示组织中镜像的所有漏洞列表。此列表包含有关 CVE 的详细信息，例如严重性和通用漏洞评分系统（CVSS）分数，以及是否有修复版本可用。此处显示的 CVSS 分数是所有可用[来源](/scout/deep-dive/advisory-db-sources)中的最高分数。

选择此页面上的链接会打开漏洞详细信息页面。此页面是公开可见的页面，显示有关 CVE 的详细信息。即使您不是 Docker 组织的成员或未登录 Docker Scout，您也可以与其他人共享特定 CVE 描述的链接。

如果您已登录，此页面上的 **My images** 选项卡会列出受该 CVE 影响的所有镜像。

## Settings

Docker Scout Dashboard 中的设置菜单包含：

- [**Repository settings**](#repository-settings) 用于启用和禁用仓库。

### 仓库设置

当您为仓库启用 Docker Scout 时，当您推送到该仓库时，Docker Scout 会自动分析新标签。要在第三方注册表中启用仓库，您首先需要集成它们。请参阅[容器注册表集成](/scout/integrations/#container-registries)。
