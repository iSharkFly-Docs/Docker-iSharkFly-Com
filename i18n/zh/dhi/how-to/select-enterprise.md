---
title: DHI Select 和 Enterprise 入门
description: 镜像存储库并开始使用适用于 Select 和 Enterprise 订阅的 Docker 加固镜像。
---

# DHI Select 和 Enterprise 入门

> **订阅：** Docker 加固镜像 Select 或 Enterprise

本指南向您展示如何开始使用 DHI Select 和 Enterprise 订阅。与 DHI Community 不同，此工作流程允许您将存储库镜像到 Docker Hub 上的组织命名空间，访问合规性变体（FIPS），自定义镜像，并获得 SLA 支持的更新。

## 前提条件

要使用此工作流程，您需要：

- 在您的 Docker Hub 命名空间中拥有组织所有者访问权限。
- 以下之一：
  - DHI Select 或 Enterprise 订阅。[联系 Docker 销售](https://www.docker.com/products/hardened-images/#compare)购买 DHI Enterprise 或[了解更多关于 DHI 计划的信息](/subscription-billing/plans/dhi)。
  - 有效的 DHI 试用。[开始免费 DHI 试用](https://hub.docker.com/hardened-images/start-free-trial)。
- [Docker Desktop](/desktop/release-notes) 4.65 或更高版本以使用 `docker dhi` CLI。

每个步骤（如适用）都会显示 Docker Hub 和命令行说明。您可以使用任一界面。

## 步骤 1：查找要使用的镜像

<Tabs :tabs="[{label:'Docker Hub',value:'Docker Hub'},{label:'命令行',value:'Command line'}]" group-id="interface">

<TabItem value="Docker Hub">

1. 访问 [Docker Hub](https://hub.docker.com/) 并登录。
2. 在左侧边栏中选择您的组织。
3. 导航到 **Hardened Images** > **Catalog**。
4. 使用搜索栏或筛选器查找镜像（例如，`python`、`node` 或 `golang`）。在此示例中，搜索 `python`。

   要搜索具有合规性变体（FIPS 或 STIG）的镜像，请选择 **Compliance** 并选择相关的合规性选项。

5. 选择 Python 存储库以查看其详细信息。

6. 选择 **Images** 以查看可用的镜像变体。

</TabItem>

<TabItem value="Command line">

1. 列出可用的镜像存储库：

   ```console
   $ docker dhi catalog list --type image
   ```

2. 要按名称和 FIPS 合规性筛选，请使用 `--filter` 和 `--fips` 标志：

   ```console
   $ docker dhi catalog list --filter python --fips
   ```

3. 获取存储库的镜像详细信息：

   ```console
   $ docker dhi catalog get python
   ```

</TabItem>

</Tabs>

继续下一步以镜像镜像。要深入了解探索镜像，请参阅[搜索和评估 Docker 加固镜像](/dhi/how-to/search-evaluate)。

## 步骤 2：镜像存储库

镜像会将 DHI 存储库复制到 Docker Hub 上的组织命名空间中。这使您能够接收 SLA 支持的 Docker 安全补丁，并使用自定义和合规性变体。只有组织所有者可以镜像存储库。

<Tabs :tabs="[{label:'Docker Hub',value:'Docker Hub'},{label:'命令行',value:'Command line'}]" group-id="interface">

<TabItem value="Docker Hub">

1. 在您在上一步中找到的镜像存储库详细信息页面中，选择 **Use this image** > **Mirror repository**。请注意，您必须登录 Docker Hub 才能执行此操作。
2. 选择 **Mirror**。
3. 等待镜像完成镜像。这可能需要几分钟。
4. 验证镜像的存储库显示在您的组织命名空间中，并带有 `dhi-` 前缀（例如，`dhi-python`）。

</TabItem>

<TabItem value="Command line">

要使用以下命令，您必须使用 Docker 令牌进行身份验证或配置 DHI CLI 身份验证。有关详细信息，请参阅[使用 DHI CLI](/dhi/tools/cli#configuration)。

1. 开始将存储库镜像到您的组织命名空间。将 `<your-org>` 替换为您的组织名称。

   ```console
   $ docker dhi mirror start --org <your-org> dhi/python,<your-org>/dhi-python
   ```

2. 等待镜像完成镜像。这可能需要几分钟。

3. 验证镜像的存储库。将 `<your-org>` 替换为您的组织名称。

   ```console
   $ docker dhi mirror list --org <your-org>
   ```

</TabItem>

</Tabs>

继续下一步以自定义镜像。要深入了解镜像镜像，请参阅[镜像存储库](/dhi/how-to/mirror)。

## 步骤 3：自定义镜像

DHI Select 和 Enterprise 的主要优势之一是能够自定义镜像的镜像。您可以添加系统软件包、配置设置或进行其他修改以满足组织的特定需求。

此示例展示了如何向镜像的 Python 镜像添加 `curl` 系统软件包。

<Tabs :tabs="[{label:'Docker Hub',value:'Docker Hub'},{label:'命令行',value:'Command line'}]" group-id="interface">

<TabItem value="Docker Hub">

1. 访问 Docker Hub 上的组织命名空间。
2. 导航到您的镜像存储库（例如，`dhi-python`）。
3. 选择 **Customizations**。
4. 选择 **Create customization**。
5. 搜索 `3-alpine3.23` 并选择任何一个镜像。
6. 在 **Add packages** 中，选择 **curl**。
7. 选择 **Next: Configure**。
8. 在 **Customization name** 中，输入 `python with curl`。
9. 选择 **Next: Review customization**。
10. 选择 **Create customization** 以启动构建。

自定义构建可能需要几分钟时间。转到镜像存储库的 **Customizations** 选项卡，查看 **Last build** 列以监控构建状态。

</TabItem>

<TabItem value="Command line">

要使用以下命令，您必须使用 Docker 令牌进行身份验证或配置 DHI CLI 身份验证。有关详细信息，请参阅[使用 DHI CLI](/dhi/tools/cli#configuration)。

1. 创建自定义。将 `<your-org>` 替换为您的组织名称。这将创建一个名为 `my-customization.yaml` 的文件，其中包含自定义详细信息。

   ```console
   $ docker dhi customization prepare --org <your-org> python 3-alpine3.23 \
       --destination <your-org>/dhi-python \
       --name "python with curl" \
       > my-customization.yaml
   ```

2. 将 `curl` 软件包添加到自定义中。您可以使用任何文本或代码编辑器编辑该文件。以下命令使用 `echo` 将必要的行添加到 YAML 文件中：

   ```console
   $ echo "contents:" >> my-customization.yaml
   $ echo "  packages:" >> my-customization.yaml
   $ echo "    - curl" >> my-customization.yaml
   ```

3. 应用自定义：

   ```console
   $ docker dhi customization create --org <your-org> my-customization.yaml
   ```

4. 验证已创建自定义：

   ```console
   $ docker dhi customization list --org <your-org>
   ```

自定义构建可能需要几分钟时间。要检查构建状态：

1. 访问 Docker Hub 上的组织命名空间。
2. 导航到您的镜像存储库（例如，`dhi-python`）。
3. 选择 **Customizations**。
4. 查看 **Last build** 列以监控构建状态。

</TabItem>

</Tabs>

要深入了解自定义，请参阅[自定义 Docker 加固镜像](/dhi/how-to/customize)。

## 步骤 4：拉取并运行自定义镜像

自定义构建完成后，您可以从 Docker Hub 上的组织命名空间拉取并运行自定义镜像。

1. 登录 Docker Hub：

   ```console
   $ docker login
   ```

2. 从您的组织拉取自定义镜像。将 `<your-org>` 替换为您的组织名称。自定义标签包含基于您的自定义名称的后缀。

   ```console
   $ docker pull <your-org>/dhi-python:3-alpine3.23_python-with-curl
   ```

3. 运行镜像并测试是否安装了 `curl`：

   ```console
   $ docker run --rm <your-org>/dhi-python:3-alpine3.23_python-with-curl curl --version
   ```

   这确认了 `curl` 软件包已成功添加到镜像中。

要深入了解使用镜像，请参阅：

- [使用 Docker 加固镜像](/dhi/how-to/use)以获取常规用法
- [使用 Helm chart](/dhi/how-to/helm)以使用 Helm 进行部署

## 步骤 5：删除自定义并停止镜像

要删除自定义并停止镜像存储库：

1. 访问 Docker Hub 上的组织命名空间。
2. 导航到您的镜像存储库（例如，`dhi-python`）。
3. 选择 **Customizations**。
4. 找到您要删除的自定义（例如，`python with curl`）。
5. 选择垃圾桶图标。
6. 选择 **Delete customization** 以确认删除。
7. 要停止镜像，请返回组织的存储库列表。
8. 找到镜像的存储库（例如，`dhi-python`）。
9. 选择 **Settings**。
10. 选择 **Stop mirroring**。
11. 选择 **Stop mirroring** 以确认。

## 下一步

您已经镜像、自定义并运行了 Docker 加固镜像。以下是继续的一些方法：

- [将现有应用程序迁移到 DHI](/dhi/migration/migrate-with-ai)：使用 Gordon 更新您的 Dockerfile 以使用 Docker 加固镜像作为基础。

- [验证 DHI](/dhi/how-to/verify)：使用 [Docker Scout](/scout/) 或 Cosign 等工具检查和验证签名的证明，如 SBOM 和来源。

- [扫描 DHI](/dhi/how-to/scan)：使用 Docker Scout 或其他扫描器分析镜像以识别已知的 CVE。
