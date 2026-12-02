---
title: 扫描 Docker 加固镜像
description: 了解如何使用 Docker Scout、Grype 或 Trivy 扫描 Docker 加固镜像以发现已知漏洞。
---

# 扫描 Docker 加固镜像

Docker 加固镜像（DHI）默认设计为安全的，但与任何容器镜像一样，作为漏洞管理流程的一部分，定期扫描它们非常重要。

## 使用兼容 OpenVEX 的扫描器进行扫描

要获得准确的漏洞评估，请使用支持 [VEX](/dhi/explore/security-concepts/vex) 证明的扫描器。以下扫描器可以读取并应用 Docker 加固镜像中包含的 VEX 声明：

- [Docker Scout](#docker-scout)：无需配置即可自动应用 VEX 声明
- [Trivy](#trivy)：通过 VEX Hub 或本地 VEX 文件支持 VEX
- [Grype](#grype)：通过 `--vex` 标志支持 VEX

有关受支持扫描器的完整列表，请参阅[扫描器集成](/dhi/explore/scanner-integrations)。

## Docker Scout

Docker Scout 集成到 Docker Desktop 和 Docker CLI 中。它提供漏洞洞察、CVE 摘要以及修复指导的直接链接。

### 使用 Docker Scout 扫描 DHI

要使用 Docker Scout 扫描 Docker 加固镜像，请运行以下命令：

```console
$ docker login dhi.io
$ docker scout cves dhi.io/<image>:<tag> --platform <platform>
```

示例输出：

```plaintext
    v SBOM obtained from attestation, 101 packages found
    v Provenance obtained from attestation
    v VEX statements obtained from attestation
    v No vulnerable package detected
    ...
```

有关更详细的过滤和 JSON 输出，请参阅 [Docker Scout CLI 参考](/reference/cli/docker/scout/)。

### 使用来源证明构建子镜像

当您构建使用 Docker 加固镜像作为基础的自定义镜像时，必须使用 `--provenance=mode=max` 和 `--sbom=true` 进行构建，以便 Docker Scout 可以追踪基础镜像的血统并正确应用 VEX 声明。

如果不使用这些标志，Docker Scout 将无法在来源链中识别 DHI 基础镜像。因此，它会报告已被基础镜像中 VEX 声明抑制的 CVE，从而在扫描结果中产生误报的 CVE。

> [!NOTE]
> **为什么需要来源证明**
>
> Docker Scout 使用最大模式来源证明来识别 DHI 基础镜像并追踪其血统。经过加密签名的来源证明可确保基础镜像血统经过验证且防篡改，为 Docker Scout 提供了正确应用基础镜像 VEX 声明所需的信任锚点。

要使用最大来源和 SBOM 证明进行构建：

```console
$ docker build \
    --provenance=mode=max \
    --sbom=true \
    --push \
    -t docker.io/<namespace>/<image>:<tag> .
```

使用这些标志构建后，Docker Scout 会读取完整的来源链，匹配 DHI 基础镜像，并应用其 VEX 声明。对子镜像的扫描将反映正确抑制的 CVE，从而为您提供准确的漏洞评估。

### 子镜像中的 VEX 证明

如果您在子镜像中引入新层并希望抑制这些层中的 CVE，可以独立地将自己的 VEX 证明附加到子镜像，无需复制或聚合 DHI 基础镜像中的 VEX 声明。

当 `docker scout cves` 针对您的子镜像运行时，Scout 会从完整的来源链中读取 VEX 证明并累积应用它们：

- **基础镜像 VEX** - 附加到 DHI，应用于基础镜像层中的 CVE
- **子镜像 VEX** - 附加到您的镜像，应用于您引入的层中的 CVE

例如，如果您向 DHI Python 基础镜像添加 `requests` 层并附加抑制 `CVE-2024-47081` 的 VEX 声明，Scout 会独立应用这两个 VEX 证明，并将每个归属于各自的作者：

```text
✓ VEX statements obtained from attestation
CVE-2024-47081  VEX: not affected [vulnerable code not present] : <your-namespace>
```

Scout 在同一次扫描中抑制来自 DHI 基础 VEX 的 CVE 和来自子 VEX 的 CVE - 无需聚合 VEX 文档。

要创建 VEX 证明并将其附加到子镜像：

```bash
cat > child-vex.json << 'EOF'
{
  "@context": "https://openvex.dev/ns/v0.2.0",
  "@id": "https://<your-namespace>/vex/<image-name>/1",
  "author": "<your-namespace>",
  "timestamp": "<timestamp>",
  "version": 1,
  "statements": [
    {
      "vulnerability": {
        "name": "<CVE-ID>"
      },
      "products": [
        {
          "@id": "pkg:pypi/<package>@<version>"
        }
      ],
      "status": "not_affected",
      "justification": "vulnerable_code_not_present"
    }
  ]
}
EOF

docker scout attestation add \
  --file child-vex.json \
  --predicate-type https://openvex.dev/ns/v0.2.0 \
  docker.io/<your-namespace>/<image>:<tag>
```

> [!NOTE]
> 这只有在使用 `--provenance=mode=max` 构建时才可能。如果没有完整的来源链，Scout 无法追溯到基础镜像以检索其 VEX 证明。

### 在 CI/CD 中使用 Docker Scout 自动化 DHI 扫描

将 Docker Scout 集成到 CI/CD 管道中，使您能够自动验证从 Docker 加固镜像构建的镜像在构建过程中是否免受已知漏洞的影响。这种主动方法可确保镜像在整个开发生命周期中持续保持安全完整性。

#### GitHub Actions 工作流示例

以下是一个示例 GitHub Actions 工作流，它构建镜像、扫描镜像，并仅在扫描通过时推送到注册表：

```yaml
name: DHI Vulnerability Scan

on:
  push:
    branches:
      - main
  pull_request:

env:
  REGISTRY: docker.io
  IMAGE_NAME: ${{ github.repository }}
  SHA: ${{ github.event.pull_request.head.sha || github.event.after }}

jobs:
  scan:
    runs-on: ubuntu-latest
    permissions:
      contents: read
      packages: write
      pull-requests: write
    steps:
      - name: Checkout repository
        uses: actions/checkout@v6

      - name: Set up Docker with containerd image store
        uses: docker/setup-docker-action@v5
        with:
          daemon-config: |
            {
              "features": {
                 "containerd-snapshotter": true
              }
            }

      - name: Log in to Docker Hub
        uses: docker/login-action@v4
        with:
          registry: ${{ env.REGISTRY }}
          username: ${{ secrets.DOCKER_USERNAME }}
          password: ${{ secrets.DOCKER_PASSWORD }}

      - name: Build
        uses: docker/build-push-action@v7
        with:
          context: .
          sbom: true
          tags: ${{ env.REGISTRY }}/${{ env.IMAGE_NAME }}:${{ env.SHA }}
      
      - name: Run Docker Scout CVE scan
        uses: docker/scout-action@v1
        with:
          command: cves
          image: ${{ env.REGISTRY }}/${{ env.IMAGE_NAME }}:${{ env.SHA }}
          only-severities: critical,high
          exit-code: true

      - name: Push image
        if: success()
        run: |
          docker push ${{ env.REGISTRY }}/${{ env.IMAGE_NAME }}:${{ env.SHA }}
```

`exit-code: true` 参数确保如果检测到任何严重或高严重性漏洞，工作流将失败，从而防止部署不安全的镜像。

> [!NOTE]
>
> 需要 `--provenance=mode=max` 和 `--sbom=true` 标志，以便 Docker Scout 可以追踪 DHI 基础镜像血统并正确应用其 VEX 声明。通过 `docker/setup-docker-action` 启用 containerd 镜像存储允许 BuildKit 在本地存储证明而无需先推送到注册表。如果没有 containerd 镜像存储，Docker Engine 会拒绝构建并显示：`Attestation is not supported for the docker driver. 
> Switch to a different driver, or turn on the containerd image store, and try again.`
> `Push image` 步骤仅在扫描通过时运行，使用 `if: success()` 确保镜像仅在没有严重或高严重性漏洞时才推送到注册表。

有关在 CI 中使用 Docker Scout 的更多详细信息，请参阅[将 Docker Scout 与其他系统集成](/scout/integrations/)。

## Grype

[Grype](https://github.com/anchore/grype) 是一个开源扫描器，根据 NVD 和发行版通告等漏洞数据库检查容器镜像。

### 使用 Grype 扫描 DHI

要使用 Grype 通过 VEX 过滤扫描 Docker 加固镜像，首先导出 VEX 证明，然后使用 `--vex` 标志进行扫描：

```console
$ docker login dhi.io
$ docker pull dhi.io/<image>:<tag>
$ docker scout vex get dhi.io/<image>:<tag> --output vex.json
$ grype dhi.io/<image>:<tag> --vex vex.json
```

`--vex` 标志在扫描期间应用 VEX 声明，过滤掉已知的不可利用的 CVE，以获得准确的结果。

有关导出 VEX 证明的更多信息，请参阅[导出 VEX 证明](#export-vex-attestations)。

## Trivy

[Trivy](https://github.com/aquasecurity/trivy) 是一个用于容器和其他工件的开源漏洞扫描器。它检测操作系统软件包和应用程序依赖项中的漏洞。

### 使用 Trivy 扫描 DHI

安装 Trivy 后，您可以通过拉取镜像并运行扫描命令来扫描 Docker 加固镜像：

```console
$ docker login dhi.io
$ docker pull dhi.io/<image>:<tag>
$ trivy image --scanners vuln dhi.io/<image>:<tag>
```

要使用 VEX 声明过滤漏洞，Trivy 支持多种方法。Docker 建议使用 VEX Hub，它提供无缝工作流，可自动从配置的存储库下载和应用 VEX 声明。

#### 使用 VEX Hub（推荐）

配置 Trivy 从 VEX Hub 下载 Docker 加固镜像通告存储库。运行以下命令设置 VEX 存储库：

```console
$ trivy vex repo init
$ cat << REPO > ~/.trivy/vex/repository.yaml
repositories:
  - name: default
    url: https://github.com/aquasecurity/vexhub
    enabled: true
    username: ""
    password: ""
    token: ""
  - name: dhi-vex
    url: https://github.com/docker-hardened-images/advisories
    enabled: true
REPO
$ trivy vex repo list
$ trivy vex repo download
```

设置 VEX Hub 后，您可以使用 VEX 过滤扫描 Docker 加固镜像：

```console
$ docker login dhi.io
$ docker pull dhi.io/<image>:<tag>
$ trivy image --scanners vuln --vex repo dhi.io/<image>:<tag>
```

例如，扫描 `dhi.io/python:3.13` 镜像：

```console
$ trivy image --scanners vuln --vex repo dhi.io/python:3.13
```

示例输出：

```plaintext
Report Summary

┌─────────────────────────────────────────────────────────────────────────────┬────────────┬─────────────────┐
│                                   Target                                    │    Type    │ Vulnerabilities │
├─────────────────────────────────────────────────────────────────────────────┼────────────┼─────────────────┤
│ dhi.io/python:3.13 (debian 13.2)                                            │   debian   │        0        │
├─────────────────────────────────────────────────────────────────────────────┼────────────┼─────────────────┤
│ opt/python-3.13.11/lib/python3.13/site-packages/pip-25.3.dist-info/METADATA │ python-pkg │        0        │
└─────────────────────────────────────────────────────────────────────────────┴────────────┴─────────────────┘
Legend:
- '-': Not scanned
- '0': Clean (no security findings detected)
```

`--vex repo` 标志在扫描期间应用来自配置存储库的 VEX 声明，过滤掉已知的不可利用的 CVE。

#### 使用本地 VEX 文件

除了 VEX Hub，Trivy 还支持使用本地 VEX 文件进行漏洞过滤。您可以下载 Docker 加固镜像提供的 VEX 证明，并直接在 Trivy 中使用。

首先，下载镜像的 VEX 证明：

```console
$ docker scout vex get dhi.io/<image>:<tag> --output vex.json
```

然后使用本地 VEX 文件扫描镜像：

```console
$ trivy image --scanners vuln --vex vex.json dhi.io/<image>:<tag>
```

## 导出 VEX 证明

对于需要本地 VEX 文件的扫描器（如 Grype 或使用本地文件的 Trivy），您可以从 Docker 加固镜像导出 VEX 证明。

> [!NOTE]
>
> 默认情况下，VEX 证明从 `registry.scout.docker.com` 获取。如果您的网络有出站限制，请确保可以访问此注册表。您还可以将证明镜像到备用注册表。有关更多详细信息，请参阅[镜像到第三方注册表](/dhi/how-to/mirror#mirror-to-a-third-party-registry)。

将 VEX 证明导出到 JSON 文件：

```console
$ docker scout vex get dhi.io/<image>:<tag> --output vex.json
```

> [!NOTE]
>
> `docker scout vex get` 命令需要 [Docker Scout CLI](https://github.com/docker/scout-cli/) 版本 1.18.3 或更高版本。
>
> 如果镜像在您的设备上本地存在，则必须在镜像名称前加上 `registry://` 前缀。例如，使用 `registry://docs/dhi-python:3.13` 而不是 `docs/dhi-python:3.13`。

## 探索 VEX 文件

导出 VEX 证明后，您可以检查其内容以了解每个声明的含义并按状态进行过滤。
