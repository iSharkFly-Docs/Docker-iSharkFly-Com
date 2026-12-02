---
title: 从 GitHub 和 BitBucket 配置自动化构建
description: 链接到 GitHub 和 BitBucket
---

# 从 GitHub 和 BitBucket 配置自动化构建

> [!WARNING]
> Docker Hub 自动化构建是一个已弃用的功能。
> 它将在 2027 年 4 月 1 日完全退役。
> 请参阅[迁移指南](/docker-hub/repos/manage/builds/migrate)以迁移到受支持的 CI/CD 工作流。

> [!NOTE]
>
> 自动化构建需要 Docker Pro、Team 或 Business 订阅。


要自动构建和测试镜像，您需要将托管的源代码服务链接到 Docker Hub，以便它可以访问您的源代码仓库。您可以为用户帐户或组织配置此链接。

如果要为团队链接源代码提供程序以创建自动构建，请在链接帐户之前，按照说明为团队[创建服务帐户](/docker-hub/repos/manage/builds/setup#service-users-for-team-autobuilds)。

## 链接到 GitHub 用户帐户

1. 登录 Docker Hub。

2. 选择 **My Hub** > **Settings** > **Linked accounts**。

3. 选择要链接的源提供程序的 **Link provider**。

    如果您想取消链接当前的 GitHub 帐户并重新链接到新的 GitHub 帐户，请确保在通过 Docker Hub 链接之前完全退出 [GitHub](https://github.com/)。


4. 查看 **Docker Hub Builder** OAuth 应用程序的设置。

    ![授予对 GitHub 帐户的访问权限](/assets/docker-hub/repos/manage/builds/images/authorize-builder.png)

    > [!NOTE]
    >
    > 如果您是任何 GitHub 组织的所有者，您可能会在此屏幕上看到授予 Docker Hub 访问它们的选项。您还可以单独编辑组织的第三方访问设置以授予或撤销 Docker Hub 的访问权限。请参阅[授予对 GitHub 组织的访问权限](/docker-hub/repos/manage/builds/link-source#grant-access-to-a-github-organization)以了解更多信息。

5. 选择 **Authorize docker** 以保存链接。

### 授予对 GitHub 组织的访问权限

如果您是 GitHub 组织的所有者，您可以授予或撤销 Docker Hub 对组织仓库的访问权限。根据 GitHub 组织的设置，您可能需要是组织所有者。

如果组织之前未授予或撤销特定访问权限，您通常可以在链接用户帐户的同时授予访问权限。在这种情况下，链接帐户屏幕中组织名称旁边会出现 **Grant access** 按钮，如下所示。如果此按钮未出现，您必须手动授予应用程序的访问权限。

要手动授予 Docker Hub 对 GitHub 组织的访问权限：

1. 使用上述说明链接您的用户帐户。

2. 从您的 GitHub 帐户设置中，找到左下角的 **Organization settings** 部分。

3. 选择要授予 Docker Hub 访问权限的组织。

4. 选择 **Third-party access**。

    该页面显示第三方应用程序及其访问状态的列表。

5. 选择 **Docker Hub Builder** 旁边的铅笔图标。

6. 选择组织旁边的 **Grant access**。

### 撤销对 GitHub 组织的访问权限

要撤销 Docker Hub 对组织 GitHub 仓库的访问权限：

1. 从您的 GitHub 帐户设置中，找到左下角的 **Organization settings** 部分。

2. 选择要撤销 Docker Hub 访问权限的组织。

3. 从组织配置文件菜单中，选择 **Third-party access**。
    该页面显示第三方应用程序及其访问状态的列表。

4. 选择 Docker Hub Builder 旁边的铅笔图标。

5. 在下一页上，选择 **Deny access**。

### 取消链接 GitHub 用户帐户

要撤销 Docker Hub 对您 GitHub 帐户的访问权限，您必须从 Docker Hub 和您的 GitHub 帐户中取消链接它。

1. 选择 **My Hub** > **Settings** > **Linked accounts**。

2. 选择要删除的源提供程序旁边的 **Unlink provider**。

3. 转到您的 GitHub 帐户的 **Settings** 页面。

4. 在左侧导航栏中选择 **Applications**。

5. 选择 Docker Hub Builder 应用程序右侧的 `...` 菜单并选择 **Revoke**。

> [!NOTE]
>
> 配置为自动化构建源的每个仓库都包含一个 webhook，用于通知 Docker Hub 仓库中的更改。
> 当您撤销对源代码提供程序的访问权限时，此 webhook 不会自动删除。

## 链接到 Bitbucket 用户帐户

1. 使用您的 Docker ID 登录 Docker Hub。

2. 选择 **My Hub** > **Settings** > **Linked accounts**。

3. 选择要链接的源提供程序的 **Link provider**。

4. 如有必要，登录 Bitbucket。

5. 在出现的页面上，选择 **Grant access**。

### 取消链接 Bitbucket 用户帐户

要永久撤销 Docker Hub 对您 Bitbucket 帐户的访问权限，您必须从 Docker Hub 中取消链接它，并撤销您的 Bitbucket 帐户中的授权。

1. 登录 Docker Hub。

2. 选择 **My Hub** > **Settings** > **Linked accounts**。

3. 选择要删除的源提供程序旁边的 **Unlink provider**。

> [!IMPORTANT]
> 在 Docker Hub 上取消链接帐户后，您还必须在 Bitbucket 端撤销授权。

要在您的 Bitbucket 帐户中撤销授权：

1. 转到您的 Bitbucket 帐户并导航到 [**Bitbucket settings**](https://bitbucket.org/account/settings/app-authorizations/)。

2. 在出现的页面上，选择 **OAuth**。

3. 选择 Docker Hub 行旁边的 **Revoke**。

![Bitbucket 授权撤销页面](/assets/docker-hub/repos/manage/builds/images/bitbucket-revoke.png)

> [!NOTE]
>
> 配置为自动化构建源的每个仓库都包含一个 webhook，用于通知 Docker Hub 仓库中的更改。当您撤销对源代码提供程序的访问权限时，此 webhook 不会自动删除。
