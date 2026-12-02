---
title: Docker Hub 上的标签
description: 了解如何在 Docker Hub 上管理存储库标签。
---

# Docker Hub 上的标签

标签让您可以在单个 Docker Hub 存储库中管理镜像的多个版本。通过为每个镜像添加特定的 `:<tag>`，例如 `docs/base:testing`，您可以为各种用例组织和区分镜像版本。如果未指定标签，镜像默认为 `latest` 标签。

## 标记本地镜像

要标记本地镜像，请使用以下方法之一：

- 构建镜像时，使用 `docker build -t <org-or-user-namespace>/<repo-name>[:<tag>]`。
- 使用 `docker tag <existing-image> <org-or-user-namespace>/<repo-name>[:<tag>]` 重新标记现有的本地镜像。
- 提交更改时，使用 `docker commit <existing-container> <org-or-user-namespace>/<repo-name>[:<tag>]`。

然后，您可以将此镜像推送到由其名称或标签指定的存储库：

```console
$ docker push <org-or-user-namespace>/<repo-name>:<tag>
```

然后镜像将上传并可在 Docker Hub 中使用。

## 查看存储库标签

您可以查看可用的标签和相关镜像的大小。

1. 登录到 [Docker Hub](https://hub.docker.com)。
2. 选择 **My Hub** > **Repositories**。

   您的存储库列表将出现。

3. 选择一个存储库。

   存储库的 **General** 页面出现。

4. 选择 **Tags** 选项卡。

您可以选择标签的摘要以查看更多详细信息。

## 删除存储库标签

只有存储库所有者或具有授予权限的其他团队成员才能删除标签。

> [!NOTE]
> 如果您的存储库启用了[不可变标签](/docker-hub/repos/manage/hub-images/immutable-tags)，则无法删除这些标签。只能删除可变标签。

1. 登录到 [Docker Hub](https://hub.docker.com)。
2. 选择 **My Hub** > **Repositories**。

   您的存储库列表将出现。

3. 选择一个存储库。

   存储库的 **General** 页面出现。

4. 选择 **Tags** 选项卡。

5. 选中要删除的标签旁边的相应复选框。

6. 选择 **Delete**。

   出现确认对话框。

7. 选择 **Delete**。
