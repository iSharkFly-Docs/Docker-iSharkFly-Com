---
title: Microsoft Dev Box 中的 Docker Desktop
description: 了解在 Microsoft Dev Box 中设置 Docker Desktop 的好处和方法
---

# Microsoft Dev Box 中的 Docker Desktop

> [!IMPORTANT]
>
> Microsoft 已宣布停用 Microsoft Dev Box。该服务于 2026 年 9 月 14 日进入关闭期，并将于 2028 年 9 月 18 日 17:00 UTC 完全停用。Microsoft 建议过渡到 Windows 365 或其他解决方案。请参阅 [Microsoft Dev Box 停用指南](https://learn.microsoft.com/en-us/azure/dev-box/dev-box-retirement-guide)。
>
> 要在 Windows 365 Cloud PC 或其他托管 Windows 机器上部署 Docker Desktop，请使用带有 [Intune](/desktop/enterprise/enterprise-deployment/use-intune) 的 [MSI 安装程序](/desktop/enterprise/enterprise-deployment/msi-install-and-configure)。

Docker Desktop 在 Microsoft Azure Marketplace 中作为预配置镜像提供，可与 Microsoft Dev Box 配合使用，允许开发人员快速在云中设置一致的开发环境。

Microsoft Dev Box 提供基于云的预配置开发人员工作站，允许您编码、构建和测试应用程序，而无需配置本地开发环境。适用于 Microsoft Dev Box 的 Docker Desktop 镜像预装了 Docker Desktop 及其依赖项，为您提供一个即用的容器化开发环境。

## 主要优势

- 预装 Docker Desktop、WSL2 和依赖项
- 每个团队成员拥有相同的环境
- 比典型的本地机器拥有更多的计算和存储资源
- 会话状态在使用期间保持
- 适用于您现有的 Docker 订阅

## 设置

### 先决条件

- Azure 订阅
- 访问 Microsoft Dev Box
- Docker 订阅（Pro、Team 或 Business）。您可以通过以下任一订阅选项在 Microsoft Dev Box 中使用 Docker Desktop：
  - 现有或新的 Docker 订阅
  - 通过 Azure Marketplace 购买的新 Docker 订阅
  - 为您的组织配置了 SSO 的 Docker Business 订阅

### 在 Dev Box 中设置 Docker Desktop

1. 导航到 Azure Marketplace 中的 [Docker Desktop for Microsoft Dev Box](https://azuremarketplace.microsoft.com/en-us/marketplace/apps/dockerinc1694120899427.devbox_azuremachine?tab=Overview) 列表。
1. 选择 **Get It Now** 将虚拟机镜像添加到您的订阅。
1. 按照 Azure 工作流完成设置。
1. 根据您组织的设置，使用镜像创建 VM、分配给 Dev Center 或创建 Dev Box Pool。

### 激活 Docker Desktop

一旦使用 Docker Desktop 镜像配置了 Dev Box：

1. 启动您的 Dev Box 实例。
1. 启动 Docker Desktop。
1. 使用您的 Docker ID 登录。

## 支持

对于以下相关问题：

- Docker Desktop 配置、使用或许可：通过 [Docker Support](https://hub.docker.com/support) 创建支持案例。
- Dev Box 创建、Azure 门户配置或网络：联系 Azure Support。

## 限制

- Microsoft Dev Box 仅在 Windows 10 和 11 上可用（不支持 Linux VM）。
- 性能可能因您的 Dev Box 配置和网络条件而异。
