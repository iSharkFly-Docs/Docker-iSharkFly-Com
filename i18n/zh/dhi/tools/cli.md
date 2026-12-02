---
title: 使用 DHI CLI
description: 了解如何安装和使用 docker dhi，用于管理 Docker 加固镜像的命令行接口。
---

# 使用 DHI CLI

`docker dhi` 命令行接口 (CLI) 是一个用于管理 Docker 加固镜像的工具：
- 浏览可用的 DHI 镜像及其元数据目录
- 查看 DHI 镜像的证明，包括 SBOM 和来源
- 将 DHI 镜像镜像到您的 Docker Hub 组织
- 创建和管理 DHI 镜像的自定义
- 为企业包仓库生成身份验证
- 监控自定义构建

## 安装

`docker dhi` CLI 在 [Docker Desktop](/desktop/) 版本 4.65 及更高版本中可用。
您也可以安装独立的 `dhictl` 二进制文件。

### Docker Desktop

`docker dhi` 命令包含在 Docker Desktop 4.65 及更高版本中。无需额外安装。

### 独立二进制文件

1. 从 [releases](https://github.com/docker-hardened-images/dhictl/releases) 页面为您的平台下载 `dhictl` 二进制文件。
2. 将其移动到您的 `PATH` 中的目录：
    - 在 _Linux_ 和 _macOS_ 上执行 `mv dhictl /usr/local/bin/`
    - 在 _Windows_ 上将 `dhictl.exe` 移动到您的 `PATH` 中的目录

## 使用

每个命令都有使用 `--help` 标志可访问的内置帮助：

```console
$ docker dhi --help
$ docker dhi catalog list --help
```

### 浏览 DHI 目录

列出所有可用的 DHI 镜像：

```console
$ docker dhi catalog list
```

按类型、名称或合规性过滤：

```console
$ docker dhi catalog list --type image
$ docker dhi catalog list --filter golang
$ docker dhi catalog list --fips
$ docker dhi catalog list --stig
```

获取特定镜像的详细信息，包括可用标签和 CVE 计数：

```console
$ docker dhi catalog get <image-name>
```

### 查看证明

列出附加到 DHI 镜像的所有证明：

```console
$ docker dhi attestation list dhi/nginx:1.27
$ docker dhi attestation list dhi/nginx:1.27 --platform linux/amd64
$ docker dhi attestation list dhi/nginx:1.27 --predicate-type https://slsa.dev/provenance/v1
$ docker dhi attestation list dhi/nginx:1.27 --json
```

通过其引用摘要获取特定证明：

```console
$ docker dhi attestation get dhi/nginx:1.27 sha256:<digest>
$ docker dhi attestation get dhi/nginx:1.27 sha256:<digest> -o provenance.json
```

显示镜像的 SPDX SBOM：

```console
$ docker dhi attestation sbom dhi/nginx:1.27
$ docker dhi attestation sbom dhi/nginx:1.27 --platform linux/amd64
```

### 镜像 DHI 镜像

> **订阅：** Docker 加固镜像 Select 或 Enterprise

开始将一个或多个 DHI 镜像镜像到您的 Docker Hub 组织：

```console
$ docker dhi mirror start --org my-org \
  dhi/golang,my-org/dhi-golang \
  dhi/nginx,my-org/dhi-nginx \
  dhi/prometheus-chart,my-org/dhi-prometheus-chart
```

镜像带依赖项：

```console
$ docker dhi mirror start --org my-org dhi/golang,my-org/dhi-golang --dependencies
```

列出组织中镜像的镜像：

```console
$ docker dhi mirror list --org my-org
```

按名称或类型过滤镜像的镜像：

```console
$ docker dhi mirror list --org my-org --filter python
$ docker dhi mirror list --org my-org --type image
$ docker dhi mirror list --org my-org --type helm-chart
```

停止镜像一个或多个镜像：

```console
$ docker dhi mirror stop dhi-golang --org my-org
$ docker dhi mirror stop dhi-python dhi-golang --org my-org
```

停止镜像并删除仓库：

```console
$ docker dhi mirror stop dhi-golang --org my-org --delete
$ docker dhi mirror stop dhi-golang --org my-org --delete --force
```

### 自定义 DHI 镜像

> **订阅：** Docker 加固镜像 Select 或 Enterprise

CLI 可用于创建和管理 DHI 镜像自定义。有关使用 GUI 创建自定义的详细
说明，请参见[自定义 Docker
加固镜像](/dhi/how-to/customize)。

以下是 CLI 命令的快速参考。有关所有
选项和标志的完整详细信息，请参见
[CLI 参考](/reference/cli/docker/dhi/)。

```console
# 准备单个自定义脚手架
$ docker dhi customization prepare golang 1.25 \
  --org my-org \
  --destination my-org/dhi-golang \
  --name "golang with git" \
  > my-customization.yaml

# 准备批量自定义脚手架（通过 stdin 传递 JSON 数组）
$ echo '[{"destination":"my-org/dhi-golang","tag-definition-id":"golang/alpine-3.23/1.24-dev"}]' \
  | docker dhi customization prepare --name "golang with git" --org my-org \
  > my-customization.yaml

# 创建自定义
$ docker dhi customization create my-customization.yaml --org my-org

# 使用标志覆盖创建（标志优先于 YAML 文件）
$ docker dhi customization create my-customization.yaml --org my-org \
  --destination my-org/dhi-golang \
  --name "golang with git"

# 列出自定义
$ docker dhi customization list --org my-org

# 按名称、仓库或来源过滤自定义
$ docker dhi customization list --org my-org --filter git
$ docker dhi customization list --org my-org --repo dhi-golang
$ docker dhi customization list --org my-org --source golang

# 按 ID 获取自定义
$ docker dhi customization get <id> --org my-org

# 更新自定义
# YAML 文件必须包含 'id' 字段以标识要更新的自定义
$ docker dhi customization edit my-customization.yaml --org my-org

# 按 ID 删除自定义
$ docker dhi customization delete <id> --org my-org

# 删除多个自定义
$ docker dhi customization delete <id1> <id2> --org my-org

# 无确认提示删除
$ docker dhi customization delete <id> --org my-org --force
```

有关所有 YAML 字段的完整参考，请参见
[镜像自定义 YAML 文件](/dhi/how-to/customize#image-customization-yaml-file)。
对于 Helm chart，请参见
[Helm chart 自定义 YAML 文件](/dhi/how-to/customize#helm-chart-customization-yaml-file)。

### 企业包身份验证

> **订阅：** Docker 加固镜像 Enterprise

生成用于访问企业加固
包仓库的身份验证凭据。这些凭据在配置您的包
管理器以在您自己的镜像中安装合规性和安全补丁包时使用。有关详细
说明，请参见[企业
仓库](/dhi/how-to/hardened-packages#enterprise-repository)。

对于基于 Alpine 的镜像：

```console
$ docker dhi auth apk
```

对于基于 Debian 的镜像：

```console
$ docker dhi auth deb
```

### 监控自定义构建

> **订阅：** Docker 加固镜像 Select 或 Enterprise

列出自定义的构建：

```console
$ docker dhi customization build list <customization-id> --org my-org
$ docker dhi customization build list <customization-id> --org my-org --json
```

获取特定构建的详细信息：

```console
$ docker dhi customization build get <customization-id> <build-id> --org my-org
$ docker dhi customization build get <customization-id> <build-id> --org my-org --json
```

查看构建日志：

```console
$ docker dhi customization build logs <customization-id> <build-id> --org my-org
$ docker dhi customization build logs <customization-id> <build-id> --org my-org --json
```

### JSON 输出

大多数列表和获取命令支持 `--json` 标志以获得机器可读输出：

```console
$ docker dhi catalog list --json
$ docker dhi catalog get golang --json
$ docker dhi attestation list dhi/nginx:1.27 --json
$ docker dhi mirror list --org my-org --json
$ docker dhi mirror start --org my-org dhi/golang,my-org/dhi-golang --json
$ docker dhi customization list --org my-org --json
$ docker dhi customization build list <customization-id> --org my-org --json
```

## 配置

`docker dhi` CLI 可以使用位于以下位置的 YAML 文件进行配置：
- 在 _Linux_ 和 _macOS_ 上：`$HOME/.config/dhictl/config.yaml`
- 在 _Windows_ 上：`%USERPROFILE%\.config\dhictl\config.yaml`

如果设置了 `$XDG_CONFIG_HOME`，配置文件位于 `$XDG_CONFIG_HOME/dhictl/config.yaml`。

可用的配置选项：

| 选项      | 环境变量 | 描述                                                                                                               |
|-------------|----------------------|---------------------------------------------------------------------------------------------------------------------------|
| `org`       | `DHI_ORG`            | 用于镜像和自定义命令的默认 Docker Hub 组织。                                                    |
| `api_token` | `DHI_API_TOKEN`      | 用于身份验证的访问令牌，通过交换个人访问令牌 (PAT) 或组织访问令牌 (OAT) 获得访问令牌。 |

环境变量优先于配置文件值。

要获取访问令牌，交换[个人访问令牌
(PAT)](/security/access-tokens/personal-access-tokens) 或
[组织访问令牌
(OAT)](/security/access-tokens/organization-access-tokens)：

```console
$ export DHI_API_TOKEN=$(curl -s -X POST https://hub.docker.com/v2/auth/token \
  -H "Content-Type: application/json" \
  -d '{"identifier": "<identifier>", "secret": "<token>"}' \
  | jq -r .access_token)
```

使用您的 Docker Hub 用户名作为 PAT 的 `identifier`，或使用您的组织名称作为 OAT。
