---
title: 使用 DHI Terraform 提供程序
description: 使用 DHI Terraform 提供程序将镜像和自定义作为基础设施即代码进行管理。
---

# 使用 DHI Terraform 提供程序

[DHI Terraform 提供程序](https://registry.terraform.io/providers/docker-hardened-images/dhi/latest/docs)
让您可以将 Docker 加固镜像镜像和自定义作为
基础设施即代码进行管理。

## 安装和配置提供程序

将提供程序添加到您的 Terraform 配置：

```hcl
terraform {
  required_providers {
    dhi = {
      source = "docker-hardened-images/dhi"
    }
  }
}

provider "dhi" {
  docker_hub_username = var.docker_username
  docker_hub_password = var.docker_password
  organization        = var.org_name
}
```

您可以设置环境
变量，而不是在提供程序块中指定凭据：

| 变量 | 描述 |
|----------|-------------|
| `DOCKER_USERNAME` | Docker Hub 用户名或组织命名空间 |
| `DOCKER_PASSWORD` | Docker Hub 密码或个人/组织访问令牌 |
| `DHI_ORG` | 目标组织命名空间 |

您可以使用个人访问令牌 (PAT) 或组织
访问令牌 (OAT) 代替密码进行身份验证。使用 OAT 时，权限范围
适用：

- 列出镜像需要读取（拉取）访问权限。
- 创建或删除镜像需要推送访问权限。

## 资源

### `dhi_mirror`

在您的组织中管理镜像的 DHI 仓库。有关基于任务的示例，请参见[镜像 Docker
加固镜像仓库](/dhi/how-to/mirror)。

有关资源属性的完整列表，请参见 [Terraform Registry
文档](https://registry.terraform.io/providers/docker-hardened-images/dhi/latest/docs/resources/mirror)。

### `dhi_customization`

管理应用于镜像仓库的镜像自定义。有关基于任务的示例，请参见[自定义
Docker 加固镜像](/dhi/how-to/customize)。

有关资源属性的完整列表，请参见 [Terraform Registry
文档](https://registry.terraform.io/providers/docker-hardened-images/dhi/latest/docs/resources/customization)。
