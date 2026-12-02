---
title: 镜像管理
description: 了解如何删除镜像标签。
---

# 镜像管理

> **可用性：** Beta

镜像和镜像索引是存储库中容器镜像的基础。下图显示了镜像和镜像索引之间的关系。

  ![a pretty wide image](/assets/docker-hub/repos/manage/hub-images/images/image-index.svg)

此结构通过单个引用实现多架构支持。需要注意的是，镜像并不总是由镜像索引引用。图中显示了以下对象。

- 镜像索引：指向多个特定架构镜像（如 AMD 和 ARM）的镜像，使单个引用可以在不同平台上工作。
- 镜像：包含特定架构和操作系统的实际配置和层的单个容器镜像。

## 管理存储库镜像和镜像索引

使用以下步骤通过图形用户界面删除一个或多个项目。要批量删除，请参阅[删除 API 端点](/reference/api/registry/latest/#tag-delete)。

> [!NOTE]
> 与[不可变标签](/docker-hub/repos/manage/hub-images/immutable-tags)关联的镜像无法删除。只能删除与可变标签关联的项目。

1. 登录到 [Docker Hub](https://hub.docker.com)。
2. 选择 **My Hub** > **Repositories**。
3. 在列表中，选择一个存储库。
4. 选择 **Image Management**。
5. 搜索、筛选或排序项目。
   - 搜索：在列表上方的搜索框中，指定您的搜索。
   - 筛选：在 **Filter by** 下拉列表中，选择 **Tagged**、**Image index** 或 **Image**。
   - 排序：选择 **Size**、**Last pushed** 或 **Last pulled** 的列标题。

   > [!NOTE]
   >
   > 超过 6 个月未被拉取的镜像在 **Status** 列中标记为 **Stale**。

6. 可选。删除一个或多个项目。
   1. 选中列表中项目旁边的复选框。选择任何顶级索引也会删除任何未在其他位置引用的底层镜像。
   2. 选择 **Preview and delete**。
   3. 在出现的窗口中，验证将要删除的项目以及您将回收的存储空间量。
   4. 选择 **Delete forever**。

   > [!NOTE]
   >
   > 删除操作可能需要一些时间才能完成。在删除过程中可能会出现超时错误。系统会自动在后台重试删除，项目将被删除，无需您采取任何操作。
