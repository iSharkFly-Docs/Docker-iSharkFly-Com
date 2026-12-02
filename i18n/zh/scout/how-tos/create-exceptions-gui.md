---
title: 使用 GUI 创建异常
description: 使用 Docker Scout 仪表板或 Docker Desktop 为镜像中的漏洞创建异常。
---

# 使用 GUI 创建异常

Docker Scout 仪表板和 Docker Desktop 提供了一个用户友好的界面
用于为容器镜像中发现的漏洞创建[异常](/scout/explore/exceptions)。
异常允许您确认已接受的风险或解决镜像分析中的误报。

## 前提条件

要在 Docker Scout 仪表板或 Docker Desktop 中创建异常，您需要一个 Docker
账户，并对拥有该镜像的 Docker 组织具有 **Editor** 或 **Owner** 权限。

## 步骤

要使用 Docker Scout 仪表板或 Docker Desktop 为镜像中的漏洞创建异常：

<Tabs :tabs="[{label:'Docker Scout 仪表板',value:'Docker Scout Dashboard'},{label:'Docker Desktop',value:'Docker Desktop'}]">

<TabItem value="Docker Scout Dashboard">

1. 转到[镜像页面](https://scout.docker.com/reports/images)。
2. 选择包含您想要为其创建异常的漏洞的镜像标签。
3. 打开 **Image layers** 选项卡。
4. 选择包含您想要为其创建异常的漏洞的层。
5. 在 **Vulnerabilities** 选项卡中，查找您想要为其创建异常的漏洞。
   漏洞按软件包分组。找到包含您想要为其创建异常的漏洞的软件包，
   然后展开该软件包。
6. 选择漏洞旁边的 **Create exception** 按钮。

选择 **Create exception** 按钮会打开 **Create exception** 侧面板。
在此面板中，您可以提供异常的详细信息：

- **异常类型**：异常的类型。唯一支持的类型是：

  - **已接受的风险**：由于安全风险很小、修复成本高、依赖上游修复或
    类似原因，该漏洞未得到解决。
  - **误报**：该漏洞在您的特定使用场景、配置中不存在安全风险，
    或者因为有措施阻止了利用

    如果您选择 **误报**，您必须提供该漏洞为何是误报的理由：

- **附加详细信息**：您想要提供的有关异常的任何附加信息。

- **范围**：异常的范围。范围可以是：

  - **镜像**：异常适用于所选镜像。
  - **仓库中的所有镜像**：异常适用于仓库中的所有镜像。
  - **特定仓库**：异常适用于指定仓库中的所有镜像。
  - **我的组织中的所有镜像**：异常适用于您组织中的所有镜像。

- **软件包范围**：异常的范围。软件包范围可以是：

  - **所选软件包**：异常适用于所选软件包。
  - **任何软件包**：异常适用于受此 CVE 影响的所有软件包。

填写完详细信息后，选择 **Create** 按钮创建异常。

异常现已创建，并纳入您所选镜像的分析结果中。
异常还会列在 Docker Scout 仪表板中
[漏洞页面](https://scout.docker.com/reports/vulnerabilities/exceptions)
的 **Exceptions** 选项卡上。

</TabItem>

<TabItem value="Docker Desktop">

1. 在 Docker Desktop 中打开 **Images** 视图。
2. 打开 **Hub** 选项卡。
3. 选择包含您想要为其创建异常的漏洞的镜像标签。
4. 选择包含您想要为其创建异常的漏洞的层。
5. 在 **Vulnerabilities** 选项卡中，查找您想要为其创建异常的漏洞。
6. 选择漏洞旁边的 **Create exception** 按钮。

选择 **Create exception** 按钮会打开 **Create exception** 侧面板。
在此面板中，您可以提供异常的详细信息：

- **异常类型**：异常的类型。唯一支持的类型是：

  - **已接受的风险**：由于安全风险很小、修复成本高、依赖上游修复或
    类似原因，该漏洞未得到解决。
  - **误报**：该漏洞在您的特定使用场景、配置中不存在安全风险，
    或者因为有措施阻止了利用

    如果您选择 **误报**，您必须提供该漏洞为何是误报的理由：

- **附加详细信息**：您想要提供的有关异常的任何附加信息。

- **范围**：异常的范围。范围可以是：

  - **镜像**：异常适用于所选镜像。
  - **仓库中的所有镜像**：异常适用于仓库中的所有镜像。
  - **特定仓库**：异常适用于指定仓库中的所有镜像。
  - **我的组织中的所有镜像**：异常适用于您组织中的所有镜像。

- **软件包范围**：异常的范围。软件包范围可以是：

  - **所选软件包**：异常适用于所选软件包。
  - **任何软件包**：异常适用于受此 CVE 影响的所有软件包。

填写完详细信息后，选择 **Create** 按钮创建异常。

异常现已创建，并纳入您所选镜像的分析结果中。
异常还会列在 Docker Scout 仪表板中
[漏洞页面](https://scout.docker.com/reports/vulnerabilities/exceptions)
的 **Exceptions** 选项卡上。

</TabItem>

</Tabs>
