---
title: 验证镜像输入
description: 编写策略来验证构建中使用的容器镜像
---

# 验证镜像输入

容器镜像是最常见的构建输入。每个 `FROM` 指令都会拉取镜像,`COPY --from` 引用会拉取其他镜像。验证这些镜像可保护您的构建供应链免受受损注册表、意外更新和未授权基础镜像的影响。

本指南教您编写验证镜像输入的策略,从基本的允许列表到高级证明检查。

## 前置条件

您应该了解[介绍](/build/policies/intro)中的策略基础知识:创建策略文件、基本 Rego 语法以及策略在构建期间如何评估。

## 什么是镜像输入?

镜像输入来自两个 Dockerfile 指令:

```dockerfile
# FROM 指令
FROM alpine:3.22
FROM golang:1.25-alpine AS builder

# COPY --from 引用
COPY --from=builder /app /app
COPY --from=nginx:latest /etc/nginx/nginx.conf /nginx.conf
```

这些引用中的每一个都会触发策略评估。您的策略可以检查镜像元数据、验证证明并在构建继续之前强制执行约束。

## 允许列表特定仓库

最简单的镜像策略限制可以使用哪些仓库。这可以防止开发人员使用未经审查的任意镜像。

创建一个仅允许 Alpine 的策略:

```rego [Dockerfile.rego]
package docker

default allow := false

allow if input.local

allow if {
  input.image.repo == "alpine"
}

decision := {"allow": allow}
```

此策略:

- 默认拒绝所有输入
- 允许本地构建上下文
- 允许来自 `alpine` 仓库的任何镜像(任何标签或摘要)

使用 Dockerfile 进行测试:

```dockerfile [Dockerfile]
FROM alpine
RUN echo "hello"
```

```console
$ docker build .
```

构建成功。尝试更改为 `FROM ubuntu`:

```console
$ docker build .
```

构建失败,因为 `ubuntu` 与允许的仓库不匹配。

## 比较语义版本

使用 Rego 的 `semver` 函数将镜像限制为特定版本范围:

```rego
package docker

default allow := false

allow if input.local

# 允许 Go 1.21 或更新版本
allow if {
  input.image.repo == "golang"
  semver.is_valid(input.image.tag)
  semver.compare(input.image.tag, "1.21.0") >= 0
}

decision := {"allow": allow}
```

`semver.compare(a, b)` 函数比较语义版本并返回:

- 如果版本 `a` 小于 `b`,则返回 `-1`
- 如果版本相等,则返回 `0`
- 如果版本 `a` 大于 `b`,则返回 `1`

在比较之前使用 `semver.is_valid()` 检查标签是否为有效的语义版本。

限制为特定版本范围:

```rego
allow if {
  input.image.repo == "node"
  version := input.image.tag
  semver.is_valid(version)
  semver.compare(version, "20.0.0") >= 0  # 20.0.0 或更新版本
  semver.compare(version, "21.0.0") < 0   # 早于 21.0.0
}
```

这仅允许 Node.js 20.x 版本。该模式适用于使用语义版本控制的任何镜像。

这些 `semver` 函数是标准的 Rego 内置函数,记录在 [OPA 策略参考](https://www.openpolicyagent.org/docs/latest/policy-reference/#semver)中。

## 需要摘要引用

像 `alpine:3.22` 这样的标签可以更改 - 有人可以使用相同的标签推送新镜像。像 `alpine@sha256:abc123...` 这样的摘要是不可变的。

### 要求用户提供摘要

您可以要求用户始终在 Dockerfile 中指定摘要:

```rego
package docker

default allow := false

allow if input.local

allow if {
  input.image.isCanonical
}

decision := {"allow": allow}
```

当用户的引用包含摘要时,`isCanonical` 字段为 `true`。此策略将允许:

```dockerfile
FROM alpine@sha256:4b7ce07002c69e8f3d704a9c5d6fd3053be500b7f1c69fc0d80990c2ad8dd412
```

但拒绝仅标签引用,如 `FROM alpine:3.22`。

### 固定到特定摘要

或者(或另外),您可以验证镜像的实际摘要是否与特定值匹配,无论用户如何编写引用:

```rego
allow if {
  input.image.repo == "alpine"
  input.image.checksum == "sha256:4b7ce07002c69e8f3d704a9c5d6fd3053be500b7f1c69fc0d80990c2ad8dd412"
}

decision := {"allow": allow}
```

这检查拉取的镜像的实际内容摘要。它将允许两者:

```dockerfile
FROM alpine:3.22
FROM alpine@sha256:4b7ce...
```

只要解析的镜像具有指定的摘要。这对于将关键基础镜像固定到已知良好的版本很有用。

## 限制注册表

控制构建可以从哪些注册表拉取。这有助于执行企业策略或限制为可信源。

```rego
package docker

default allow := false

allow if input.local

# 允许 Docker Hub 镜像
allow if {
  input.image.host == "docker.io"  # Docker Hub
  input.image.repo == "alpine"
}

# 允许来自内部注册表的镜像
allow if {
  input.image.host == "registry.company.com"
}

decision := {"allow": allow}
```

`host` 字段包含注册表主机名。Docker Hub 镜像使用 `"docker.io"` 作为主机值。测试:

```dockerfile
FROM alpine                                    # 允许(Docker Hub)
FROM registry.company.com/myapp:latest         # 允许(公司注册表)
FROM ghcr.io/someorg/image:latest              # 拒绝(错误的注册表)
```

当您需要包括注册表的完整路径时使用 `fullRepo`:

```rego
allow if {
  input.image.fullRepo == "docker.io/library/alpine"
}
```

## 验证平台约束

多架构镜像支持不同的操作系统和 CPU 架构。您可以将构建限制为特定平台:

```rego
package docker

default allow := false

allow if input.local

allow if {
  input.image.os == "linux"
  input.image.arch in ["amd64", "arm64"]
}

decision := {"allow": allow}
```

此策略:

- 在列表中定义支持的架构
- 检查 `input.image.os` 是否匹配 Linux
- 验证 `input.image.arch` 是否在支持的列表中

`os` 和 `arch` 字段来自镜像清单,反映实际的镜像平台。这与 Docker 的自动平台选择一起工作 - 策略验证 Buildx 解析的内容,而不是您指定的内容。

## 检查镜像元数据

镜像包含元数据,如环境变量、标签和工作目录。您可以验证这些以确保镜像满足要求。

检查特定环境变量:

```rego
package docker

default allow := false

allow if input.local

allow if {
  input.image.repo == "golang"
  input.image.workingDir == "/go"
  some ver in input.image.env
  startswith(ver, "GOLANG_VERSION=")
  some toolchain in input.image.env
  toolchain == "GOTOOLCHAIN=local"
}

decision := {"allow": allow}
```

此策略通过检查以下内容来验证官方 Go 镜像:

- 工作目录是 `/go`
- 环境设置了 `GOLANG_VERSION`
- 环境包括 `GOTOOLCHAIN=local`

`input.image.env` 字段是 `KEY=VALUE` 格式的字符串数组。使用 Rego 的 `some` 迭代来搜索数组。

检查镜像标签:

```rego
allow if {
  input.image.labels["org.opencontainers.image.vendor"] == "Example Corp"
  input.image.labels["org.opencontainers.image.version"] != ""
}
```

`labels` 字段是一个映射,因此您使用方括号表示法访问值。

## 需要证明和来源证明

现代镜像包括[证明](/build/metadata/attestations/):关于镜像如何构建的机器可读元数据。[来源证明](/build/metadata/attestations/slsa-provenance)描述构建过程,[SBOM](/build/metadata/attestations/sbom) 列出其中的软件。

需要来源证明:

```rego
package docker

default allow := false

allow if input.local

allow if {
  input.image.hasProvenance
}

decision := {"allow": allow}
```

当镜像具有来源证明或 SBOM [证明](/build/metadata/attestations/)时,`hasProvenance` 字段为 `true`。

### 检查来源证明元数据

使用 `input.image.provenance` 检查镜像的构建方式。例如,要求声明密封构建并记录所有依赖项的来源证明:

```rego
package docker

default allow := false

allow if input.local

allow if {
  input.image.provenance.hermetic == true
  input.image.provenance.completeness.materials == true
}

decision := {"allow": allow}
```

具有缺失字段的镜像无法满足这些条件。其他来源证明字段包括构建器身份、构建参数和构建定义源;请参阅[来源证明输入参考](/build/policies/inputs#inputimageprovenance)。当您需要信任证明的来源时,将这些检查与签名验证配对。

## 验证 GitHub Actions 签名

对于使用 GitHub Actions 构建的镜像,通过检查签名元数据验证它们来自可信工作流程:

```rego
allow if {
  input.image.repo == "myapp"
  input.image.hasProvenance
  some sig in input.image.signatures
  valid_github_signature(sig)
}

# 验证 GitHub Actions 签名的辅助函数
valid_github_signature(sig) if {
  sig.signer.certificateIssuer == "CN=sigstore-intermediate,O=sigstore.dev"
  sig.signer.issuer == "https://token.actions.githubusercontent.com"
  startswith(sig.signer.buildSignerURI, "https://github.com/myorg/")
  sig.signer.runnerEnvironment == "github-hosted"
}

decision := {"allow": allow}
```

此模式适用于使用 Sigstore 无密钥签名的任何 GitHub Actions 工作流程。签名元数据提供构建来源的加密证明。有关完整的签名验证示例,请参阅[示例策略](/build/policies/examples)。

## 验证来源证明材料

镜像的来源证明可以通过 `input.image.provenance.materials` 公开有关其自己的构建依赖项的元数据。使用此方法检查基础镜像的源,而不仅仅是检查基础镜像的注册表和标签。

以下策略要求基础镜像的来源证明包括具有已批准仓库和提交的 Git 材料:

```rego
package docker

default allow := false

allow if input.local

allow if {
  some material in input.image.provenance.materials
  material.git.remote == "https://github.com/myorg/base.git"
  material.git.commitChecksum == "0123456789abcdef0123456789abcdef01234567"
}

decision := {"allow": allow}
```

将仓库和提交替换为您批准的源。这会检查至少一个匹配的材料;它不会限制其他依赖项。对于镜像材料,您还可以检查它们的来源证明和嵌套材料。有关支持的源和元数据解析,请参阅[材料输入参考](/build/policies/inputs#provenance-materials)。

## 组合多个检查

真实的策略通常组合多个检查。一个 `allow` 规则中的多个条件意味着 AND - 全部必须为真:

```rego
package docker

default allow := false

allow if input.local

# 生产镜像需要一切
allow if {
  input.image.repo == "alpine"
  input.image.isCanonical
  input.image.hasProvenance
}

decision := {"allow": allow}
```

多个 `allow` 规则意味着 OR - 任何规则都可以匹配:

```rego
package docker

default allow := false

allow if input.local

# 允许带有严格检查的 Alpine
allow if {
  input.image.repo == "alpine"
  input.image.isCanonical
}

# 允许带有不同检查的 Go
allow if {
  input.image.repo == "golang"
  input.image.workingDir == "/go"
}

decision := {"allow": allow}
```

使用此模式对不同的基础镜像应用不同的要求。

## 下一步

您现在了解如何在构建策略中验证容器镜像。要继续学习:

- 学习 [Git 仓库验证](/build/policies/validate-git)以获取源代码输入
- 浏览[示例策略](/build/policies/examples)以获取完整的策略模式
- 阅读[内置函数](/build/policies/built-ins)以进行签名验证和证明检查
- 检查[输入参考](/build/policies/inputs)以获取所有可用的镜像字段
