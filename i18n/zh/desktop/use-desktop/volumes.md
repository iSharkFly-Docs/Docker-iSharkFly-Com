---
title: 探索 Docker Desktop 中的卷视图
description: 了解您可以在 Docker Dashboard 的卷视图中执行哪些操作
---

# 探索 Docker Desktop 中的卷视图

Docker Desktop 中的**卷**视图允许您创建、检查、删除、克隆、清空、导出和导入 [Docker 卷](/engine/storage/volumes)。您还可以浏览卷中的文件和文件夹，并查看哪些容器正在使用它们。

## 查看您的卷

您可以查看有关卷的以下信息：

- 名称：卷的名称。
- 状态：卷是否被容器使用。
- 创建时间：卷创建于多久之前。
- 大小：卷的大小。
- 计划导出：是否有活动的计划导出。

默认情况下，**卷**视图显示所有卷的列表。

您可以通过以下方式过滤和排序卷，以及修改显示的列：

- 按名称过滤卷：使用**搜索**字段。
- 按状态过滤卷：在搜索栏右侧，按**使用中**或**未使用**过滤卷。
- 排序卷：选择列名以对卷进行排序。
- 自定义列：在搜索栏右侧，选择要显示的卷信息。

## 创建卷

您可以使用以下步骤创建空卷。或者，如果您[启动带有尚不存在的卷的容器](/engine/storage/volumes#start-a-container-with-a-volume)，Docker 会为您创建卷。

创建卷：

1. 在**卷**视图中，选择**创建**按钮。
2. 在**新建卷**模态框中，指定卷名称，然后选择**创建**。

要将卷与容器一起使用，请参阅[使用卷](/engine/storage/volumes#start-a-container-with-a-volume)。

## 检查卷

### 检查卷

要探索特定卷的详细信息，请从列表中选择一个卷。这将打开详细视图，包含三个选项卡。

#### 使用中的容器

**使用中的容器**选项卡显示使用该卷的容器名称、镜像名称、容器使用的端口号和目标。目标是容器内的路径，提供对卷中文件的访问。

#### 存储的数据

**存储的数据**选项卡显示卷中的文件和文件夹及其文件大小。

- 右键单击文件或文件夹以保存它，选择**另存为...**，然后指定下载位置。
- 要从卷中删除文件或文件夹，右键单击它，选择**删除**，然后确认。
- 要直接编辑文本文件，双击它以在内置编辑器中打开。未保存的更改会在编辑器中指示，您可以将它们保存回卷。

#### 导出

**导出**选项卡允许您导出卷、查看过去导出的日志以及管理计划导出。请参阅[导出卷](#export-a-volume)。

## 克隆卷

克隆卷会创建一个新卷，其中包含克隆卷中所有数据的副本。克隆一个或多个正在运行的容器使用的卷时，容器会在 Docker 克隆数据时暂时停止，然后在克隆过程完成后重新启动。

克隆卷：

1. 登录 Docker Desktop。您必须登录才能克隆卷。
2. 在**卷**视图中，选择要克隆的卷的**操作**列中的**克隆**图标。
3. 在**克隆卷**模态框中，指定**卷名称**，然后选择**克隆**。

## 删除一个或多个卷

删除卷会删除卷及其所有数据。当容器正在使用卷时，即使容器已停止，您也无法删除该卷。您必须先停止并删除使用该卷的任何容器，然后才能删除该卷。

删除卷：

1. 在**卷**视图中，选择要删除的卷的**操作**列中的**删除**图标。
2. 在**删除卷？**模态框中，选择**永久删除**。

删除多个卷：

1. 在**卷**视图中，选择要删除的所有卷旁边的复选框。
2. 选择**删除**。
3. 在**删除卷？**模态框中，选择**永久删除**。

## 清空卷

清空卷会删除卷的所有数据，但不会删除卷本身。清空一个或多个正在运行的容器使用的卷时，容器会在 Docker 清空数据时暂时停止，然后在清空过程完成后重新启动。

清空卷：

1. 登录 Docker Desktop。您必须登录才能清空卷。
2. 在**卷**视图中，选择要清空的卷。
3. 在**导入**旁边，选择**更多卷操作**图标，然后选择**清空卷**。
4. 在**清空卷？**模态框中，选择**清空**。

## 导出卷

您可以将卷的内容导出到本地文件、本地镜像、Docker Hub 中的镜像或支持的云提供商。当从一个或多个正在运行的容器使用的卷导出内容时，容器会在 Docker 导出内容时暂时停止，然后在导出过程完成后重新启动。

您可以[立即导出卷](#export-a-volume-now)或[计划定期导出](#schedule-a-volume-export)。

### 立即导出卷

1. 登录 Docker Desktop。您必须登录才能导出卷。
2. 在**卷**视图中，选择要导出的卷。
3. 选择**导出**选项卡。
4. 选择**快速导出**。
5. 选择是将卷导出到**本地或 Hub 存储**还是**外部云存储**，然后根据您的选择指定以下其他详细信息。

   <Tabs :tabs="[{label:'本地或 Hub 存储',value:'Local or Hub storage'},{label:'外部云存储',value:'External cloud storage'}]">

   <TabItem value="Local or Hub storage">


   - **本地文件**：指定文件名并选择文件夹。
   - **本地镜像**：选择要将内容导出到的本地镜像。镜像中的任何现有数据都将被导出的内容替换。
   - **新镜像**：为新镜像指定名称。
   - **仓库**：指定 Docker Hub 仓库。

   </TabItem>

   <TabItem value="External cloud storage">

   您必须拥有 [Docker Business 订阅](https://www.docker.com/pricing?ref=Docs&refAction=DocsDesktopVolumes)才能导出到外部云提供商。

   选择您的云提供商，然后指定要上传到存储的 URL。
   请参阅您的云提供商的以下文档以了解如何获取 URL。

   - Amazon Web Services：[使用 AWS SDK 创建 Amazon S3 的预签名 URL](https://docs.aws.amazon.com/AmazonS3/latest/userguide/example_s3_Scenario_PresignedUrl_section.html)
   - Microsoft Azure：[生成 SAS 令牌和 URL](https://learn.microsoft.com/en-us/azure/data-explorer/kusto/api/connection-strings/generate-sas-token)
   - Google Cloud：[创建签名 URL 以上传对象](https://cloud.google.com/storage/docs/access-control/signing-urls-with-helpers#upload-object)

   </TabItem>

   </Tabs>

6. 选择**保存**。

### 计划卷导出

1. 登录 Docker Desktop。您必须登录并拥有付费 [Docker 订阅](https://www.docker.com/pricing?ref=Docs&refAction=DocsDesktopVolumes)才能计划卷导出。
2. 在**卷**视图中，选择要导出的卷。
3. 选择**导出**选项卡。
4. 选择**计划导出**。
5. 在**重复**中，选择导出发生的频率，然后根据您的选择指定以下其他详细信息。

   - **每日**：指定每天备份的时间。
   - **每周**：指定一天或多天以及每周备份的时间。
   - **每月**：指定每月的哪一天以及备份的时间。

6. 选择是将卷导出到**本地或 Hub 存储**还是**外部云存储**，然后根据您的选择指定以下其他详细信息。
   
   <Tabs :tabs="[{label:'本地或 Hub 存储',value:'Local or Hub storage'},{label:'外部云存储',value:'External cloud storage'}]">

   <TabItem value="Local or Hub storage">


   - **本地文件**：指定文件名并选择文件夹。
   - **本地镜像**：选择要将内容导出到的本地镜像。镜像中的任何现有数据都将被导出的内容替换。
   - **新镜像**：为新镜像指定名称。
   - **仓库**：指定 Docker Hub 仓库。

   </TabItem>

   <TabItem value="External cloud storage">

   您必须拥有 [Docker Business 订阅](https://www.docker.com/pricing?ref=Docs&refAction=DocsDesktopVolumes)才能导出到外部云提供商。

   选择您的云提供商，然后指定要上传到存储的 URL。
   请参阅您的云提供商的以下文档以了解如何获取 URL。

   - Amazon Web Services：[使用 AWS SDK 创建 Amazon S3 的预签名 URL](https://docs.aws.amazon.com/AmazonS3/latest/userguide/example_s3_Scenario_PresignedUrl_section.html)
   - Microsoft Azure：[生成 SAS 令牌和 URL](https://learn.microsoft.com/en-us/azure/data-explorer/kusto/api/connection-strings/generate-sas-token)
   - Google Cloud：[创建签名 URL 以上传对象](https://cloud.google.com/storage/docs/access-control/signing-urls-with-helpers#upload-object)

   </TabItem>

   </Tabs>

7. 选择**保存**。

## 导入卷

您可以导入本地文件、本地镜像或来自 Docker Hub 的镜像。卷中的任何现有数据都将被导入的内容替换。当导入内容到一个或多个正在运行的容器使用的卷时，容器会在 Docker 导入内容时暂时停止，然后在导入过程完成后重新启动。

导入卷：

1. 登录 Docker Desktop。您必须登录才能导入卷。
2. 可选：[创建](#create-a-volume)一个新卷以将内容导入其中。
3. 选择要将内容导入到的卷。
4. 选择**导入**。
5. 选择内容来源，然后根据您的选择指定以下其他详细信息：

   - **本地文件**：选择包含内容的文件。
   - **本地镜像**：选择包含内容的本地镜像。
   - **仓库**：指定包含内容的 Docker Hub 镜像。

6. 选择**导入**。

## 其他资源

- [持久化容器数据](https://docs.docker.com/learn/content/keep-data-with-volumes-and-bind-mounts/)
- [使用卷](/engine/storage/volumes)
