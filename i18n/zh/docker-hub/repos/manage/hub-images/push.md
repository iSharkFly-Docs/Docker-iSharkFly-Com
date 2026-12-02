---
title: 推送镜像到存储库
description: 了解如何将内容添加到 Docker Hub 上的存储库。
---

# 推送镜像到存储库

要将内容添加到 Docker Hub 上的存储库，您需要标记您的 Docker 镜像，然后将其推送到您的存储库。此过程让您可以与他人共享镜像或在不同环境中使用它们。

1. 标记您的 Docker 镜像。

   `docker tag` 命令为您的 Docker 镜像分配一个标签，其中包括您的 Docker Hub 命名空间和存储库名称。一般语法为：

   ```console
   $ docker tag [SOURCE_IMAGE[:TAG]] [NAMESPACE/REPOSITORY[:TAG]]
   ```

   示例：

   如果您的本地镜像名为 `my-app`，并且您想为标签为 `v1.0` 的存储库 `my-namespace/my-repo` 标记它，请运行：

   ```console
   $ docker tag my-app my-namespace/my-repo:v1.0
   ```

2. 将镜像推送到 Docker Hub。

   使用 `docker push` 命令将已标记的镜像上传到 Docker Hub 上的指定存储库。

   示例：

   ```console
   $ docker push my-namespace/my-repo:v1.0
   ```

   此命令将标记为 `v1.0` 的镜像推送到 `my-namespace/my-repo` 存储库。

3. 在 Docker Hub 上验证镜像。

   登录到 [Docker Hub](https://hub.docker.com) 并导航到您的存储库（在本示例中为 `my-namespace/my-repo`）。选择 **Tags** 选项卡以确认您的标签（在本示例中为 `v1.0`）出现在列表中。
