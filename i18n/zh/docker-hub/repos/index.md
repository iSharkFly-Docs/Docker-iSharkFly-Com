---
title: 仓库
description: 了解如何在 Docker Hub 上管理仓库
---

# 仓库

Docker Hub 仓库是容器镜像的集合，使您能够公开或私密地存储、管理和共享 Docker 镜像。每个仓库作为一个专用空间，您可以在其中存储与特定应用程序、微服务或项目相关的镜像。仓库中的内容按标签组织，标签代表同一应用程序的不同版本，允许用户在需要时拉取正确的版本。

在本节中，学习如何：

- [创建](/docker-hub/repos/create)仓库。
- 管理仓库，包括如何管理：

   - [仓库信息](/docker-hub/repos/manage/information)：添加描述、概述和类别，帮助用户了解仓库的用途和使用方法。清晰的仓库信息有助于提高可发现性和可用性。

   - [访问权限](/docker-hub/repos/manage/access)：通过灵活的选项控制谁可以访问您的仓库。将仓库设置为公开或私有，添加协作者，对于组织，管理角色和团队以维护安全性和控制权。

   - [镜像](/docker-hub/repos/manage/hub-images/)：仓库支持多种内容类型，包括 OCI 工件，并允许通过标签进行版本控制。推送新镜像并跨仓库管理现有内容以获得灵活性。

   - [镜像安全洞察](/docker-hub/repos/manage/vulnerability-scanning)：利用 Docker Scout 的持续分析来检测、了解和解决容器镜像中的安全问题。

   - [Webhooks](/docker-hub/repos/manage/webhooks)：通过设置 Webhooks 自动响应仓库事件（如镜像推送或更新），Webhooks 可以在外部系统中触发通知或操作，从而简化工作流。

   - [自动化构建](/docker-hub/repos/manage/builds/)：与 GitHub 或 Bitbucket 集成以实现自动化构建。每次代码更改都会触发镜像重建，支持持续集成和交付。

   - [可信内容](/docker-hub/repos/manage/trusted-content/)：为 Docker 官方镜像做出贡献，或管理已验证发布者和赞助开源计划中的仓库，包括设置徽标、访问分析数据和启用漏洞扫描等任务。

- [归档](/docker-hub/repos/archive)过时或不受支持的仓库。
- [删除](/docker-hub/repos/delete)仓库。
