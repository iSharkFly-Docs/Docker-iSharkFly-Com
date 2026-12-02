---
title: Docker 加固镜像的欧盟数据驻留
description: 了解当您的 DHI 订阅位于欧盟地区时，Docker 如何在欧盟存储您的镜像副本和定制的 Docker 加固镜像，以及该地区的不同之处。
---

# Docker 加固镜像的欧盟数据驻留

> **订阅：** Docker 加固镜像 Select 或 Enterprise  
> **可用性：** Early Access（早期访问）

Docker 可以在欧盟地区为您的组织配置 Docker 加固镜像（DHI）订阅。当您的订阅位于欧盟地区时，Docker 会在欧盟存储您的镜像副本和定制镜像。

## 如何设置您的地区

Docker 在您的 DHI 订阅上设置地区。Docker 不会自动检测您的地区。要在欧盟地区配置您的订阅或更改其地区，请联系您的 Docker 客户代表或 <a href="https://www.docker.com/pricing/contact-sales/" id="dkr_docs_cs_dhi_eu_region" class="link" rel="noopener">Docker 销售</a>。

如果您计划使用欧盟地区，请在开始镜像之前请求它。在您的订阅移至欧盟地区之前创建的镜像将保留在其原始地区。

## 检查您的地区

1. 登录到 [Docker Hub](https://hub.docker.com)。
1. 选择 **My Hub**。
1. 在命名空间下拉菜单中，选择您的组织。
1. 选择 **Hardened Images** > **Manage**。

当您的订阅位于欧盟地区时，订阅标签会显示 **Your subscription (Region EU)**。当它仅显示 **Your subscription** 时，您的订阅位于默认的美国地区。

## Docker 在欧盟存储的内容

当您的订阅位于欧盟地区时，Docker 在欧盟存储以下内容：

- 当您[镜像 DHI 仓库](/dhi/how-to/mirror)到 Docker Hub 上的组织时，Docker 创建的仓库及其证明
- 您的[定制镜像](/dhi/how-to/customize)及其证明

您在定制中使用的 OCI 工件存储在您推送它们的仓库的地区。要将它们保留在欧盟，请将它们推送到欧盟地区的仓库。

您的地区不适用于您[镜像到第三方注册表](/dhi/how-to/mirror#mirror-a-dhi-repository-to-a-third-party-registry)的仓库。内容存储位置取决于您使用的注册表。

## 欧盟地区的证明

Docker 将证明与 Docker Hub 仓库中的镜像一起存储。对于镜像的仓库，Docker 仅复制构建镜像时创建的证明。Docker Scout 生成的证明（例如 VEX 声明和漏洞报告）在欧盟地区不可用。要查看哪些证明可用，请参阅[镜像证明](/dhi/explore/security-concepts/attestations#image-attestations)。

## 欧盟地区的限制

欧盟地区的镜像和定制与其他地区的工作方式相同，但有以下差异：

- 您不能[添加文件](/dhi/how-to/customize#inject-files-into-the-image)，这些文件是您在定制中直接编写的，例如配置文件或设置脚本。这不影响来自 OCI 工件的文件。您仍然可以添加包、OCI 工件和符号链接。
- Docker 不为您的镜像仓库或定制镜像提供 VEX 声明或漏洞报告。
- Docker 不会为欧盟地区的镜像仓库或定制镜像启用 Docker Scout 镜像分析。如果您为欧盟地区的仓库启用 Docker Scout 镜像分析，Docker Scout 处理的数据将存储在美国。
