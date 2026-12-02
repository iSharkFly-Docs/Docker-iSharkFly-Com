---
title: 构建和分发套件
description: 构建和发布 v3 套件镜像，通过 Git 共享源代码，并为分发签名镜像。
---

# 构建和分发套件

> **可用性：** 早期访问

[创作套件](/ai/sandboxes/customize/author/)后，通过将镜像发布到注册表或将其源代码发布到 Git 来共享它。发布镜像可以让其他人无需自己构建套件。共享源代码让他们在创建沙箱时构建它。无论哪种方式，`sbx` 读取套件的描述符来配置沙箱。

本页展示如何发布和签名 v3 套件。要运行其他人共享的套件，请参阅[使用套件](/ai/sandboxes/customize/use-kits)。

## 发布镜像

使用 Docker Buildx 构建并发布您的套件作为 OCI 镜像。使用 `-f` 传递 YAML 描述符，源目录作为构建上下文：

```console
$ docker login
$ docker buildx build ./my-kit -f ./my-kit/my-kit.yaml \
    -t docker.io/<NAMESPACE>/my-kit:1.0.0 --push
```

将 `<NAMESPACE>` 替换为您可以推送的 Docker Hub 命名空间。Buildx 使用您的 `docker login` 凭据推送镜像。

在通过其注册表引用运行镜像之前推送它。`sbx` 拉取已发布的镜像。它无法使用仅存储在您主机 Docker 镜像存储中的镜像。在开发期间，您可以将本地源目录传递给 `sbx`。对于私有镜像，为您的沙箱配置[注册表凭据](/ai/sandboxes/configuration/credentials#registry-credentials)。

对 v3 套件使用 Buildx。`sbx kit pack`、`push` 和 `pull` 命令用于 v1 和 v2 套件。

### 支持两种 Linux 架构

要与使用不同机器的人共享套件，请为两种支持的 Linux 架构构建：

```console
$ docker buildx build ./my-kit -f ./my-kit/my-kit.yaml \
    --platform linux/amd64,linux/arm64 \
    -t docker.io/<NAMESPACE>/my-kit:1.0.0 --push
```

## 发布套件集

使用相同的 Buildx 命令发布集，使用 `-f` 传递其 YAML 描述符。构建获取 `kits:` 中列出的已发布镜像，检查它们的声明是否兼容，并将它们的文件和设置组合成一个镜像。有关完整示例，请参阅[组合套件集](/ai/sandboxes/customize/author/kit-sets)。

结果是人们可以直接使用的工作负载或混入镜像。它记录每个组件的清单摘要，标识构建中使用的确切镜像。更新组件的标签不会更改已发布的集。要共享更新，请重建集并发布另一个版本。如果您希望重建使用相同的组件镜像，请在 `kits:` 中的每个 `ref` 旁边添加 `digest`。

## 通过 Git 共享源代码

将套件的源目录提交到 Git 仓库，然后以此格式共享引用。使用 `dir` 选择套件目录，使用 `ref` 选择提交：

```text
git+https://github.com/<ORG>/<REPOSITORY>.git#ref=<COMMIT>&dir=my-kit
```

当有人从该引用创建沙箱时，`sbx` 从选定的提交构建套件。

## 签名和验证套件

签名您已发布的镜像，以便其他人可以验证谁签名了它：

```console
$ sbx kit sign docker.io/<NAMESPACE>/my-kit:1.0.0
$ sbx kit verify docker.io/<NAMESPACE>/my-kit:1.0.0 \
    --certificate-identity <SIGNER_IDENTITY> \
    --certificate-oidc-issuer <ISSUER_URL>
```

这些命令使用 Sigstore 签名，与 Cosign 兼容。示例无密钥签名，因此验证需要签名者的证书身份和 OpenID Connect 发行者。要改用密钥签名，请将 `--key cosign.key` 传递给 `sign`，将 `--key cosign.pub` 传递给 `verify`。

要在使用套件之前要求有效签名，请参阅[验证套件签名](/ai/sandboxes/customize/use-kits#verify-kit-signatures)。

作为源目录或 Git 引用共享的 V3 套件无法签名。如果您需要签名，请发布并签名 OCI 镜像。

## 发布格式

已发布的套件镜像包含套件的内容和描述符。Docker 镜像工具可以检查和分发它，Docker Sandboxes 在创建沙箱时读取描述符。

您还可以在沙箱内检查描述符，位于 `/usr/share/sandbox/kit/<stem>/`。有关镜像注释和文件布局，请参阅[发布镜像格式](https://github.com/docker/sandbox-kit-spec/blob/main/docs/spec/SPEC-v3.md#10-the-oci-layout)。

使用 `sbx` 运行工作负载及其套件描述符中声明的设置和钩子。使用 `docker run` 运行它仅使用镜像配置，因此这些设置和钩子不会应用。
