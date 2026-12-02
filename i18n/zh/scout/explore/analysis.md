---
title: Docker Scout 镜像分析
description: Docker Scout 镜像分析提供了对镜像组成及其包含的漏洞的详细视图
---

# Docker Scout 镜像分析

当您为仓库激活镜像分析时，Docker Scout 会自动分析您推送到该仓库的新镜像。

镜像分析会提取软件物料清单（SBOM）和其他镜像元数据，并根据来自[安全公告](/scout/deep-dive/advisory-db-sources)的漏洞数据进行评估。

如果您使用 CLI 或 Docker Desktop 以一次性任务的方式运行镜像分析，Docker Scout 不会存储有关您镜像的任何数据。但是，如果您为容器镜像仓库启用 Docker Scout，Docker Scout 会在分析后保存镜像的元数据快照。当新的漏洞数据可用时，Docker Scout 会使用元数据快照重新校准分析，这意味着镜像的安全状态会实时更新。这种动态评估意味着当新的 CVE 信息披露时，无需重新分析镜像。

Docker Scout 镜像分析默认适用于 Docker Hub 仓库。您还可以集成第三方注册表和其他服务。要了解更多信息,请参阅[将 Docker Scout 与其他系统集成](/scout/integrations/)。

## 在仓库上激活 Docker Scout

请参阅[订阅和功能](https://www.docker.com/pricing?ref=Docs&refAction=DocsScoutAnalysis)了解每个订阅层级包含多少个支持 Scout 的仓库。

在第三方注册表中的仓库上激活镜像分析之前，该注册表必须与您的 Docker 组织的 Docker Scout 集成。Docker Hub 默认集成。有关更多信息，请参阅[容器注册表集成](/scout/integrations/#container-registries)。

> [!NOTE]
>
> 您必须在 Docker 组织中拥有 **Editor** 或 **Owner** 角色才能在仓库上激活镜像分析。

要激活镜像分析：

1. 转到 Docker Scout Dashboard 中的[仓库设置](https://scout.docker.com/settings/repos)。
2. 选择您想要启用的仓库。
3. 选择 **Enable image analysis**。

如果您的仓库已经包含镜像，Docker Scout 会自动拉取并分析最新的镜像。

## 分析注册表镜像

要触发注册表中镜像的镜像分析，请将镜像推送到与 Docker Scout 集成的注册表，推送到已激活镜像分析的仓库。

> [!NOTE]
>
> Docker Scout 平台上的镜像分析最大镜像文件大小限制为 10 GB，除非镜像具有 SBOM 证明。请参阅[最大镜像大小](#maximum-image-size)。

1. 使用 `docker login` 命令或 Docker Desktop 中的 **Sign in** 按钮登录您的 Docker ID。
2. 构建并推送您想要分析的镜像。

   ```console
   $ docker build --push --tag <org>/<image:tag> --provenance=true --sbom=true .
   ```

   使用 `--provenance=true` 和 `--sbom=true` 标志构建会将[构建证明](/build/metadata/attestations/)附加到镜像。Docker Scout 使用证明提供更细粒度的分析结果。

   > [!NOTE]
   >
   > 默认的 `docker` 驱动程序仅在您使用 [containerd 镜像存储](/desktop/features/containerd)时支持构建证明。

3. 转到 Docker Scout Dashboard 中的[镜像页面](https://scout.docker.com/reports/images)。

   在您将镜像推送到注册表后不久，该镜像会出现在列表中。分析结果可能需要几分钟才能显示。

## 本地分析镜像

您可以使用 Docker Desktop 或 Docker CLI 的 `docker scout` 命令使用 Docker Scout 分析本地镜像。

### Docker Desktop

> [!NOTE]
>
> Docker Desktop 后台索引支持最大 10 GB 的镜像。请参阅[最大镜像大小](#maximum-image-size)。

要使用 Docker Desktop GUI 本地分析镜像：

1. 拉取或构建您想要分析的镜像。
2. 转到 Docker Dashboard 中的 **Images** 视图。
3. 在列表中选择您的本地镜像之一。

   这将打开[镜像详细信息视图](/scout/explore/image-details-view)，显示 Docker Scout 分析为您选择的镜像找到的软件包和漏洞的详细分类。

### CLI

`docker scout` CLI 命令提供从终端使用 Docker Scout 的命令行界面。

- `docker scout quickview`：指定镜像的摘要，请参阅 [Quickview](#quickview)
- `docker scout cves`：指定镜像的本地分析，请参阅 [CVEs](#cves)
- `docker scout compare`：分析和比较两个镜像

默认情况下，结果会打印到标准输出。您还可以将结果导出到结构化格式的文件，例如静态分析结果交换格式（SARIF）。

#### Quickview

`docker scout quickview` 命令提供给定镜像及其基础镜像中发现的漏洞的概览。

```console
$ docker scout quickview traefik:latest
    ✓ SBOM of image already cached, 311 packages indexed

  Your image  traefik:latest  │    0C     2H     8M     1L
  Base image  alpine:3        │    0C     0H     0M     0L
```

如果您的基础镜像已过时，`quickview` 命令还会显示更新基础镜像将如何改变镜像的漏洞暴露。

```console
$ docker scout quickview postgres:13.1
    ✓ Pulled
    ✓ Image stored for indexing
    ✓ Indexed 187 packages

  Your image  postgres:13.1                 │   17C    32H    35M    33L
  Base image  debian:buster-slim            │    9C    14H     9M    23L
  Refreshed base image  debian:buster-slim  │    0C     1H     6M    29L
                                            │    -9    -13     -3     +6
  Updated base image  debian:stable-slim    │    0C     0H     0M    17L
                                            │    -9    -14     -9     -6
```

#### CVEs

`docker scout cves` 命令为您提供镜像中所有漏洞的完整视图。此命令支持几个标志，让您更精确地指定您感兴趣的漏洞，例如按严重性或包类型：

```console
$ docker scout cves --format only-packages --only-vuln-packages \
  --only-severity critical postgres:13.1
    ✓ SBOM of image already cached, 187 packages indexed
    ✗ Detected 10 vulnerable packages with a total of 17 vulnerabilities

     Name            Version         Type        Vulnerabilities
───────────────────────────────────────────────────────────────────────────
  dpkg        1.19.7                 deb      1C     0H     0M     0L
  glibc       2.28-10                deb      4C     0H     0M     0L
  gnutls28    3.6.7-4+deb10u6        deb      2C     0H     0M     0L
  libbsd      0.9.1-2                deb      1C     0H     0M     0L
  libksba     1.3.5-2                deb      2C     0H     0M     0L
  libtasn1-6  4.13-3                 deb      1C     0H     0M     0L
  lz4         1.8.3-1                deb      1C     0H     0M     0L
  openldap    2.4.47+dfsg-3+deb10u5  deb      1C     0H     0M     0L
  openssl     1.1.1d-0+deb10u4       deb      3C     0H     0M     0L
  zlib        1:1.2.11.dfsg-1        deb      1C     0H     0M     0L
```

有关这些命令及其使用方法的更多信息，请参阅 CLI 参考文档：

- [`docker scout quickview`](/reference/cli/docker/scout/quickview)
- [`docker scout cves`](/reference/cli/docker/scout/cves)

## 漏洞严重性评估

Docker Scout 根据来自[公告源](/scout/deep-dive/advisory-db-sources)的漏洞数据为漏洞分配严重性等级。公告根据受漏洞影响的包类型进行排名和优先级排序。例如，如果漏洞影响 OS 包，则会优先考虑发行版维护者分配的严重性级别。

如果首选公告源已为 CVE 分配了严重性等级，但未分配 CVSS 分数，Docker Scout 会回退到显示来自另一个源的 CVSS 分数。首选公告的严重性等级和回退公告的 CVSS 分数会一起显示。这意味着如果首选公告分配了 `LOW` 等级但没有 CVSS 分数，而回退公告分配了 9.8 的 CVSS 分数，则漏洞的严重性等级可能为 `LOW`，但 CVSS 分数为 9.8。

在任何来源中都未分配 CVSS 分数的漏洞被归类为 **Unspecified**（U）。

Docker Scout 不实现专有的漏洞度量系统。所有指标都继承自 Docker Scout 集成的安全公告。公告可能使用不同的阈值来分类漏洞。当选定的公告源同时提供 CVSS v4 和 v3 数据时，Docker Scout 优先使用 CVSS v4。CVSS v3.x 和 v4.0 定义的定性严重性等级使用相同的分数范围：

| CVSS 分数 | 严重性等级  |
| ---------- | ---------------- |
| 0.1 – 3.9  | **Low**（L）      |
| 4.0 – 6.9  | **Medium**（M）   |
| 7.0 – 8.9  | **High**（H）     |
| 9.0 – 10.0 | **Critical**（C） |

有关更多信息，请参阅[漏洞度量（NIST）](https://nvd.nist.gov/vuln-metrics/cvss)。

请注意，鉴于前面描述的公告优先级和回退机制，Docker Scout 中显示的严重性等级可能偏离此评级系统。

## 最大镜像大小

Docker Scout 平台上的镜像分析以及 Docker Desktop 中后台索引触发的分析具有 10 GB（未压缩）的镜像文件大小限制。要分析大于该大小的镜像：

- 在构建时附加 [SBOM 证明](/build/metadata/attestations/sbom)。当镜像包含 SBOM 证明时，Docker Scout 会使用它而不是生成一个，因此 10 GB 的限制不适用。
- 或者，您可以使用 [CLI](#cli) 本地分析镜像。使用 CLI 时不适用 10 GB 的限制。如果镜像包含 SBOM 证明，CLI 会使用它来更快地完成分析。
