---
title: 代码签名
description: 了解 Docker Hardened Images 如何使用 Cosign 进行加密签名，以验证真实性、完整性和安全溯源。
---

# 代码签名

## 什么是代码签名？

代码签名是对软件构件（如 Docker 镜像）应用加密签名以验证其完整性和真实性的过程。通过对镜像进行签名，你可以确保自签名以来它未被更改，并且它来自受信任的来源。

在 Docker Hardened Images (DHIs) 的上下文中，代码签名使用 [Cosign](https://docs.sigstore.dev/) 实现，这是由 Sigstore 项目开发的工具。Cosign 能够对容器镜像进行安全且可验证的签名，增强软件供应链中的信任和安全性。

## 为什么代码签名很重要？

代码签名在现代软件开发和网络安全中发挥着至关重要的作用：

- 真实性：验证镜像是由受信任的来源创建的。
- 完整性：确保自签名以来镜像未被篡改。
- 合规性：帮助满足监管和组织安全要求。

## Docker Hardened Image 代码签名

每个 DHI 都使用 Cosign 进行加密签名，确保镜像未被篡改并来自受信任的来源。

## 为什么要签署你自己的镜像？

Docker Hardened Images 由 Docker 签名以证明其来源和完整性，但如果你正在构建扩展或使用 DHI 作为基础的应用程序镜像，你也应该签署自己的镜像。

通过签署你自己的镜像，你可以：

- 证明镜像是由你的团队或管道构建的
- 确保你的构建在推送后未被篡改
- 支持像 SLSA 这样的软件供应链框架
- 在部署工作流程中启用镜像验证

这在 CI/CD 环境中特别重要，你在这些环境中频繁构建和推送镜像，或者在任何镜像溯源必须可审计的场景中。

## 如何查看和使用代码签名

### 查看签名

你可以使用 Docker Scout 或 Cosign 验证 Docker Hardened Image 是否已签名且可信。

要列出附加到镜像的所有认证（包括签名元数据），请使用以下命令：

```console
$ docker scout attest list <image-name>:<tag>
```

> [!NOTE]
>
> 如果镜像已本地存在于你的设备上，你必须在镜像名称前加上 `registry://`。例如，使用
> `registry://dhi.io/python` 而不是 `dhi.io/python`。

要验证特定的签名认证（例如，SBOM、VEX、溯源）：

```console
$ docker scout attest get \
  --predicate-type <predicate-uri> \
  --verify \
  <image-name>:<tag>
```

> [!NOTE]
>
> 如果镜像已本地存在于你的设备上，你必须在镜像名称前加上 `registry://`。例如，使用
> `registry://dhi.io/python:3.13` 而不是 `dhi.io/python:3.13`。

例如：

```console
$ docker scout attest get \
  --predicate-type https://openvex.dev/ns/v0.2.0 \
  --verify \
  dhi.io/python:3.13
```

如果有效，Docker Scout 将确认签名并显示签名有效负载，以及验证镜像的等效 Cosign 命令。

### 签署镜像

要签署 Docker 镜像，请使用 [Cosign](https://docs.sigstore.dev/)。将 `<image-name>:<tag>` 替换为镜像名称和标签。

```console
$ cosign sign <image-name>:<tag>
```

此命令将提示你通过 OIDC 提供商（如 GitHub、Google 或 Microsoft）进行身份验证。成功验证后，Cosign 将生成短期证书并签署镜像。签名将存储在透明日志中并与注册表中的镜像关联。
