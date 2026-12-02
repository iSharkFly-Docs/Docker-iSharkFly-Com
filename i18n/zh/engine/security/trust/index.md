---
title: Docker 中的内容信任
description: 在 Docker 中启用内容信任
---

# Docker 中的内容信任

在网络系统之间传输数据时，信任是一个核心问题。特别是当通过互联网等不受信任的媒介进行通信时，确保系统操作的所有数据的完整性和发布者身份至关重要。您使用 Docker Engine 将镜像（数据）推送和拉取到公共或私有注册表。内容信任使您能够验证从注册表通过任何渠道接收的所有数据的完整性和发布者身份。

## 关于 Docker 内容信任（DCT）

Docker 内容信任（DCT）提供了对发送到远程 Docker 注册表和从远程 Docker 注册表接收的数据使用数字签名的能力。这些签名允许客户端或运行时验证特定镜像标签的完整性和发布者身份。

通过 DCT，镜像发布者可以签署其镜像，镜像使用者可以确保他们拉取的镜像已签名。发布者可以是手动签署内容的个人或组织，也可以是作为其发布流程一部分签署内容的自动化软件供应链。

> [!WARNING]
>
> Docker 内容信任（DCT）即将停用。位于 `notary.docker.io` 的 Notary v1 服务将于 2026 年 12 月 8 日关闭。有关更多信息，请参阅 [Docker 内容信任（DCT）](/retired#docker-content-trust-dct)。

### 镜像标签和 DCT

单个镜像记录具有以下标识符：

```text
[REGISTRY_HOST[:REGISTRY_PORT]/]REPOSITORY[:TAG]
```

特定的镜像 `REPOSITORY` 可以有多个标签。例如，`latest` 和 `3.1.2` 都是 `mongo` 镜像上的标签。镜像发布者可以多次构建镜像和标签组合，每次构建都会更改镜像。

DCT 与镜像的 `TAG` 部分相关联。每个镜像仓库都有一组密钥，镜像发布者使用这些密钥来签署镜像标签。镜像发布者可以自行决定要签署哪些标签。

镜像仓库可以包含一个已签名标签的镜像和另一个未签名标签的镜像。例如，考虑 [Mongo 镜像仓库](https://hub.docker.com/_/mongo/tags/)。`latest` 标签可能未签名，而 `3.1.6` 标签可能已签名。镜像发布者有责任决定镜像标签是否已签名。在此表示中，某些镜像标签已签名，其他标签未签名：

![已签名的标签](/assets/engine/security/trust/images/tag_signing.png)

发布者可以选择签署特定标签或不签署。因此，未签名标签的内容和具有相同名称的已签名标签的内容可能不匹配。例如，发布者可以推送带标签的镜像 `someimage:latest` 并对其进行签名。稍后，同一发布者可以推送未签名的 `someimage:latest` 镜像。第二次推送会替换最后一个未签名的标签 `latest`，但不会影响已签名的 `latest` 版本。选择要签署哪些标签的能力使发布者能够在正式签署之前迭代镜像的未签名版本。

镜像使用者可以启用 DCT 以确保他们使用的镜像已签名。如果使用者启用 DCT，他们只能拉取、运行或使用受信任的镜像进行构建。启用 DCT 有点像对注册表应用"过滤器"。使用者只能"看到"已签名的镜像标签，而不太理想的未签名镜像标签对他们来说是"不可见的"。

![信任视图](/assets/engine/security/trust/images/trust_view.png)

对于未启用 DCT 的使用者，他们使用 Docker 镜像的方式没有任何变化。无论镜像是否已签名，每个镜像都是可见的。

### Docker 内容信任密钥

镜像标签的信任通过使用签名密钥来管理。首次调用使用 DCT 的操作时会创建密钥集。密钥集由以下密钥类别组成：

- 离线密钥，它是镜像标签 DCT 的根
- 仓库或标记密钥，用于签署标签
- 服务器管理的密钥，例如时间戳密钥，它为您的仓库提供新鲜度安全保证

下图描述了各种签名密钥及其关系：

![内容信任组件](/assets/engine/security/trust/images/trust_components.png)

> [!WARNING]
>
>根密钥一旦丢失就无法恢复。如果您丢失任何其他密钥，请发送电子邮件至 [Docker Hub 支持](mailto:hub-support@docker.com)。这种损失还需要在损失之前使用此仓库中已签名标签的每个使用者进行手动干预。

您应该将根密钥备份到安全的地方。鉴于它仅用于创建新仓库，将其离线存储在硬件中是个好主意。有关保护和备份密钥的详细信息，请务必阅读如何[管理 DCT 的密钥](/engine/security/trust/trust_key_mng)。

## 使用 Docker 内容信任签署镜像

在 Docker CLI 中，我们可以使用 `$ docker trust` 命令语法签署并推送容器镜像。这是在 Notary 功能集之上构建的。有关更多信息，请参阅 [Notary GitHub 仓库](https://github.com/theupdateframework/notary)。

签署镜像的先决条件是具有附加 Notary 服务器的 Docker Registry（例如 Docker Hub）。有关说明，请参阅[部署 Notary](/engine/security/trust/deploying_notary)。

要签署 Docker 镜像，您需要一个委托密钥对。这些密钥可以使用 `$ docker trust key generate` 在本地生成，也可以由证书颁发机构生成。

首先，我们将委托私钥添加到本地 Docker 信任仓库中。（默认情况下，这存储在 `~/.docker/trust/` 中）。如果您使用 `$ docker trust key generate` 生成委托密钥，则私钥会自动添加到本地信任存储中。如果您要导入单独的密钥，则需要使用 `$ docker trust key load` 命令。

```console
$ docker trust key generate jeff
Generating key for jeff...
Enter passphrase for new jeff key with ID 9deed25:
Repeat passphrase for new jeff key with ID 9deed25:
Successfully generated and loaded private key. Corresponding public key available: /home/ubuntu/Documents/mytrustdir/jeff.pub
```

或者如果您有现有密钥：

```console
$ docker trust key load key.pem --name jeff
Loading key from "key.pem"...
Enter passphrase for new jeff key with ID 8ae710e:
Repeat passphrase for new jeff key with ID 8ae710e:
Successfully imported key from key.pem
```

接下来，我们需要将委托公钥添加到 Notary 服务器；这特定于 Notary 中的特定镜像仓库，称为全局唯一名称（GUN）。如果这是您第一次向该仓库添加委托，则此命令还将使用本地 Notary 规范根密钥初始化仓库。要了解有关初始化仓库和委托角色的更多信息，请前往[内容信任的委托](/engine/security/trust/trust_delegation)。

```console
$ docker trust signer add --key cert.pem jeff registry.example.com/admin/demo
Adding signer "jeff" to registry.example.com/admin/demo...
Enter passphrase for new repository key with ID 10b5e94:
```

最后，我们将使用委托私钥签署特定标签并将其推送到注册表。

```console
$ docker trust sign registry.example.com/admin/demo:1
Signing and pushing trust data for local image registry.example.com/admin/demo:1, may overwrite remote trust data
The push refers to repository [registry.example.com/admin/demo]
7bff100f35cb: Pushed
1: digest: sha256:3d2e482b82608d153a374df3357c0291589a61cc194ec4a9ca2381073a17f58e size: 528
Signing and pushing trust metadata
Enter passphrase for signer key with ID 8ae710e:
Successfully signed registry.example.com/admin/demo:1
```

或者，一旦导入密钥，可以通过导出 DCT 环境变量，使用 `$ docker push` 命令推送镜像。

```console
$ export DOCKER_CONTENT_TRUST=1

$ docker push registry.example.com/admin/demo:1
The push refers to repository [registry.example.com/admin/demo:1]
7bff100f35cb: Pushed
1: digest: sha256:3d2e482b82608d153a374df3357c0291589a61cc194ec4a9ca2381073a17f58e size: 528
Signing and pushing trust metadata
Enter passphrase for signer key with ID 8ae710e:
Successfully signed registry.example.com/admin/demo:1
```

可以通过 `$ docker trust inspect` 命令查看标签或仓库的远程信任数据：

```console
$ docker trust inspect --pretty registry.example.com/admin/demo:1

Signatures for registry.example.com/admin/demo:1

SIGNED TAG          DIGEST                                                             SIGNERS
1                   3d2e482b82608d153a374df3357c0291589a61cc194ec4a9ca2381073a17f58e   jeff

List of signers and their keys for registry.example.com/admin/demo:1

SIGNER              KEYS
jeff                8ae710e3ba82

Administrative keys for registry.example.com/admin/demo:1

  Repository Key:	10b5e94c916a0977471cc08fa56c1a5679819b2005ba6a257aa78ce76d3a1e27
  Root Key:	84ca6e4416416d78c4597e754f38517bea95ab427e5f95871f90d460573071fc
```

可以通过 `$ docker trust revoke` 命令删除标签的远程信任数据：

```console
$ docker trust revoke registry.example.com/admin/demo:1
Enter passphrase for signer key with ID 8ae710e:
Successfully deleted signature for registry.example.com/admin/demo:1
```

## 使用 Docker 内容信任的客户端强制执行

在 Docker 客户端中，内容信任默认处于禁用状态。要启用它，请将 `DOCKER_CONTENT_TRUST` 环境变量设置为 `1`。这会阻止用户使用带标签的镜像，除非它们包含签名。

在 Docker 客户端中启用 DCT 时，对带标签镜像进行操作的 `docker` CLI 命令必须具有内容签名或显式内容哈希。与 DCT 一起操作的命令有：

* `push`
* `build`
* `create`
* `pull`
* `run`

例如，启用 DCT 后，`docker pull someimage:latest` 仅在 `someimage:latest` 已签名时才会成功。但是，只要哈希存在，使用显式内容哈希的操作始终会成功：

```console
$ docker pull registry.example.com/user/image:1
Error: remote trust data does not exist for registry.example.com/user/image: registry.example.com does not have trust data for registry.example.com/user/image

$ docker pull registry.example.com/user/image@sha256:d149ab53f8718e987c3a3024bb8aa0e2caadf6c0328f1d9d850b2a2a67f2819a
sha256:ee7491c9c31db1ffb7673d91e9fac5d6354a89d0e97408567e09df069a1687c1: Pulling from user/image
ff3a5c916c92: Pull complete
a59a168caba3: Pull complete
Digest: sha256:ee7491c9c31db1ffb7673d91e9fac5d6354a89d0e97408567e09df069a1687c1
Status: Downloaded newer image for registry.example.com/user/image@sha256:ee7491c9c31db1ffb7673d91e9fac5d6354a89d0e97408567e09df069a1687c1
```

## 相关信息

* [内容信任的委托](/engine/security/trust/trust_delegation)
* [内容信任的自动化](/engine/security/trust/trust_automation)
* [管理内容信任的密钥](/engine/security/trust/trust_key_mng)
* [在内容信任沙箱中练习](/engine/security/trust/trust_sandbox)
