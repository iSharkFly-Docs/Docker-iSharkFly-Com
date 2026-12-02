---
title: 验证 Docker Hardened Image 或 chart
description: 使用 Docker Scout 或 cosign 验证 Docker Hardened Images 和 charts 的已签名证明,如 SBOM、来源和漏洞数据。
---

# 验证 Docker Hardened Image 或 chart

Docker Hardened Images (DHI) 和 charts 包含已签名的证明,用于验证构建过程、内容和安全态势。

Docker 的 DHI 镜像和 charts 公钥发布在:

- https://registry.scout.docker.com/keyring/dhi/latest.pub
- https://github.com/docker-hardened-images/keyring

Docker 推荐使用 [Docker Scout](/scout/),但您也可以使用
[`regctl`](https://github.com/regclient/regclient) 和
[`cosign`](https://docs.sigstore.dev/) 来检索和验证证明。
Docker Scout 提供了几个关键优势:它理解 DHI 证明结构,自动解析平台,提供人类可读的摘要,
使用 `--verify` 在一步中进行验证,并与 Docker 的证明基础设施紧密集成。

> [!IMPORTANT]
>
> 您必须向 Docker Hardened Images 注册表 (`dhi.io`) 进行身份验证才能拉取镜像。
> 使用您的 Docker ID 凭据、个人访问令牌、组织访问令牌或 Docker 颁发的 OIDC 访问令牌。
> 请参阅 [DHI 身份验证选项](/dhi/how-to/use)。
>
> 运行 `docker login dhi.io` 进行身份验证。

## 验证镜像证明

> [!NOTE]
>
> 在运行 `docker scout attest` 命令之前,请确保您本地拉取的任何镜像与远程镜像保持最新。
> 您可以通过运行 `docker pull` 来实现。如果不这样做,您可能会看到 `No attestation found`。

### 列出可用的证明

要列出镜像的证明:

<Tabs :tabs="[{label:'Docker Scout',value:'Docker Scout'},{label:'regctl',value:'regctl'}]" group-id="tool">

<TabItem value="Docker Scout">

> [!NOTE]
>
> 如果镜像存在于您设备的本地,您必须在镜像名称前加上 `registry://` 前缀。例如,使用
> `registry://dhi.io/python:3.13` 而不是 `dhi.io/python:3.13`。

```console
$ docker scout attest list dhi.io/<image>:<tag>
```

此命令显示所有可用的证明,包括 SBOM、来源、漏洞报告等。

</TabItem>

<TabItem value="regctl">

首先,对两个注册表进行身份验证。此示例使用[组织访问令牌
(OAT)](/security/access-tokens/organization-access-tokens) 作为您的 Docker 组织进行身份验证。
OAT 必须至少具有对您要验证的 DHI 仓库的拉取访问权限。只有令牌范围内的仓库才可访问。
或者,您可以使用具有 `read only` 访问权限的[个人访问令牌
(PAT)](/security/access-tokens/personal-access-tokens) 作为 Docker Hub 用户进行身份验证。
对于 GitHub Actions 中组织拥有的工作流,请使用
[OIDC 工作流](/dhi/how-to/use#authenticate-with-oidc-in-github-actions) 进行身份验证,
使用短期 Docker 访问令牌而不是存储 OAT。

> [!WARNING]
>
> 以下示例出于演示目的直接在命令行上导出凭据。这会在您的 shell 历史记录和进程列表中暴露敏感令牌。
> 在生产环境中,使用安全方法,例如从具有受限权限的文件读取、在运行时加载的环境文件或密钥管理工具。

```console
$ export DOCKER_ORG="YOUR_DOCKER_ORG"
$ export DOCKER_OAT="YOUR_DOCKER_OAT"
$ echo $DOCKER_OAT | regctl registry login -u "$DOCKER_ORG" --pass-stdin docker.io
$ echo $DOCKER_OAT | regctl registry login -u "$DOCKER_ORG" --pass-stdin registry.scout.docker.com
```

然后使用 `--external` 标志列出证明。DHI 仓库将镜像层存储在 `dhi.io`(或镜像的 `docker.io`)
上,并将已签名的证明存储在 `registry.scout.docker.com` 中:

```console
$ regctl artifact list docker.io/${DOCKER_ORG}/<image>:<tag> \
  --external registry.scout.docker.com/${DOCKER_ORG}/<image> \
  --platform linux/amd64
```

例如:

```console
$ regctl artifact list docker.io/${DOCKER_ORG}/dhi-node:22 \
  --external registry.scout.docker.com/${DOCKER_ORG}/dhi-node \
  --platform linux/amd64
```

</TabItem>

</Tabs>

### 检索特定证明

<Tabs :tabs="[{label:'Docker Scout',value:'Docker Scout'},{label:'regctl',value:'regctl'}]" group-id="tool">

<TabItem value="Docker Scout">

要检索特定证明,请使用 `--predicate-type` 标志和完整的谓词类型 URI:

```console
$ docker scout attest get \
  --predicate-type https://cyclonedx.org/bom/v1.6 \
  dhi.io/<image>:<tag>
```

> [!NOTE]
>
> 如果镜像存在于您设备的本地,您必须在镜像名称前加上 `registry://` 前缀。例如,使用
> `registry://dhi.io/python:3.13` 而不是 `dhi.io/python:3.13`。

例如:

```console
$ docker scout attest get \
  --predicate-type https://cyclonedx.org/bom/v1.6 \
  dhi.io/python:3.13
```

仅检索谓词主体:

```console
$ docker scout attest get \
  --predicate-type https://cyclonedx.org/bom/v1.6 \
  --predicate \
  dhi.io/<image>:<tag>
```

</TabItem>

<TabItem value="regctl">

列出证明后,使用 `Name` 字段中的摘要下载完整的证明工件:

```console
$ regctl artifact get <attestation-digest> > attestation.json
```

例如,保存 SLSA 来源证明:

```console
$ regctl artifact get registry.scout.docker.com/${DOCKER_ORG}/dhi-node@sha256:6cbf803796e281e535f2681de7cd33a1012202610322a50ee745d1bb02ac3c18 > slsa_provenance.json
```

</TabItem>

</Tabs>

### 验证证明

<Tabs :tabs="[{label:'Docker Scout',value:'Docker Scout'},{label:'cosign',value:'cosign'}]">

<TabItem value="Docker Scout">

要使用 Docker Scout 验证证明,您可以使用 `--verify` 标志:

```console
$ docker scout attest get dhi.io/<image>:<tag> \
   --predicate-type https://scout.docker.com/sbom/v0.1 --verify
```

> [!NOTE]
>
> 如果镜像存在于您设备的本地,您必须在镜像名称前加上 `registry://` 前缀。
> 例如,使用 `registry://dhi.io/node:20.19-debian12` 而不是 `dhi.io/node:20.19-debian12`。


例如,要验证 `dhi.io/node:20.19-debian12` 镜像的 SBOM 证明:

```console
$ docker scout attest get dhi.io/node:20.19-debian12 \
   --predicate-type https://scout.docker.com/sbom/v0.1 --verify
```

</TabItem>

<TabItem value="cosign">

列出证明并从 `Name` 字段获取摘要后,使用 cosign 验证它们:

```console
$ cosign verify \
  <attestation-digest-from-name-field> \
  --key https://registry.scout.docker.com/keyring/dhi/latest.pub \
  --insecure-ignore-tlog=true
```

例如:

```console
$ cosign verify \
  registry.scout.docker.com/${DOCKER_ORG}/dhi-node@sha256:6cbf803796e281e535f2681de7cd33a1012202610322a50ee745d1bb02ac3c18 \
  --key https://registry.scout.docker.com/keyring/dhi/latest.pub \
  --insecure-ignore-tlog=true
```

> [!NOTE]
>
> 需要 `--insecure-ignore-tlog=true` 标志,因为 DHI 证明可能不会记录在公共 Rekor 透明日志中,
> 以保护私人客户信息。证明签名仍然会针对 Docker 的公钥进行验证。

</TabItem>

</Tabs>

#### 处理缺失的透明日志条目

当使用 Docker Scout 的 `--verify` 或 `cosign verify` 时,您有时可能会看到如下错误:

```text
ERROR no matching signatures: signature not found in transparency log
```

这是因为 Docker Hardened Images 并不总是将证明记录在公共 [Rekor](https://docs.sigstore.dev/logging/overview/) 透明日志中。
在证明包含私人用户信息的情况下(例如,镜像引用中您组织的命名空间),将其写入 Rekor 会公开暴露该信息。

即使缺少 Rekor 条目,证明仍然使用 Docker 的公钥签名,并且可以通过跳过 Rekor 透明日志检查来离线验证。

要跳过透明日志检查并针对 Docker 的密钥进行验证,请使用 `--skip-tlog` 标志:

```console
$ docker scout attest get \
  --predicate-type https://cyclonedx.org/bom/v1.6 \
  dhi.io/<image>:<tag> \
  --verify --skip-tlog
```

> [!NOTE]
>
> `--skip-tlog` 标志仅在 Docker Scout CLI 版本 1.18.2 及更高版本中可用。
>
> 如果镜像存在于您设备的本地,您必须在镜像名称前加上 `registry://` 前缀。例如,使用
> `registry://dhi.io/python:3.13` 而不是 `dhi.io/python:3.13`。


这等同于使用带有 `--insecure-ignore-tlog=true` 标志的 `cosign`,
它针对 Docker 发布的公钥验证签名,但忽略透明日志检查。

### 显示等效的 cosign 命令

使用 `--verify` 标志时,它还会打印相应的 [cosign](https://docs.sigstore.dev/) 命令来验证镜像签名:

```console
$ docker scout attest get \
  --predicate-type https://cyclonedx.org/bom/v1.6 \
  --verify \
  dhi.io/<image>:<tag>
```

> [!NOTE]
>
> 如果镜像存在于您设备的本地,您必须在镜像名称前加上 `registry://` 前缀。例如,使用
> `registry://dhi.io/python:3.13` 而不是 `dhi.io/python:3.13`。

例如:

```console
$ docker scout attest get \
  --predicate-type https://cyclonedx.org/bom/v1.6 \
  --verify \
  dhi.io/python:3.13
```

如果验证成功,Docker Scout 会打印完整的 `cosign verify` 命令。

示例输出:

```console
    v SBOM obtained from attestation, 101 packages found
    v Provenance obtained from attestation
    v cosign verify ...
```

> [!IMPORTANT]
>
> 使用 cosign 时,您必须首先向 DHI 注册表和 Docker Scout 注册表进行身份验证。
>
> 例如:
>
> ```console
> $ docker login dhi.io
> $ docker login registry.scout.docker.com
> $ cosign verify ...
> ```

## 验证包证明

除了镜像证明外,单个加固包也有自己的证明。这些包级证明允许您验证镜像中特定包的来源和构建信息。

有关如何从镜像证明中提取包信息并检索包级证明的说明,请参阅[包证明](/dhi/how-to/hardened-packages#package-attestations)。

## 使用 Docker Scout 验证 Helm chart 证明

Docker Hardened Image Helm charts 包含与容器镜像相同的全面证明。
charts 的验证过程与镜像的验证过程相同,使用相同的 Docker Scout CLI 命令。

### 列出可用的 chart 证明

要列出 DHI Helm chart 的证明:

```console
$ docker scout attest list dhi.io/<chart>:<version>
```

例如,列出 external-dns chart 的证明:

```console
$ docker scout attest list dhi.io/external-dns-chart:1.20.0
```

此命令显示所有可用的 chart 证明,包括 SBOM、来源、漏洞报告等。

### 检索特定的 chart 证明

要从 Helm chart 检索特定证明,请使用 `--predicate-type` 标志和完整的谓词类型 URI:

```console
$ docker scout attest get \
  --predicate-type https://cyclonedx.org/bom/v1.6 \
  dhi.io/<chart>:<version>
```

例如:

```console
$ docker scout attest get \
  --predicate-type https://cyclonedx.org/bom/v1.6 \
  dhi.io/external-dns-chart:1.20.0
```

仅检索谓词主体:

```console
$ docker scout attest get \
  --predicate-type https://cyclonedx.org/bom/v1.6 \
  --predicate \
  dhi.io/<chart>:<version>
```

### 使用 Docker Scout 验证 chart 证明

要使用 Docker Scout 验证 chart 证明,请使用 `--verify` 标志:

```console
$ docker scout attest get dhi.io/<chart>:<version> \
   --predicate-type https://scout.docker.com/sbom/v0.1 --verify
```

例如,要验证 external-dns chart 的 SBOM 证明:

```console
$ docker scout attest get dhi.io/external-dns-chart:1.20.0 \
   --predicate-type https://scout.docker.com/sbom/v0.1 --verify
```

[处理缺失的透明日志条目](#handle-missing-transparency-log-entries)中描述的相同 `--skip-tlog` 标志,
也可以在需要时用于 chart 证明。

## 可用的 DHI 证明

请参阅[可用证明](/dhi/explore/security-concepts/attestations#image-attestations)获取每个 DHI 镜像可用的证明列表,
以及 [Helm chart 证明](/dhi/explore/security-concepts/attestations#helm-chart-attestations)获取每个 DHI chart 可用的证明列表。

## 在 Docker Hub 上浏览证明

在[浏览镜像变体](/dhi/how-to/search-evaluate#image-variant-details)时,您还可以直观地浏览证明。
**Attestations** 部分列出每个可用的证明及其:

- 类型(例如 SBOM、VEX)
- 谓词类型 URI
- 用于 `cosign` 的摘要引用

这些证明作为 Docker Hardened Image 或 chart 构建过程的一部分自动生成和签名。
