---
title: 输入参考
description: 策略输入字段的参考文档
---

# 输入参考

当 Buildx 评估策略时,它通过 `input` 对象提供有关构建输入的信息。`input` 的结构取决于 Dockerfile 引用的资源类型。

## 输入类型

构建输入对应于 Dockerfile 指令:

| Dockerfile 指令                         | 输入类型 | 访问模式       |
| --------------------------------------- | -------- | -------------- |
| `FROM alpine:latest`                    | Image    | `input.image`  |
| `COPY --from=builder /app /app`         | Image    | `input.image`  |
| `ADD https://example.com/file.tar.gz /` | HTTP     | `input.http`   |
| `RUN curl https://example.com/`        | HTTP     | `input.http`   |
| `ADD git@github.com:user/repo.git /src` | Git      | `input.git`    |
| 构建上下文 (`.`)                        | Local    | `input.local`  |

每种输入类型都有可用于策略评估的特定字段。

## HTTP 输入

HTTP 输入表示使用 `ADD` 指令通过 HTTP 或 HTTPS 下载的文件,或者当启用 BuildKit 代理时来自 `RUN` 指令的请求。请参阅[阻止构建步骤中的 URL](/build/policies/usage#block-urls-in-build-steps)。

### 示例 Dockerfile

```dockerfile
FROM alpine
ADD --checksum=sha256:abc123... https://example.com/app.tar.gz /app.tar.gz
```

### 可用字段

#### `input.http.url`

资源的完整 URL。

```rego
allow if {
    input.http.url == "https://example.com/app.tar.gz"
}
```

#### `input.http.schema`

URL 方案(`http` 或 `https`)。

```rego
# 所有下载都需要 HTTPS
allow if {
    input.http.schema == "https"
}
```

#### `input.http.host`

URL 中的主机名。

```rego
# 允许从批准的域下载
allow if {
    input.http.host == "cdn.example.com"
}
```

#### `input.http.path`

URL 的路径组件。

```rego
allow if {
    startswith(input.http.path, "/releases/")
}
```

#### `input.http.checksum`

使用 `ADD --checksum=...` 指定的校验和(如果存在)。如果未提供校验和,则为空字符串。

```rego
# 所有下载都需要校验和
allow if {
    input.http.checksum != ""
}
```

#### `input.http.hasAuth`

指示请求是否包含身份验证(HTTP 基本身份验证或承载令牌)的布尔值。

```rego
# 内部服务器需要身份验证
allow if {
    input.http.host == "internal.company.com"
    input.http.hasAuth
}
```

## 镜像输入

镜像输入表示来自 `FROM` 指令或 `COPY --from` 引用的容器镜像。

### 示例 Dockerfile

```dockerfile
FROM alpine:3.19@sha256:abc123...
COPY --from=builder:latest /app /app
```

### 可用字段

#### `input.image.ref`

Dockerfile 中编写的完整镜像引用。

```rego
allow if {
    input.image.ref == "alpine:3.19@sha256:abc123..."
}
```

#### `input.image.host`

注册表主机名。Docker Hub 镜像使用 `"docker.io"`。

```rego
# 仅允许 Docker Hub 镜像
allow if {
    input.image.host == "docker.io"
}

# 仅允许来自 GitHub Container Registry 的镜像
allow if {
    input.image.host == "ghcr.io"
}
```

#### `input.image.repo`

不带注册表主机的仓库名称。

```rego
allow if {
    input.image.repo == "library/alpine"
}
```

#### `input.image.fullRepo`

包括注册表主机的完整仓库路径。

```rego
allow if {
    input.image.fullRepo == "docker.io/library/alpine"
}
```

#### `input.image.tag`

引用的标签部分。如果使用摘要引用,则为空。

```rego
# 仅允许特定标签
allow if {
    input.image.tag == "3.19"
}
```

#### `input.image.isCanonical`

指示引用是否使用摘要(`@sha256:...`)的布尔值。

```rego
# 需要摘要引用
allow if {
    input.image.isCanonical
}
```

#### `input.image.checksum`

镜像清单的 SHA256 摘要。

```rego
allow if {
    input.image.checksum == "sha256:abc123..."
}
```

#### `input.image.platform`

多平台镜像的目标平台。

```rego
allow if {
    input.image.platform == "linux/amd64"
}
```

#### `input.image.os`

镜像配置中的操作系统。

```rego
allow if {
    input.image.os == "linux"
}
```

#### `input.image.arch`

镜像配置中的 CPU 架构。

```rego
allow if {
    input.image.arch == "amd64"
}
```

#### `input.image.hasProvenance`

指示镜像是否具有来源证明的布尔值。

```rego
# 生产镜像需要来源证明
allow if {
    input.image.hasProvenance
}
```

#### `input.image.provenance`

从镜像的 SLSA 来源证明中解析的元数据。Buildx 支持 SLSA v0.2 和 v1 断言。字段取决于证明记录的内容;缺少的字段不等同于布尔值 `false`。

| 字段 | 描述 |
| ----- | ----------- |
| `predicateType` | SLSA 来源证明断言 URI。 |
| `buildType` | 构建过程的标识符。 |
| `builderID` | 证明中记录的构建器标识符。 |
| `invocationID` | 构建调用的标识符。 |
| `startedOn`, `finishedOn` | RFC 3339 格式的构建时间戳。 |
| `configSource.uri` | 包含构建定义的源的 URI。 |
| `configSource.digest` | 源摘要算法到值的映射。 |
| `configSource.path` | 源中构建定义的路径。 |
| `frontend` | 用于构建的 BuildKit 前端。 |
| `buildArgs` | 构建参数名称到值的映射。 |
| `rawArgs` | 前端参数的映射,包括 `build-arg:` 前缀。 |
| `reproducible` | 证明是否声明构建可重现。 |
| `hermetic` | 证明是否声明构建是密封的。 |
| `completeness.parameters` | 构建参数是否完全记录。 |
| `completeness.environment` | 环境是否完全记录(v0.2)。 |
| `completeness.materials` | 构建依赖项是否完全记录。 |

例如,要求声明构建是密封的并记录所有依赖项的证明:

```rego
allow if {
    input.image.provenance.hermetic == true
    input.image.provenance.completeness.materials == true
}
```

在策略评估期间访问这些字段会根据需要解析来源证明元数据。要在不评估策略的情况下检查它,请明确请求字段:

```console
$ docker buildx policy eval --print --fields image.provenance \
    docker-image://registry.example.com/team/app:latest
```

这些字段描述证明中的声明。要验证谁生成了它,还要检查镜像的[证明签名](#inputimagesignatures)。

#### `input.image.labels`

镜像配置中的镜像标签映射。

```rego
# 检查特定标签
allow if {
    input.image.labels["org.opencontainers.image.vendor"] == "Example Corp"
}
```

#### `input.image.signatures`

证明签名数组。数组中的每个签名具有以下字段:

- `kind`: 签名类型(例如 `"docker-github-builder"`, `"self-signed"`)
- `type`: 签名类型(例如 `"bundle-v0.3"`, `"simplesigning-v1"`)
- `timestamps`: 来自透明度日志的可信时间戳
- `dockerReference`: Docker 镜像引用
- `isDHI`: 指示这是否是 Docker Hardened Image 的布尔值
- `signer`: Sigstore 证书详细信息

```rego
# 至少需要一个签名
allow if {
    count(input.image.signatures) > 0
}
```

对于 Sigstore 签名,`signer` 对象提供来自签名工作流程的详细证书信息:

- `certificateIssuer`: 证书颁发者
- `subjectAlternativeName`: 证书中的主题备用名称
- `buildSignerURI`: 构建签名者的 URI
- `buildSignerDigest`: 构建签名者的摘要
- `runnerEnvironment`: CI/CD 运行器环境
- `sourceRepositoryURI`: 源仓库 URL
- `sourceRepositoryDigest`: 源仓库摘要
- `sourceRepositoryRef`: 源仓库引用(分支/标签)
- `sourceRepositoryIdentifier`: 源仓库标识符
- `sourceRepositoryOwnerURI`: 仓库所有者 URI
- `buildConfigURI`: 构建配置 URI
- `buildTrigger`: 触发构建的内容
- `runInvocationURI`: CI/CD 运行调用 URI

```rego
# 需要来自 GitHub Actions 的签名
allow if {
    some sig in input.image.signatures
    sig.signer.runnerEnvironment == "github-hosted"
    startswith(sig.signer.sourceRepositoryURI, "https://github.com/myorg/")
}
```

### 来源证明材料

`input.image.provenance.materials` 包含镜像来源证明中记录的构建依赖项。每个条目都是一个输入对象,具有与直接构建输入相同的 `image`、`git` 或 `http` 字段。

例如,检查用于构建基础镜像的 Git 仓库:

```rego
allow if {
    some material in input.image.provenance.materials
    material.git.host == "github.com"
    material.git.remote == "https://github.com/myorg/base.git"
}
```

镜像材料可以有自己的 `image.provenance.materials` 数组。访问嵌套字段以根据需要解析这些依赖项的元数据。Buildx 支持镜像、Git 和 HTTP 材料源;不支持的材料 URI 会被跳过并显示警告。检查父镜像不会自动将您的规则应用于每个材料。为需要验证的依赖项编写显式条件。

要在不评估策略的情况下检查嵌套字段,请使用 `--fields`:

```console
$ docker buildx policy eval --print \
    --fields 'image.provenance.materials[0].git.commitChecksum' \
    docker-image://registry.example.com/team/base:latest
```

示例请求第一个材料的 Git 元数据。为要检查的材料选择索引和字段。

## Git 输入

Git 输入表示在 `ADD` 指令中引用或用作构建上下文的 Git 仓库。

### 示例 Dockerfile

```dockerfile
ADD git@github.com:moby/buildkit.git#v0.12.0 /src
```

### 可用字段

#### `input.git.schema`

URL 方案(`https`、`http`、`git` 或 `ssh`)。

```rego
# Git 克隆需要 HTTPS
allow if {
    input.git.schema == "https"
}
```

#### `input.git.host`

Git 主机(例如 `github.com`、`gitlab.com`)。

```rego
allow if {
    input.git.host == "github.com"
}
```

#### `input.git.remote`

完整的 Git URL。

```rego
allow if {
    input.git.remote == "https://github.com/moby/buildkit.git"
}
```

#### `input.git.ref`

Git 引用。

```rego
allow if {
    input.git.ref == "refs/heads/master"
}
```

#### `input.git.tagName`

如果引用是标签,则为标签名称。

```rego
# 仅允许版本标签
allow if {
    regex.match(`^v[0-9]+\.[0-9]+\.[0-9]+$`, input.git.tagName)
}
```

#### `input.git.branch`

如果引用是分支,则为分支名称。

```rego
allow if {
    input.git.branch == "main"
}
```

#### `input.git.subDir`

仓库中的子目录路径(如果指定)。

```rego
# 确保克隆来自根目录
allow if {
    input.git.subDir == ""
}
```

#### `input.git.isCommitRef`

指示引用是否为提交 SHA(而不是分支或标签名称)的布尔值。

```rego
# 生产需要提交 SHA
allow if {
    input.env.target == "production"
    input.git.isCommitRef
}
```

#### `input.git.checksum`

Git 引用的校验和。对于提交引用和分支,这是提交哈希。对于带注释的标签,这是标签对象哈希。

```rego
allow if {
    input.git.checksum == "abc123..."
}
```

#### `input.git.commitChecksum`

引用指向的提交哈希。对于带注释的标签,这与 `checksum`(标签对象哈希)不同。对于提交引用和分支,这与 `checksum` 相同。

```rego
allow if {
    input.git.commitChecksum == "abc123..."
}
```

#### `input.git.isAnnotatedTag`

指示引用是否为带注释的标签(而不是轻量级标签)的布尔值。

```rego
# 需要带注释的标签
allow if {
    input.git.tagName != ""
    input.git.isAnnotatedTag
}
```

#### `input.git.commit`

包含提交元数据的对象:

- `author`: 作者姓名、电子邮件、时间
- `committer`: 提交者姓名、电子邮件、时间
- `message`: 提交消息
- `pgpSignature`: PGP 签名详细信息(如果已签名)
- `sshSignature`: SSH 签名详细信息(如果已签名)

```rego
# 检查提交作者
allow if {
    input.git.commit.author.email == "maintainer@example.com"
}
```

#### `input.git.tag`

包含带注释标签的标签元数据的对象:

- `tagger`: 标签者姓名、电子邮件、时间
- `message`: 标签消息
- `pgpSignature`: PGP 签名详细信息(如果已签名)
- `sshSignature`: SSH 签名详细信息(如果已签名)

```rego
# 需要签名标签
allow if {
    input.git.tag.pgpSignature != null
}
```

## 本地输入

本地输入表示构建上下文目录。

### 可用字段

#### `input.local.name`

本地上下文的名称或路径。

```rego
allow if {
    input.local.name == "."
}
```

本地输入通常比远程输入限制少,但您仍然可以编写策略来强制执行上下文要求。

## 环境字段

`input.env` 对象提供用户调用构建时设置的构建配置信息,而不是特定于资源类型的信息。

### 可用字段

#### `input.env.filename`

正在构建的 Dockerfile 的名称。

```rego
# 生产 Dockerfile 的更严格规则
allow if {
    input.env.filename == "Dockerfile"
    input.image.isCanonical
}

# 开发的宽松规则
allow if {
    input.env.filename == "Dockerfile.dev"
}
```

#### `input.env.target`

多阶段构建的构建目标。

```rego
# 仅对发布构建需要签名
allow if {
    input.env.target == "release"
    input.git.tagName != ""
    verify_git_signature(input.git.tag, "maintainer.asc")
}
```

#### `input.env.depth`

输入在来源证明材料树中的深度。直接构建输入的深度为 `0`,其材料的深度为 `1`,每个嵌套材料的深度增加 1。例如,在迭代 `input.image.provenance.materials` 时访问 `material.env.depth`。

#### `input.env.args`

使用 `--build-arg` 传递的构建参数。按键访问特定参数。

```rego
# 检查构建参数值
allow if {
    input.env.args.ENVIRONMENT == "production"
    input.image.hasProvenance
}
```

## 下一步

- 查看[内置函数](/build/policies/built-ins)以获取用于检查和验证输入属性的内置辅助函数
- 浏览[示例策略](/build/policies/examples)以了解常见模式
- 阅读有关 [Rego](https://www.openpolicyagent.org/docs/latest/policy-language/) 的信息以了解高级策略逻辑
