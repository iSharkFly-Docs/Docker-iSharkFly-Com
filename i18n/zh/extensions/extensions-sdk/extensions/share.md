---
title: 分享您的扩展
description: 使用分享链接分享您的扩展
---

# 分享您的扩展

一旦您的扩展镜像在 Docker Hub 上可访问，任何可以访问该镜像的人都可以安装该扩展。

人们可以通过在终端中输入 `docker extension install my/awesome-extension:latest` 来安装您的扩展。

但是，此选项不提供在安装之前的扩展预览。

## 创建分享 URL

Docker 允许您使用 URL 分享您的扩展。

当人们访问此 URL 时，它会打开 Docker Desktop 并显示您的扩展预览，就像市场中的扩展一样。从预览中，用户可以选择 **Install**。

要生成此链接，您可以：

- 运行以下命令：

  ```console
  $ docker extension share my/awesome-extension:0.0.1
  ```

- 在本地安装扩展后，导航到 **Manage** 选项卡并选择 **Share**。

> [!NOTE]
>
> 例如，扩展描述或截图的预览是使用[扩展标签](/extensions/extensions-sdk/extensions/labels)创建的。
