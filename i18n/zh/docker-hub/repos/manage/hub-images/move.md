---
title: 在存储库之间移动镜像
description: 了解如何在存储库之间移动镜像。
---

# 在存储库之间移动镜像

整合和组织跨存储库的 Docker 镜像可以简化您的工作流程，无论您是管理个人项目还是为组织做出贡献。本主题解释了如何在 Docker Hub 存储库之间移动镜像，确保您的内容在正确的帐户或命名空间下保持可访问和组织有序。

> [!NOTE]
>
> 对于批量迁移、多架构镜像或脚本化工作流，请参阅[批量迁移 Docker 镜像](/docker-hub/repos/manage/hub-images/bulk-migrate)。

## 个人到个人

整合个人存储库时，您可以从初始存储库中拉取私有镜像并将它们推送到您拥有的另一个存储库。为避免丢失私有镜像，请执行以下步骤：

1. 使用个人订阅[注册](https://app.docker.com/signup)新的 Docker 帐户。（请务必在注册后验证您的帐户。）
2. 使用您的原始 Docker 帐户登录到 [Docker](https://app.docker.com/login)
3. 拉取您的镜像：

   ```console
   $ docker pull namespace1/docker101tutorial
   ```

4. 使用新创建的 Docker 用户名标记您的私有镜像，例如：

   ```console
   $ docker tag namespace1/docker101tutorial new_namespace/docker101tutorial
   ```

5. 在 CLI 中使用 `docker login`，使用新创建的 Docker 帐户登录，并将新标记的私有镜像推送到您的新 Docker 帐户命名空间：

   ```console
   $ docker push new_namespace/docker101tutorial
   ```

您之前帐户中存在的私有镜像现在在您的新帐户中可用。

## 个人到组织

为避免丢失私有镜像，您可以从个人帐户中拉取私有镜像并将它们推送到您拥有的组织。

1. 导航到 [Docker Hub](https://hub.docker.com) 并选择 **My Hub**。
2. 选择适用的组织并验证您的用户帐户是该组织的成员。
3. 使用您的原始 Docker 帐户登录到 [Docker Hub](https://hub.docker.com)，并拉取您的镜像：

   ```console
   $ docker pull namespace1/docker101tutorial
   ```

4. 使用新组织命名空间标记您的镜像：

   ```console
   $ docker tag namespace1/docker101tutorial <new_org>/docker101tutorial
   ```

5. 将新标记的镜像推送到您的新组织命名空间：

   ```console
   $ docker push new_org/docker101tutorial
   ```

您的用户帐户中存在的私有镜像现在可供您的组织使用。
