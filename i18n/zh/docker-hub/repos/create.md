---
title: 创建仓库
description: 了解如何在 Docker Hub 上创建仓库
outline:
  - 2
  - 3
---

# 创建仓库

1. 登录到 [Docker Hub](https://hub.docker.com)。
2. 选择 **My Hub** > **Repositories**。
3. 在右上角附近，选择 **Create repository**。
4. 选择一个**命名空间**。

   您可以选择将其放在您自己的用户账户下，或者放在您作为所有者或编辑者的任何组织下。

5. 指定**仓库名称**。

   仓库名称需要：
    - 是唯一的
    - 包含 2 到 255 个字符
    - 只包含小写字母、数字、连字符（`-`）和下划线（`_`）

   > [!NOTE]
   >
   > Docker Hub 仓库一旦创建就无法重命名。

6. 指定**简短描述**。

   描述最多可包含 100 个字符。它会显示在搜索结果中。

7. 选择默认可见性。

   - **Public（公开）**：仓库会出现在 Docker Hub 搜索结果中，所有人都可以拉取。
   - **Private（私有）**：仓库不会出现在 Docker Hub 搜索结果中，只有您和协作者可以访问。此外，如果您选择了组织的命名空间，那么具有适用角色或权限的人员也可以访问该仓库。更多详情，请参见[角色和权限](/security/roles-and-permissions/)。

   > [!NOTE]
   >
   > 对于创建新仓库的组织，如果您不确定选择哪种可见性，Docker 建议您选择 **Private（私有）**。

8. 选择 **Create**。

仓库创建后，会显示**常规**页面。您现在可以管理：

- [仓库信息](/docker-hub/repos/manage/information)
- [访问权限](/docker-hub/repos/manage/access)
- [镜像](/docker-hub/repos/manage/hub-images/)
- [自动化构建](/docker-hub/repos/manage/builds/)
- [Webhooks](/docker-hub/repos/manage/webhooks)
- [镜像安全洞察](/docker-hub/repos/manage/vulnerability-scanning)
