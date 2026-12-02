---
title: "第二部分：发布"
description: 如何发布扩展的一般步骤
---

# 第二部分：发布

本节介绍如何使您的扩展可用并更加可见，以便用户可以发现并一键安装它。

## 发布您的扩展

在开发并本地测试扩展之后，您就可以发布扩展并使其可供其他人安装和使用（无论是在团队内部，还是更公开地发布）。

发布扩展包括：

- 提供关于您的扩展的信息：描述、截图等，以便用户可以决定是否安装您的扩展
- [验证](/extensions/extensions-sdk/extensions/validate)扩展是否以正确的格式构建并包含所需的信息
- 在 [Docker Hub](https://hub.docker.com/) 上提供扩展镜像

有关发布过程的更多详细信息，请参阅[打包和发布您的扩展](/extensions/extensions-sdk/extensions/DISTRIBUTION)。

## 推广您的扩展

一旦您的扩展在 Docker Hub 上可用，可以访问扩展镜像的用户就可以使用 Docker CLI 安装它。

### 使用分享扩展链接

您还可以[生成分享 URL](/extensions/extensions-sdk/extensions/share)，以便在团队内分享您的扩展，或在互联网上推广您的扩展。分享链接让用户可以查看扩展描述和截图。

### 在市场中发布您的扩展

您可以在扩展市场中发布您的扩展，使其更容易被发现。如果您想在市场中发布扩展，必须[提交您的扩展](/extensions/extensions-sdk/extensions/publish)。

## 接下来会发生什么

### 新版本

一旦您发布了扩展，您可以通过推送扩展镜像的新版本（使用递增的标签，仍然遵循 `semver` 约定）来发布新版本。
在市场中发布的扩展可以向所有安装了该扩展的 Docker Desktop 用户发送更新通知。有关更多详细信息，请参阅[新版本和更新](/extensions/extensions-sdk/extensions/DISTRIBUTION#new-releases-and-updates)。

### 扩展支持和用户反馈

除了提供扩展功能的描述和截图外，您还应该使用[扩展标签](/extensions/extensions-sdk/extensions/labels)指定其他 URL。这可以引导用户访问您的网站以报告错误和反馈，以及访问文档和支持。

> 已经构建了扩展？
>
> 请通过[反馈表单](https://survey.alchemer.com/s3/7184948/Publishers-Feedback-Form)让我们了解您的使用体验。
