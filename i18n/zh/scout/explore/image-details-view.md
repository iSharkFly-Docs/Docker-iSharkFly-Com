---
title: 镜像详细信息视图
description: Docker Scout 镜像详细信息视图分析镜像以显示其层次结构、层、包和漏洞
---

# 镜像详细信息视图

镜像详细信息视图显示 Docker Scout 分析的详细分类。您可以从 Docker Scout Dashboard、Docker Desktop 的 **Images** 视图以及 Docker Hub 上的镜像标签页面访问镜像视图。镜像详细信息显示镜像层次结构（基础镜像）、镜像层、包和漏洞的详细分类。

Docker Desktop 首先在本地分析镜像，生成软件物料清单（SBOM）。Docker Desktop、Docker Hub、Docker Scout Dashboard 和 CLI 都使用此 SBOM 中的[包 URL（PURL）链接](https://github.com/package-url/purl-spec)来查询 [Docker Scout 公告数据库](/scout/deep-dive/advisory-db-sources)中匹配的通用漏洞和暴露（CVE）。

## 镜像层次结构

您检查的镜像可能在 **Image hierarchy** 下有一个或多个基础镜像。这意味着镜像的作者在构建镜像时使用其他镜像作为起点。这些基础镜像通常是操作系统镜像（如 Debian、Ubuntu 和 Alpine）或编程语言镜像（如 PHP、Python 和 Java）。

选择链中的每个镜像可让您查看源自每个基础镜像的层。选择 **ALL** 行会选择所有层和基础镜像。

一个或多个基础镜像可能有可用的更新，其中可能包括删除镜像中漏洞的更新安全补丁。任何有可用更新的基础镜像都会在 **Image hierarchy** 右侧注明。

## 层

Docker 镜像由层组成。镜像层从上到下列出，最早的层在顶部，最新的层在底部。通常，列表顶部的层源自基础镜像，而底部的层由镜像作者添加，通常使用 Dockerfile 中的命令。在 **Image hierarchy** 下选择基础镜像会突出显示源自基础镜像的层。

选择单个或多个层会过滤右侧的包和漏洞，以显示所选层添加的内容。

## 漏洞

**Vulnerabilities** 选项卡显示在镜像中检测到的漏洞和漏洞利用列表。列表按包分组，并按严重性顺序排序。

您可以通过展开列表项找到有关漏洞或漏洞利用的更多信息，包括是否有修复可用。

## 修复建议

当您在 Docker Desktop 或 Docker Hub 中检查镜像时，Docker Scout 可以提供改善该镜像安全性的建议。

### Docker Desktop 中的建议

要在 Docker Desktop 中查看镜像的安全建议：

1. 转到 Docker Desktop 中的 **Images** 视图。
2. 选择您想要查看建议的镜像标签。
3. 在顶部附近，选择 **Recommended fixes** 下拉按钮。

下拉菜单让您选择是要查看当前镜像还是用于构建它的任何基础镜像的建议：

- [**Recommendations for this image**](#recommendations-for-current-image) 为您正在检查的当前镜像提供建议。
- [**Recommendations for base image**](#recommendations-for-base-image) 为用于构建镜像的基础镜像提供建议。

如果您正在查看的镜像没有关联的基础镜像，下拉菜单仅显示查看当前镜像建议的选项。

### Docker Hub 中的建议

要在 Docker Hub 中查看镜像的安全建议：

1. 转到您已激活 Docker Scout 镜像分析的镜像的仓库页面。
2. 打开 **Tags** 选项卡。
3. 选择您想要查看建议的标签。
4. 选择 **View recommended base image fixes** 按钮。

   这会打开一个窗口，为您提供有关如何通过使用更好的基础镜像来改善镜像安全性的建议。有关更多详细信息，请参阅[基础镜像建议](#recommendations-for-base-image)。

### 当前镜像的建议

当前镜像的建议视图帮助您确定您正在使用的镜像版本是否过时。如果您使用的标签引用旧的摘要，该视图会显示通过拉取最新版本来更新标签的建议。

选择 **Pull new image** 按钮以获取更新的版本。勾选复选框以在拉取最新版本后删除旧版本。

### 基础镜像建议

基础镜像建议视图包含两个选项卡，用于在不同类型的建议之间切换：

- **Refresh base image**
- **Change base image**

这些基础镜像建议仅在您是所检查镜像的作者时才可操作。这是因为更改镜像的基础镜像需要您更新 Dockerfile 并重新构建镜像。

#### 刷新基础镜像

此选项卡显示所选基础镜像标签是否是最新可用版本，或者是否已过时。

如果用于构建当前镜像的基础镜像标签不是最新的，则此窗口中会显示两个版本之间的差异。差异信息包括：

- 推荐（较新）版本的标签名称和别名
- 当前基础镜像版本的年龄
- 最新可用版本的年龄
- 影响每个版本的 CVE 数量

在窗口底部，您还会收到可以运行的命令片段，以使用最新版本重新构建镜像。

#### 更改基础镜像

此选项卡显示您可以使用的不同替代标签，并概述每个标签版本的优点和缺点。选择基础镜像会显示该标签的推荐选项。

例如，如果您正在检查的镜像使用旧版本的 `debian` 作为基础镜像，它会显示使用更新和更安全的 `debian` 版本的建议。通过提供多个可供选择的替代方案，您可以自己查看选项之间的比较，并决定使用哪一个。

选择标签建议以查看建议的更多详细信息。它显示标签的优点和潜在缺点、为什么推荐它，以及如何更新 Dockerfile 以使用此版本。
