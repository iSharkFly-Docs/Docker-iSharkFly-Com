---
title: 添加和管理域
description: 添加、验证和管理域以控制用户访问并在 Docker 组织中启用自动配置
---

# 添加和管理域

> **订阅：** Business  
> **适用于：** 管理员

域管理允许您为组织添加和验证域，然后启用自动配置以在用户使用与您的已验证域匹配的电子邮件地址登录时自动添加用户。这种方法简化了用户管理，确保了一致的安全设置，并降低了未管理用户在没有可见性或控制的情况下访问 Docker 的风险。

本页提供了添加和删除域、配置自动配置以及审计未捕获用户的步骤。

## 添加和验证域

添加域需要验证以确认所有权。验证过程使用 DNS 记录来证明您控制该域。

### 添加域

1. 登录到 [Docker Home](https://app.docker.com) 并选择您的组织。如果您的组织是公司的一部分，请选择公司并在公司级别为组织配置域。
1. 选择 **Identity & auth**，然后选择 **Domain management**。
1. 选择 **Add a domain**。
1. 输入您的域并选择 **Add domain**。
1. 在弹出的模态框中，复制 **TXT Record Value** 以验证您的域。

### 验证域

验证通过将 TXT 记录添加到您的域名系统（DNS）主机来确认您拥有该域。DNS 更改可能需要最多 72 小时才能传播。Docker 会自动检查记录，并在识别更改后确认所有权。

> [!TIP]
>
> 记录名称字段确定 TXT 记录添加到域中的位置（根域或子域）。对于像 `example.com` 这样的根域，根据您的提供商使用 `@` 或将记录名称留空。不要输入像 docker、`docker-verification`、`www` 或您的域名这样的值，因为这些可能会指向错误的位置。请查看您的 DNS 提供商的文档以验证记录名称要求。

按照您的 DNS 提供商的步骤添加 **TXT Record Value**。如果未列出您的提供商，请使用"其他提供商"的步骤：

<Tabs :tabs="[{label:'AWS Route 53',value:'AWS Route 53'},{label:'Google Cloud DNS',value:'Google Cloud DNS'},{label:'GoDaddy',value:'GoDaddy'},{label:'其他提供商',value:'Other providers'}]">

<TabItem value="AWS Route 53">

1. 按照[使用 Amazon Route 53 控制台创建记录](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/resource-record-sets-creating.html)将您的 TXT 记录添加到 AWS。
1. 等待最多 72 小时进行 TXT 记录验证。
1. 返回到 **Identity & auth** 的 **Domain management** 页面，然后在您的域名旁边选择 **Verify**。

</TabItem>

<TabItem value="Google Cloud DNS">

1. 按照[使用 TXT 记录验证您的域](https://cloud.google.com/identity/docs/verify-domain-txt)将您的 TXT 记录添加到 Google Cloud DNS。
1. 等待最多 72 小时进行 TXT 记录验证。
1. 返回到 **Identity & auth** 的 **Domain management** 页面，然后在您的域名旁边选择 **Verify**。

</TabItem>

<TabItem value="GoDaddy">

1. 按照[添加 TXT 记录](https://www.godaddy.com/help/add-a-txt-record-19232)将您的 TXT 记录添加到 GoDaddy。
1. 等待最多 72 小时进行 TXT 记录验证。
1. 返回到 **Identity & auth** 的 **Domain management** 页面，然后在您的域名旁边选择 **Verify**。

</TabItem>

<TabItem value="Other providers">

1. 登录到您的域主机。
1. 使用来自 Docker 的 **TXT Record Value** 将 TXT 记录添加到您的 DNS 设置。
1. 等待最多 72 小时进行 TXT 记录验证。
1. 返回到 **Identity & auth** 的 **Domain management** 页面，然后在您的域名旁边选择 **Verify**。

</TabItem>

</Tabs>

## 审计未捕获用户的域

域审计识别未捕获的用户。未捕获的用户是使用与您的已验证域关联的电子邮件地址进行身份验证但不是您的 Docker 组织成员的 Docker 用户。

### 限制

域审计无法识别：

- 在未进行身份验证的情况下访问 Docker Desktop 的用户
- 使用没有与您的已验证域之一关联的电子邮件地址的账户进行身份验证的用户

要防止无法识别的用户访问 Docker Desktop，请[强制登录](/desktop/enterprise/enforce-sign-in/)。

### 运行域审计

1. 登录到 [Docker Home](https://app.docker.com) 并选择您的公司。
1. 选择 **Identity & auth**，然后选择 **Domain management**。
1. 在 **Domain audit** 中，选择 **Export Users** 以导出未捕获用户的 CSV 文件。

CSV 文件包含以下列：

- Name：Docker 用户的显示名称
- Username：用户的 Docker ID
- Email：用户的电子邮件地址

### 邀请未捕获的用户

您可以使用导出的 CSV 文件批量邀请未捕获的用户到您的组织。有关批量邀请用户的更多信息，请参阅[管理组织成员](/accounts/organization/manage/members)。

## 自动配置

[自动配置](/security/provisioning/auto-provisioning)在现有 Docker 用户的电子邮件地址与已验证的域匹配时，将其添加到组织。对于属于 SSO 连接的域，即时（JIT）配置优先于自动配置。

要比较 JIT、SCIM 和自动配置，请参阅[用户配置概述](/security/provisioning/)。

## 删除域

删除域会删除其 TXT 记录值并禁用任何关联的自动配置。

> [!WARNING]
>
> 删除域将禁用该域的自动配置并删除验证。此操作无法撤消。

要删除域：

1. 登录到 [Docker Home](https://app.docker.com) 并选择您的组织。如果您的组织是公司的一部分，请选择公司并在公司级别为组织配置域。
1. 选择 **Identity & auth**，然后选择 **Domain management**。
1. 对于要删除的域，选择 **Actions** 菜单，然后选择 **Delete domain**。
1. 要确认，请在弹出的模态框中选择 **Delete domain**。
