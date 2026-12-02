---
title: 命名空间访问控制
description: 控制组织成员是否可以将内容推送到其在 Docker Hub 上的个人命名空间
---

# 命名空间访问控制

> **订阅：** 企业版  
> **适用对象：** 管理员

命名空间访问控制允许组织管理员控制组织的所有成员是否可以将内容推送到其在 Docker Hub 上的个人命名空间。这可以防止组织意外将镜像发布到已批准的受管理位置之外。

启用命名空间访问控制后，组织成员仍然可以查看和拉取其个人命名空间中的镜像，并继续访问所有现有仓库和内容。但是，他们无法创建新仓库或将新镜像推送到其个人命名空间。

> [!IMPORTANT]
>
> 对于属于多个组织的用户，如果在任何组织中启用了命名空间访问控制，则该用户无法推送到其个人命名空间，也无法在其个人命名空间中创建新仓库。

### 配置命名空间访问控制

要配置命名空间访问控制：

1. 登录 [Docker Home](https://app.docker.com/) 并从左上角的账户下拉菜单中选择您的组织。
2. 选择 **Docker Desktop**，然后选择 **Namespace access**。
3. 使用切换按钮启用或禁用命名空间访问控制。
4. 选择 **Save changes**。

启用命名空间访问控制后，组织成员仍然可以查看其个人命名空间和现有仓库，但他们无法创建任何新仓库或将任何新镜像推送到现有仓库。

### 验证访问限制

配置命名空间访问控制后，测试限制是否正常工作。

在尝试推送到您个人命名空间中的现有仓库后，您将看到如下错误消息：

```console
$ docker push <personal-namespace>/<image>:<tag>
Unavailable
authentication required - namespace access restriction from an organization you belong to prevents pushing new content in your personal namespace. Restriction applied by: <organizations>. Please contact your organization administrator
```
