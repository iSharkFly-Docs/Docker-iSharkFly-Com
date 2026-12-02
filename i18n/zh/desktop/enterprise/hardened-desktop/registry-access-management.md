---
title: 注册中心访问管理
description: 通过注册中心访问管理控制开发者可以通过 Docker Desktop 访问哪些容器注册中心。
---

# 注册中心访问管理

> **订阅：** 企业版  
> **适用对象：** 管理员

注册中心访问管理（RAM）允许管理员控制开发者可以通过 Docker Desktop 访问哪些容器注册中心。这种基于 DNS 级别的过滤将拉取和推送限制为已批准的注册中心。

RAM 可与云注册中心、本地注册中心和注册中心镜像配合使用。您可以允许任何主机名或域，但您还必须在允许列表中包含重定向域（例如，某些注册中心的 `s3.amazonaws.com`）。

## 支持的注册中心

注册中心访问管理适用于任何容器注册中心，包括：

- Docker Hub（默认允许）
- 云注册中心：Amazon ECR、Google Artifact Registry、Azure Container Registry
- 基于 Git 的注册中心：GitHub Container Registry、GitLab Container Registry
- 本地解决方案：Nexus、Artifactory、Harbor
- 注册中心镜像：包括 Docker Hub 镜像

## 前提条件

在配置注册中心访问管理之前，您必须：

- [强制登录](/desktop/enterprise/enforce-sign-in/)。注册中心访问管理仅在用户使用组织凭据登录 Docker Desktop 时生效。
- 使用[组织访问令牌（OAT）](/security/access-tokens/organization-access-tokens)进行身份验证
- 拥有 Docker 企业版订阅

## 配置注册中心权限

1. 登录 [Docker Home](https://app.docker.com) 并从左上角的账户下拉菜单中选择您的组织。
1. 选择 **Docker Desktop**，然后选择 **Registry Access**。
1. 使用切换按钮打开注册中心访问。默认情况下，Docker Hub 在注册中心列表中启用。
1. 要添加注册中心，选择 **Add registry** 并提供 **Registry address** 和 **Registry nickname**。
1. 选择 **Create**。您最多可以添加 100 个注册中心。
1. 验证您的注册中心出现在注册中心列表中，然后选择 **Save changes**。

> [!NOTE]
>
> 策略更改可能需要长达 24 小时才能传播。要立即应用更改，请要求开发者注销并重新登录 Docker Desktop。

如果开发者属于具有不同 RAM 策略的多个组织，则仅强制执行配置文件中第一个组织的策略。

> [!TIP]
>
> RAM 限制也适用于通过 URL 获取内容的 Dockerfile `ADD` 指令。在使用带有 URL 的 `ADD` 时，请在允许列表中包含受信任的注册中心域。
>
> RAM 专为容器注册中心设计，而非通用 URL（如包镜像或存储服务）。添加过多域可能会导致错误或达到系统限制。

## 验证限制是否有效

用户使用其组织凭据登录 Docker Desktop 后，注册中心访问管理立即生效。

当用户尝试从被阻止的注册中心拉取时：

```console
$ docker pull blocked-registry.com/image:tag
Error response from daemon: registry access to blocked-registry.com is not allowed
```

允许的注册中心访问正常工作：

```console
$ docker pull allowed-registry.com/image:tag
# 拉取成功
```

注册中心限制适用于所有 Docker 操作，包括拉取、推送和引用外部注册中心的构建。

## 注册中心限制和平台约束

注册中心访问管理具有以下限制和特定于平台的行为：

- 最大允许列表大小：每个组织 100 个注册中心或域
- 基于 DNS 的过滤：限制在主机名级别工作，而不是 IP 地址
- 需要重定向域：包括注册中心重定向到的所有域（CDN 端点、存储服务）
- Windows 容器：默认情况下不限制 Windows 镜像操作。在 Docker Desktop 设置中打开**对 Windows Docker 守护进程使用代理**以应用限制
- WSL 2 要求：需要 Linux 内核 5.4 或更高版本。限制适用于所有 WSL 2 发行版

## 构建和部署限制

注册中心访问管理不限制以下场景：

- 使用 Kubernetes 驱动程序的 Docker Buildx
- 使用自定义 Docker 容器驱动程序的 Docker Buildx
- 某些 Docker Debug 和 Kubernetes 镜像拉取（即使 Docker Hub 被阻止）
- 注册中心镜像先前缓存的镜像如果源注册中心受到限制，仍可能被阻止

## 安全绕过注意事项

用户可能会通过以下方式绕过注册中心访问管理：

- 本地代理或 DNS 操纵
- 从 Docker Desktop 注销（除非强制登录）
- Docker Desktop 控制之外的网络级修改

要最大限度地提高安全有效性：

- [强制登录](/desktop/enterprise/enforce-sign-in/)以防止通过注销绕过
- 实施额外的网络级控制以实现完全保护
- 将注册中心访问管理作为更广泛安全策略的一部分使用

## 注册中心允许列表最佳实践

- 包括所有注册中心域。某些注册中心会重定向到多个域。对于 AWS ECR，包括：

  ```text
  your-account.dkr.ecr.us-west-2.amazonaws.com
  amazonaws.com
  s3.amazonaws.com
  ```

- 定期维护允许列表：
  - 定期删除未使用的注册中心
  - 根据需要添加新批准的注册中心
  - 更新可能已更改的域名
  - 通过 Docker Desktop 分析监控注册中心使用情况
- 测试配置更改：
  - 在允许列表更新后验证注册中心访问
  - 确认包含所有必要的重定向域
  - 确保开发工作流不受干扰
- 与[增强容器隔离](/desktop/enterprise/hardened-desktop/enhanced-container-isolation/)结合使用以实现更广泛的 Desktop 安全
