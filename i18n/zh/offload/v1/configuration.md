---
title: 配置 Docker Offload v1
description: 了解如何为 Docker Offload v1 配置构建设置。
---

# 配置 Docker Offload v1

> **订阅：** Docker Offload 和 Docker Teams 或 Business 订阅  
> **要求：** Docker Desktop

您可以根据角色在不同级别配置 Docker Offload v1 设置。组织所有者可以为组织中的所有用户管理设置，而个人开发者可以在组织允许的情况下配置自己的 Docker Desktop 设置。

## 为组织管理设置

对于组织所有者，您可以为组织中的所有用户管理 Docker Offload v1 设置。有关更多详细信息，请参阅[管理 Docker 产品](/accounts/organization/manage/manage-products)。要查看 Docker Offload v1 的使用情况，请参阅 [Docker Offload v1 使用情况](/offload/v1/usage)。

## 在 Docker Desktop 中配置设置

对于开发者，如果组织允许，您可以在 Docker Desktop 中启用或禁用 Docker Offload。要管理此设置：

1. 打开 Docker Desktop 仪表板并登录。
2. 在 Docker Desktop 仪表板标题中选择设置图标。
3. 在**设置**中，选择 **Docker Offload**。
4. 切换**启用 Docker Offload**。启用后，您可以启动 Offload 会话。

### 迁移到当前版本的 Docker Offload

要使用 `docker offload create` 和 `docker --cloud`，请关闭**启用 Docker Offload**，并确保您的账户具有 Docker Agentic Platform 订阅。仅关闭该设置不会授予访问权限。有关更改的内容，请参阅 [Docker Offload](/offload/)。

您可以通过保持设置打开来继续使用 v1。两个版本不能同时运行。
