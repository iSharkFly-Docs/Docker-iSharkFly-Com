---
title: 策略模板和示例
description: 浏览从快速入门配置到生产级安全模板的策略示例
---

# 策略模板和示例

本页提供完整的、可用的策略示例,您可以复制和修改。示例分为两部分:用于快速采用的入门策略,以及用于全面安全的生产模板。

如果您是策略新手,请从教程开始:[介绍](/build/policies/intro)、[镜像验证](/build/policies/validate-images)和[Git 验证](/build/policies/validate-git)。这些页面教授单独的技术。本页展示组合这些技术的完整策略。

## 如何使用这些示例

1. 将策略代码复制到 Dockerfile 旁边的 `Dockerfile.rego` 文件中
2. 使用您的特定值自定义任何 todo 注释
3. 通过运行 `docker build .` 进行测试并验证策略按预期工作
4. 根据团队需求进行改进

### 在 bake 中使用示例

这些策略适用于 `docker buildx build` 和 `docker buildx bake`。对于 bake,将策略放在 Dockerfile 旁边,它会自动加载。要使用其他策略:

```hcl
target "default" {
  dockerfile = "Dockerfile"
  policy = ["extra.rego"]
}
```

有关完整的 bake 集成详细信息,请参阅[使用指南](/build/policies/usage)。

## 入门

这些策略可以立即使用,只需最少或无需自定义。使用它们快速采用策略并向团队展示价值。

### 对开发友好的基线

一个允许典型开发工作流程同时阻止明显安全问题的宽松策略。

```rego
package docker

default allow := false

allow if input.local
allow if input.git

# 允许常见的公共注册表
allow if {
  input.image.host == "docker.io"  # Docker Hub
}

allow if {
  input.image.host == "ghcr.io"  # GitHub Container Registry
}

allow if {
  input.image.host == "dhi.io"  # Docker Hardened Images
}

# 所有下载都需要 HTTPS
allow if {
  input.http.schema == "https"
}

decision := {"allow": allow}
```

此策略允许本地和 Git 上下文、来自 Docker Hub、GitHub Container Registry 和 [Docker Hardened Images](/dhi/) 的镜像,以及通过 HTTPS 的 `ADD` 下载。它阻止 HTTP 下载和非标准注册表。

何时使用:作为策略新手团队的起点。提供基本安全性而不会干扰开发工作流程。

### 注册表允许列表

控制构建可以从哪些注册表拉取镜像。

```rego
package docker

default allow := false

allow if input.local

# TODO: 添加您的内部注册表主机名
allowed_registries := ["docker.io", "ghcr.io", "dhi.io", "registry.company.com"]

allow if {
  input.image.host in allowed_registries
}

# 允许从 Docker Hub 镜像的 DHI 镜像(DHI 企业用户)
# TODO: 替换为您的组织命名空间
allow if {
  input.image.host == "docker.io"
  startswith(input.image.repo, "myorg/dhi-")
}

deny_msg contains msg if {
  not allow
  input.image
  msg := sprintf("registry %s is not in the allowlist", [input.image.host])
}

decision := {"allow": allow, "deny_msg": deny_msg}
```

此策略将镜像拉取限制为已批准的注册表。自定义并添加您的内部注册表到列表。如果您有 DHI 企业订阅并已将 Docker Hardened Images 镜像到 Docker Hub,请添加规则以允许来自组织命名空间的镜像。

何时使用:执行有关已批准镜像源的企业策略。防止开发人员使用任意公共注册表。

### 将基础镜像固定到摘要

需要摘要引用以实现可重现的构建。

```rego
package docker

default allow := false

allow if input.local

# 所有镜像都需要摘要引用
allow if {
  input.image.isCanonical
}

deny_msg contains msg if {
  not allow
  input.image
  msg := sprintf("image %s must use digest reference (e.g., @sha256:...)", [input.image.ref])
}

decision := {"allow": allow, "deny_msg": deny_msg}
```

此策略要求镜像使用像 `alpine@sha256:abc123...` 这样的摘要引用,而不是像 `alpine:3.19` 这样的标签。摘要是不可变的 - 相同的摘要始终解析为相同的镜像内容。

何时使用:确保构建可重现性。防止在更新上游标签时构建中断。某些环境中需要合规性。

### 控制外部依赖

在构建期间固定下载的特定版本依赖项。

```rego
package docker

default allow := false

allow if input.local

# 允许任何镜像(根据需要添加限制)
allow if input.image

# TODO: 添加您允许的 Git 仓库和标签
allowed_repos := {
  "https://github.com/moby/buildkit.git": ["v0.26.1", "v0.27.0"],
}
# 仅允许来自 allowed_repos 的 Git 输入
allow if {
  some repo, versions in allowed_repos
  input.git.remote == repo
  input.git.tagName in versions
}

# TODO: 添加您允许的下载
allow if {
  input.http.url == "https://example.com/app-v1.0.tar.gz"
}

decision := {"allow": allow}
```

此策略为外部依赖项创建允许列表。添加您的 Git 仓库及其批准的版本标签和 URL。

何时使用:控制在构建中可以使用哪些外部依赖项。防止构建拉取任意版本或未经验证的下载。

## 生产模板

这些模板展示了全面的安全模式。它们需要自定义,但展示了生产环境的最佳实践。

### 镜像证明和来源证明

要求镜像具有来自可信构建器的来源证明。

```rego
package docker

default allow := false

allow if input.local

# TODO: 添加您的仓库名称
allowed_repos := ["myorg/backend", "myorg/frontend", "myorg/worker"]

# 生产镜像需要完整的证明
allow if {
  some repo in allowed_repos
  input.image.repo == repo
  input.image.hasProvenance
  some sig in input.image.signatures
  trusted_github_builder(sig, repo)
}

# 验证来自主分支的 GitHub Actions 构建的辅助函数
trusted_github_builder(sig, repo) if {
  sig.signer.certificateIssuer == "CN=sigstore-intermediate,O=sigstore.dev"
  sig.signer.issuer == "https://token.actions.githubusercontent.com"
  startswith(sig.signer.buildSignerURI, sprintf("https://github.com/myorg/%s/.github/workflows/", [repo]))
  sig.signer.sourceRepositoryRef == "refs/heads/main"
  sig.signer.runnerEnvironment == "github-hosted"
}

# 允许带有内置证明的 Docker Hardened Images
allow if {
  input.image.host == "dhi.io"
  input.image.isCanonical
  input.image.hasProvenance
}

# 允许带摘要的官方基础镜像
allow if {
  input.image.repo == "alpine"
  input.image.host == "docker.io"
  input.image.isCanonical
}

decision := {"allow": allow}
```

此模板验证您的应用程序镜像是否具有来源证明,并且是由 GitHub Actions 从主分支构建的。使用摘要时允许 Docker Hardened Images,因为它们默认包含全面的证明。其他基础镜像必须使用摘要。

自定义:

- 将 `allowed_repos` 替换为您的镜像名称
- 更新 `trusted_github_builder()` 中的组织名称
- 为您使用的其他基础镜像添加规则

何时使用:为生产部署执行供应链安全。确保镜像由可审计来源证明的可信 CI/CD 管道构建。

### 签名的 Git 发布

对 Git 依赖项强制执行来自可信维护者的签名标签。

```rego
package docker

default allow := false

allow if input.local

allow if input.image

# TODO: 替换为您的仓库 URL
is_buildkit if {
    input.git.remote == "https://github.com/moby/buildkit.git"
}

is_version_tag if {
    is_buildkit
    regex.match(`^v[0-9]+\.[0-9]+\.[0-9]+$`, input.git.tagName)
}

# 版本标签必须签名
allow if {
    is_version_tag
    input.git.tagName != ""
    verify_git_signature(input.git.tag, "maintainers.asc")
}

# 允许开发的未签名引用
allow if {
    is_buildkit
    not is_version_tag
}

decision := {"allow": allow}
```

此模板要求生产发布标签由可信维护者签名。开发分支和提交可以不签名。

设置:

1. 将维护者 PGP 公钥导出到 `maintainers.asc`:
   ```console
   $ gpg --export --armor user1@example.com user2@example.com > maintainers.asc
   ```
2. 将 `maintainers.asc` 放在策略文件的同一目录中

自定义:

- 替换 `is_buildkit` 中的仓库 URL
- 更新 PGP 密钥环文件中的维护者
- 如需要,调整版本标签正则表达式模式

何时使用:验证生产依赖项来自签名发布。防止受损发布或未授权更新。

### 多注册表策略

为内部和外部注册表应用不同的验证规则。

```rego
package docker

default allow := false

allow if input.local

# TODO: 替换为您的内部注册表主机名
internal_registry := "registry.company.com"

# 内部注册表:基本验证
allow if {
  input.image.host == internal_registry
}

# 外部注册表:严格验证
allow if {
  input.image.host != internal_registry
  input.image.host != ""
  input.image.isCanonical
  input.image.hasProvenance
}

# Docker Hub:特定镜像允许列表
allow if {
  input.image.host == "docker.io"
  # TODO: 添加您批准的基础镜像
  input.image.repo in ["alpine", "golang", "node"]
  input.image.isCanonical
}

# Docker Hardened Images:默认可信,具有内置证明
allow if {
  input.image.host == "dhi.io"
  input.image.isCanonical
}

decision := {"allow": allow}
```

此模板在内部和外部镜像源之间定义信任边界。内部镜像需要最少的验证,而外部镜像需要摘要和来源证明。来自 `dhi.io` 的 Docker Hardened Images 被视为可信,因为它们包含全面的证明和安全保证。

自定义:

- 设置您的内部注册表主机名
- 添加您批准的 Docker Hub 基础镜像
- 根据您的安全策略调整验证要求

何时使用:拥有内部注册表且需要为内部和外部源制定不同规则的组织。在安全性和实际工作流程需求之间取得平衡。

### 多环境策略

根据构建目标或阶段应用不同的规则。例如,

```rego
package docker

default allow := false

allow if input.local

# TODO: 定义您的环境检测逻辑
is_production if {
  input.env.target == "production"
}

is_development if {
  input.env.target == "development"
}

# 生产:严格规则 - 仅带来源证明的摘要镜像
allow if {
  is_production
  input.image.isCanonical
  input.image.hasProvenance
}

# 开发:宽松规则 - 任何镜像
allow if {
  is_development
  input.image
}

# 预发布继承生产规则(默认目标检测)
allow if {
  not is_production
  not is_development
  input.image.isCanonical
}

decision := {"allow": allow}
```

此模板使用构建目标应用不同的验证级别。生产需要证明和摘要,开发是宽松的,预发布使用适度规则。

自定义:

- 更新环境检测逻辑(目标名称、构建参数等)
- 调整每个环境的验证要求
- 根据需要添加更多环境

何时使用:为不同部署阶段使用单独构建配置的团队。允许在开发中灵活性,同时对生产强制执行严格规则。

### 完整的依赖项固定

将所有输入类型的所有外部依赖项固定到特定版本。

```rego
package docker

default allow := false

allow if input.local

# TODO: 添加带有精确摘要的固定镜像
# Docker Hub 镜像使用 docker.io 作为主机
allowed_dockerhub := {
  "alpine": "sha256:4b7ce07002c69e8f3d704a9c5d6fd3053be500b7f1c69fc0d80990c2ad8dd412",
  "golang": "sha256:abc123...",
}

allow if {
  input.image.host == "docker.io"
  some repo, digest in allowed_dockerhub
  input.image.repo == repo
  input.image.checksum == digest
}

# TODO: 添加您固定的 DHI 镜像
allowed_dhi := {
  "python": "sha256:def456...",
  "node": "sha256:ghi789...",
}

allow if {
  input.image.host == "dhi.io"
  some repo, digest in allowed_dhi
  input.image.repo == repo
  input.image.checksum == digest
}

# TODO: 添加您固定的 Git 依赖项
allowed_git := {
  "https://github.com/moby/buildkit.git": {
    "tag": "v0.26.1",
    "commit": "abc123...",
  },
}

allow if {
  some url, version in allowed_git
  input.git.remote == url
  input.git.tagName == version.tag
  input.git.commitChecksum == version.commit
}

# TODO: 添加您固定的 HTTP 下载
allowed_downloads := {
  "https://releases.example.com/app-v1.0.tar.gz": "sha256:def456...",
}

allow if {
  some url, checksum in allowed_downloads
  input.http.url == url
  input.http.checksum == checksum
}

decision := {"allow": allow}
```

此模板将每个外部依赖项固定到带有加密验证的精确版本。镜像使用摘要,Git 仓库使用提交 SHA,下载使用校验和。

自定义:

- 添加所有带有精确版本/校验和的依赖项
- 更新依赖项时维护此文件
- 考虑通过 CI/CD 自动化更新

何时使用:最大可重现性和安全性。确保构建始终使用所有依赖项的精确版本。高安全性或受监管环境所需。

### 手动签名验证

通过检查签名元数据字段验证镜像签名。

```rego
package docker

default allow := false

allow if input.local

# 需要有效的 GitHub Actions 签名
allow if {
    input.image
    input.image.hasProvenance
    some sig in input.image.signatures
    valid_github_signature(sig)
}

# 验证 GitHub Actions 签名的辅助函数
valid_github_signature(sig) if {
    # Sigstore 无密钥签名
    sig.signer.certificateIssuer == "CN=sigstore-intermediate,O=sigstore.dev"
    sig.signer.issuer == "https://token.actions.githubusercontent.com"

    # TODO: 替换为您的组织
    startswith(sig.signer.buildSignerURI, "https://github.com/myorg/.github/workflows/")
    startswith(sig.signer.sourceRepositoryURI, "https://github.com/myorg/")

    # 验证 GitHub 托管运行器
    sig.signer.runnerEnvironment == "github-hosted"

    # 需要时间戳
    count(sig.timestamps) > 0
}

decision := {"allow": allow}
```

此策略验证镜像是由 GitHub Actions 使用 Sigstore 无密钥签名构建的。

自定义:

- 将 `myorg` 替换为您的 GitHub 组织
- 调整工作流程路径限制
- 根据需要添加其他签名字段检查

何时使用:强制执行镜像由 CI/CD 构建并具有可验证签名,而不是由开发人员手动推送。

## 下一步

- 为您的策略编写单元测试:[测试构建策略](/build/policies/testing)
- 查看[内置函数](/build/policies/built-ins)以进行签名验证和证明检查
- 检查[输入参考](/build/policies/inputs)以获取所有可验证的可用字段
- 阅读教程以获取详细说明:[介绍](/build/policies/intro)、[镜像验证](/build/policies/validate-images)、[Git 验证](/build/policies/validate-git)
