---
title: 将 Docker 加固镜像策略应用到您的镜像
description: 了解如何使用 Docker Scout CLI 让您自己的镜像符合 Docker 加固镜像的安全性和合规性标准。
---

# 将 Docker 加固镜像策略应用到您的镜像

Docker 发布了一套 Docker 加固镜像（DHI）所遵循的安全性和合规性策略，因此您可以让自己的镜像达到相同的标准。您可以使用 [`docker scout policy`](/scout/policy/local) 命令根据这些策略评估镜像。

这些策略包含了诸如以非 root 用户运行、不包含可修复的严重和高危漏洞、不包含嵌入式恶意软件或秘密信息，以及提供已签名的供应链认证等要求。它们不验证镜像是否为 DHI 或基于 DHI 基础镜像构建；而是检查镜像是否达到了 DHI 所遵循的相同标准。

与内置的 Docker Scout 策略不同，DHI 策略并未嵌入到 CLI 中。它们作为 Rego 源代码在 [`docker-hardened-images/policies`](https://github.com/docker-hardened-images/policies) 仓库中维护，并作为 OCI 策略包发布在 [`dhi/policies`](https://hub.docker.com/repository/docker/dhi/policies/general)。您可以在评估时使用 `--policy-bundle` 标志拉取该包，这样您就可以在本地、CI 中或同时在两处应用 DHI 标准，而无需向 Docker Scout 服务发送任何数据。

## DHI 包中的策略

`dhi/policies` 包包含以下策略：

| 策略 | 策略名称 | 检查内容 |
| --- | --- | --- |
| 非开发镜像不使用默认 root 用户 | `dhi-default-non-root-user` | 镜像配置为以非 root 用户运行。 |
| 超过修复 SLA 的可修复漏洞 | `fixable-vulnerabilities` | 没有超过修复 SLA 未解决的可修复 CVE（严重和高危为 7 天，其他为 30 天）。 |
| 无高知名度漏洞 | `high-profile-vulnerabilities` | 镜像不包含精心策划的知名 CVE 列表，可选包括 CISA KEV 目录。 |
| 无嵌入式恶意软件 | `dhi-no-embedded-malware` | 存在恶意软件扫描认证且通过。 |
| 无嵌入式秘密信息 | `dhi-no-embedded-secrets` | 存在秘密信息扫描认证且通过。 |
| 无失败测试 | `dhi-no-failing-tests` | 存在测试认证且通过。 |
| 已签名的供应链认证 | `dhi-signed-supply-chain-attestations` | 附加了 SBOM 和来源认证且已签名。 |
| 非预期的 shell 或包管理器 | `dhi-unintentional-shell-or-package-manager` | 镜像中不存在未声明的 shell 或包管理器。 |
| STIG 扫描 | `dhi-stig-scan-score` | 对于符合 FIPS 的镜像，STIG 扫描达到所需分数。 |

**策略名称**是您在 `--policy-config` 文件中引用的稳定 ID，用于启用、禁用或调整策略。

有关权威列表和每个策略的 Rego 源代码，请参阅 [`docker-hardened-images/policies`](https://github.com/docker-hardened-images/policies) 仓库。

## 前提条件

- [Docker Scout CLI 插件](/scout/install)。它包含在 Docker Desktop 中。
- 有权从 Docker Hub 拉取 `dhi/policies` 包。身份验证使用您现有的 Docker 注册表凭据，因此请先登录：

  ```console
  $ docker login
  ```

## 根据 DHI 策略评估镜像

要根据 DHI 策略包评估镜像，请使用 `--policy-bundle` 标志将包引用传递给 `docker scout policy`：

```console
$ docker scout policy <image> --policy-bundle dhi/policies:latest
```

CLI 会拉取该包，将镜像索引到 SBOM 中，使用 CVE 和 VEX 数据进行丰富，并根据这些数据评估包中的每个策略。包会按摘要缓存，因此针对同一包重新运行不会重新下载它。

### 示例：构建并评估基于 DHI 的镜像

以下示例从 DHI 基础镜像构建一个镜像，并根据 DHI 策略包进行评估。

#### 步骤 1：在 Dockerfile 中使用 DHI 基础镜像

创建一个使用 DHI 目录中的 Docker 加固镜像作为基础的 Dockerfile。例如：

```dockerfile
# Dockerfile
FROM dhi.io/python:3.13

ENTRYPOINT ["python", "-c", "print('Hello from a DHI-based image')"]
```

#### 步骤 2：构建镜像

打开终端并导航到包含 Dockerfile 的目录。然后，构建镜像并将其加载到本地镜像存储中：

```console
$ docker build --load -t my-dhi-app:v1 .
```

#### 步骤 3：根据 DHI 策略评估镜像

登录并根据 DHI 策略包评估本地镜像：

```console
$ docker login
$ docker scout policy my-dhi-app:v1 \
  --policy-bundle dhi/policies:latest
```

该命令会打印包中每个策略的合规性结果，以及任何违规的详细信息。

## 自定义 DHI 策略

您可以使用 `--policy-config` 文件调整哪些策略运行以及它们的阈值。[`docker-hardened-images/policies`](https://github.com/docker-hardened-images/policies) 仓库包含一个示例 `config.json`，您可以从中开始。

```console
$ docker scout policy my-dhi-app:v1 \
  --policy-bundle dhi/policies:latest \
  --policy-config ./config.json
```

配置文件通过 [DHI 包中的策略](#dhi-包中的策略) 中列出的**策略名称**匹配策略，并允许您禁用单个策略或调整其设置。例如，以下配置禁用 STIG 扫描策略，并在高知名度漏洞策略中选择退出 CISA KEV 检查：

```json
{
  "policies": [
    {
      "name": "dhi-stig-scan-score",
      "enabled": false
    },
    {
      "name": "high-profile-vulnerabilities",
      "config": {
        "include_cisa_kev": false
      }
    }
  ]
}
```

有关完整的配置文件格式，请参阅[配置内置策略](/scout/policy/local#configure-built-in-policies)。

您还可以将 DHI 包与内置的 Docker Scout 策略、其他包或您自己的自定义 Rego 文件组合使用。`--policy-bundle`、`--policy-file` 和 `--policy-dir` 都是可重复的：

```console
$ docker scout policy my-dhi-app:v1 \
  --policy-bundle dhi/policies:latest \
  --policy-file ./custom.rego
```

有关编写自定义策略和组合策略源的更多信息，请参阅[评估策略](/scout/policy/local)。

## 在 CI 中强制执行策略合规性

使用 [Docker Scout GitHub Action](https://github.com/docker/scout-action) 在每次推送时评估 DHI 策略，并在镜像不符合策略时使工作流失败。以下工作流构建镜像，然后根据 DHI 策略包进行评估：

```yaml
name: DHI policy check

on:
  push:

env:
  IMAGE_NAME: my-dhi-app:${{ github.sha }}

jobs:
  policy:
    runs-on: ubuntu-latest
    steps:
      - name: Check out the repository
        uses: actions/checkout@v4

      - name: Set up Docker Buildx
        uses: docker/setup-buildx-action@v3

      - name: Log in to Docker Hub
        uses: docker/login-action@v3
        with:
          username: ${{ secrets.DOCKER_USER }}
          password: ${{ secrets.DOCKER_PAT }}

      - name: Build the image
        uses: docker/build-push-action@v6
        with:
          context: .
          load: true
          tags: ${{ env.IMAGE_NAME }}

      - name: Evaluate DHI policies
        uses: docker/scout-action@v1.23.1
        with:
          command: policy
          image: ${{ env.IMAGE_NAME }}
          policy-bundle: dhi/policies:latest
          exit-code: true
```

`docker/login-action` 步骤使用 Docker Hub 进行身份验证，以便运行器可以拉取 DHI 基础镜像和 `dhi/policies` 包。将您的 Docker Hub 用户名和[个人访问令牌](/security/access-tokens/personal-access-tokens)作为 `DOCKER_USER` 和 `DOCKER_PAT` 仓库秘密存储。

设置 `exit-code: true` 可在任何策略不满足时使该步骤失败。`policy-bundle` 输入接受以逗号分隔的包列表，您可以将其与 `policy-file`、`policy-dir` 和 `policy-config` 输入组合使用，这与 CLI 标志相同。

有关在 CI 中运行策略评估的更多信息，请参阅[评估策略](/scout/policy/local#use-in-ci)。
