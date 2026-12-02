---
title: 使用构建策略
description: 将策略应用于构建并迭代开发策略
---

# 使用构建策略

构建策略验证构建输入,并可以在构建步骤期间检查 HTTP(S) 请求。本指南介绍如何迭代开发策略,以及如何使用 `docker buildx build` 和 `docker buildx bake` 将策略应用于构建。

## 前置条件

- Buildx 0.31.0 或更高版本 - 检查您的版本:`docker buildx version`
- BuildKit 0.26.0 或更高版本 - 使用以下命令验证:`docker buildx inspect --bootstrap`

如果您使用的是 Docker Desktop,请确保使用包含这些更新的版本。

## 策略开发工作流程

Buildx 自动加载与 Dockerfile 名称匹配的策略。当您使用 `Dockerfile` 构建时,Buildx 会在同一目录中查找 `Dockerfile.rego`。对于名为 `app.Dockerfile` 的文件,它会查找 `app.Dockerfile.rego`。有关配置选项和手动策略加载,请参阅[高级:策略配置](#advanced-policy-configuration)部分。

编写策略是一个迭代过程:

1. 从基本的拒绝所有策略开始。
2. 使用调试日志进行构建,以查看 Dockerfile 使用的输入。
3. 根据调试输出添加规则以允许特定源。
4. 测试和改进。

### 查看 Dockerfile 中的输入

要查看 Dockerfile 引用的输入(镜像、Git 仓库、HTTP 下载),请使用调试日志进行构建:

```console
$ docker buildx build --progress=plain --policy log-level=debug .
```

镜像源的示例输出:

```text
#1 0.010 checking policy for source docker-image://alpine:3.19 (linux/arm64)
#1 0.011 policy input: {
#1 0.011   "env": {
#1 0.011     "filename": "."
#1 0.011   },
#1 0.011   "image": {
#1 0.011     "ref": "docker.io/library/alpine:3.19",
#1 0.011     "host": "docker.io",
#1 0.011     "repo": "alpine",
#1 0.011     "tag": "3.19",
#1 0.011     "platform": "linux/arm64"
#1 0.011   }
#1 0.011 }
#1 0.011 unknowns for policy evaluation: [input.image.checksum input.image.labels ...]
#1 0.012 policy decision for source docker-image://alpine:3.19: ALLOW
```

这显示了完整的输入结构、哪些字段未解析以及每个源的策略决策。有关所有可用字段,请参阅[输入参考](/build/policies/inputs)。

### 使用 policy eval 测试策略

使用 [`docker buildx policy eval`](/reference/cli/docker/buildx/policy/eval) 测试您的策略是否允许特定源,而无需运行完整构建。

注意:`docker buildx policy eval` 测试指定为参数的源。它不会解析您的 Dockerfile 以评估所有输入 - 为此,[使用 --progress=plain 进行构建](#viewing-inputs-from-your-dockerfile)。

测试您的策略是否允许本地上下文:

```console
$ docker buildx policy eval .
```

无输出意味着策略允许该源。如果被拒绝,您会看到:

```console
ERROR: policy denied
```

测试其他源:

```console
$ docker buildx policy eval https://example.com              # 测试 HTTP
$ docker buildx policy eval https://github.com/org/repo.git  # 测试 Git
```

默认情况下,`--print` 显示从源字符串解析的引用信息(如 `repo`、`tag`、`host`),而不从注册表获取。要检查需要获取源的元数据(如 `labels`、`checksum` 或 `hasProvenance`),请使用 `--fields` 指定要获取的字段:

```console
$ docker buildx policy eval --print --fields image.labels docker-image://alpine:3.19
```

可以将多个字段指定为逗号分隔的列表。

### 迭代开发示例

这是开发策略的实用工作流程:

1. 从基本的拒绝所有策略开始:

   ```rego [Dockerfile.rego]
   package docker

   default allow := false

   allow if input.local

   decision := {"allow": allow}
   ```

2. 使用调试日志进行构建,以查看 Dockerfile 使用的输入:

   ```console
   $ docker buildx build --progress=plain --policy log-level=debug .
   ```

   输出显示被拒绝的镜像及其输入结构:

   ```text
   #1 0.026 checking policy for source docker-image://docker.io/library/alpine:3.19
   #1 0.027 policy input: {
   #1 0.027   "image": {
   #1 0.027     "repo": "alpine",
   #1 0.027     "tag": "3.19",
   #1 0.027     ...
   #1 0.027   }
   #1 0.027 }
   #1 0.028 policy decision for source docker-image://alpine:3.19: DENY
   #1 ERROR: source "docker-image://alpine:3.19" not allowed by policy
   ```

3. 添加允许 alpine 镜像的规则:

   ```rego
   allow if {
       input.image.repo == "alpine"
   }
   ```

4. 再次构建以验证策略是否有效:

   ```console
   $ docker buildx build .
   ```

如果失败,请参阅[调试](/build/policies/debugging)以获取故障排除指南。

## 在 `docker build` 中使用策略

一旦您开发并测试了策略,就可以将其应用于真实构建。

### 基本用法

在 Dockerfile 旁边创建策略:

```dockerfile [Dockerfile]
FROM alpine:3.19
RUN echo "hello"
```

```rego [Dockerfile.rego]
package docker

default allow := false

allow if input.local

allow if {
    input.image.repo == "alpine"
}

decision := {"allow": allow}
```

正常构建:

```console
$ docker buildx build .
```

Buildx 自动加载策略并在构建之前验证 `alpine:3.19` 镜像。

### 使用不同的 Dockerfile 名称构建

使用 `-f` 指定 Dockerfile:

```console
$ docker buildx build -f app.Dockerfile .
```

Buildx 在同一目录中查找 `app.Dockerfile.rego`。

### 使用手动策略构建

向自动策略添加额外策略:

```console
$ docker buildx build --policy filename=extra-checks.rego .
```

`Dockerfile.rego`(自动)和 `extra-checks.rego`(手动)都必须通过。

### 在没有自动策略的情况下构建

仅使用您指定的策略:

```console
$ docker buildx build --policy reset=true,filename=strict.rego .
```

## 阻止构建步骤中的 URL

要检查来自 `RUN` 指令的 HTTP(S) 请求,请在策略的 `decision` 对象中添加 `"caps": {"exec.proxy": true}`。这会启用 BuildKit 的代理,该代理根据您的 `input.http` 规则检查请求。默认情况下,这些规则仅适用于 `ADD` 下载。

将此策略保存为 Dockerfile 旁边的 `Dockerfile.rego`,以允许 Debian 软件包下载并阻止对其他主机的请求:

```rego [Dockerfile.rego]
package docker

default allow := false

allow if input.local

allow if {
    input.image.repo == "debian"
}

allow if {
    input.http.host == "deb.debian.org"
}

decision := {
    "allow": allow,
    "caps": {"exec.proxy": true},
}
```

使用此 Dockerfile 进行测试:

```dockerfile [Dockerfile]
FROM debian:trixie
RUN apt-get update && apt-get install -y curl
RUN curl -f http://example.com/
```

```console
$ docker buildx build --no-cache --progress=plain .
```

从 `deb.debian.org` 下载的软件包成功。代理使用 HTTP 403 拒绝对 `example.com` 的请求,`curl -f` 使构建失败。在测试时使用 `--no-cache` 以再次运行步骤。

要限制单个 URL,请使用 `input.http.url` 或同时匹配 `input.http.host` 和 `input.http.path`。请参阅 [HTTP 输入参考](/build/policies/inputs#http-inputs)。

代理支持 Linux 构建步骤。应用程序必须使用注入的代理环境变量并信任 BuildKit 的 HTTPS 证书。BuildKit 将证书添加到系统信任存储。绕过代理的流量会被阻止。

### 为 CI 构建器启用代理

对于专用的 CI 构建器,使用 `--buildkitd-flags '--proxy-network'` 为所有构建启用代理:

```console
$ docker buildx create --name ci-policy --driver docker-container \
    --buildkitd-flags '--proxy-network' --use --bootstrap
```

这取代了每个策略文件中的 `exec.proxy` 选择加入。您仍然需要策略来限制 URL。

## 在 bake 中使用策略

[Bake](/build/bake/) 支持自动策略加载,就像 `docker buildx build` 一样。将 `Dockerfile.rego` 放在 Dockerfile 旁边并运行:

```console
$ docker buildx bake
```

### bake 文件中的手动策略

在 `docker-bake.hcl` 中指定其他策略:

```hcl [docker-bake.hcl]
target "default" {
  dockerfile = "Dockerfile"
  policy = ["extra.rego"]
}
```

`policy` 属性采用策略文件列表。除了自动的 `Dockerfile.rego`(如果存在)之外,Bake 还会加载这些策略。

### bake 中的多个策略

```hcl [docker-bake.hcl]
target "webapp" {
  dockerfile = "Dockerfile"
  policy = [
    "shared/base-policy.rego",
    "security/image-signing.rego"
  ]
}
```

所有策略都必须通过才能成功构建目标。

### 每个目标不同的策略

为不同的目标应用不同的验证规则:

```hcl [docker-bake.hcl]
target "development" {
  dockerfile = "dev.Dockerfile"
  policy = ["policies/permissive.rego"]
}

target "production" {
  dockerfile = "prod.Dockerfile"
  policy = ["policies/strict.rego", "policies/signing-required.rego"]
}
```

使用适当的目标构建:

```console
$ docker buildx bake development  # 使用宽松策略
$ docker buildx bake production   # 使用严格策略
```

### 使用策略选项的 bake

在 `policy` 列表中使用对象来为目标配置策略加载和评估。每个对象支持 `filename`、`reset`、`disabled`、`strict` 和 `log-level`,其含义与 [`docker buildx build --policy` 选项](#manual-policy-configuration)相同。

例如,仅加载指定的策略并要求构建器支持策略:

```hcl [docker-bake.hcl]
target "production" {
  policy = [{
    filename = "policies/production.rego"
    reset    = true
    strict   = true
  }]
}
```

使用 `disabled = true` 禁用目标的策略评估。对于跨选定目标的每次调用覆盖,请使用 `--policy` 标志:

```console
$ docker buildx bake --policy disabled=true production
```

## 在 CI/CD 中测试

通过使用 `--policy` 标志运行构建来在持续集成中验证策略。有关在运行构建之前对策略进行单元测试,请参阅[测试构建策略](/build/policies/testing)。

在 CI 构建期间测试策略:

```yaml [.github/workflows/test-policies.yml]
name: Test Build Policies
on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v6
      - uses: docker/setup-buildx-action@v4
      - name: Test build with policy
        run: docker buildx build --policy strict=true .
```

这确保策略更改不会破坏构建,并且新规则按预期工作。`strict=true` 标志在未加载策略时使构建失败(例如,如果构建使用的 BuildKit 实例太旧且不支持策略)。

## 高级:策略配置

本节涵盖高级策略加载机制和配置选项。

### 自动策略加载

Buildx 自动加载与 Dockerfile 名称匹配的策略。当您使用 `Dockerfile` 构建时,Buildx 会在同一目录中查找 `Dockerfile.rego`。对于名为 `app.Dockerfile` 的文件,它会查找 `app.Dockerfile.rego`。

```text
project/
├── Dockerfile
├── Dockerfile.rego          # 为 Dockerfile 自动加载
├── app.Dockerfile
├── app.Dockerfile.rego      # 为 app.Dockerfile 自动加载
└── src/
```

这种自动加载意味着在大多数情况下您不需要命令行标志。在 Dockerfile 旁边创建策略文件并构建:

```console
$ docker buildx build .
```

Buildx 检测到 `Dockerfile.rego` 并在运行构建之前评估它。

> [!NOTE]
> 策略文件必须与它们验证的 Dockerfile 位于同一目录中。Buildx 不会搜索父目录或子目录。

### 策略未加载时

如果 Buildx 找不到匹配的 `.rego` 文件,构建将在没有策略评估的情况下继续。要要求策略并在未找到策略时失败,请使用严格模式:

```console
$ docker buildx build --policy strict=true .
```

如果未加载策略或 BuildKit 守护进程不支持策略,这将使构建失败。

### 手动策略配置

`--policy` 标志允许您指定其他策略、覆盖自动加载或控制策略行为。

基本语法:

```console
$ docker buildx build --policy filename=custom.rego .
```

这会加载 `custom.rego`,以及自动的 `Dockerfile.rego`(如果存在)。

多个策略:

```console
$ docker buildx build --policy filename=policy1.rego --policy filename=policy2.rego .
```

所有策略都必须通过才能成功构建。使用此方法来强制执行分层要求(基本策略 + 项目特定规则)。

可用选项:

| 选项                | 描述                                             | 示例                       |
| ------------------- | ----------------------------------------------- | ------------------------- |
| `filename=<path>`   | 从指定文件加载策略                               | `filename=custom.rego`    |
| `reset=true`        | 忽略自动策略,仅使用指定的策略                     | `reset=true`              |
| `disabled=true`     | 禁用所有策略评估                                  | `disabled=true`           |
| `strict=true`       | 如果 BuildKit 不支持策略则失败                    | `strict=true`             |
| `log-level=<level>` | 控制策略日志记录(error, warn, info, debug, none)。使用 `debug` 查看完整的输入 JSON 和未解析的字段 | `log-level=debug`         |

使用逗号组合选项:

```console
$ docker buildx build --policy filename=extra.rego,strict=true .
```

### 使用 policy eval 探索源

`docker buildx policy eval` 命令允许您快速探索和测试源,而无需运行构建。

#### 使用 --print 检查输入结构

使用 `--print` 查看任何源的输入结构,而不运行策略评估:

```console
$ docker buildx policy eval --print https://github.com/moby/buildkit.git
```

```json
{
  "git": {
    "schema": "https",
    "host": "github.com",
    "remote": "https://github.com/moby/buildkit.git"
  }
}
```

测试不同的源类型:

```console
# HTTP 下载
$ docker buildx policy eval --print https://releases.hashicorp.com/terraform/1.5.0/terraform.zip

# 镜像(需要 docker-image:// 前缀)
$ docker buildx policy eval --print docker-image://alpine:3.19

# 本地上下文
$ docker buildx policy eval --print .
```

显示从源解析的信息,而不获取。使用 `--fields` 获取特定元数据(请参阅[上文](#testing-policies-with-policy-eval))。

#### 使用特定策略文件进行测试

`--file` 标志(`-f`)通过提供基本 Dockerfile 名称(不带 `.rego` 扩展名)指定要加载的策略文件。这对于针对与不同 Dockerfile 关联的策略测试源很有用。

例如,要针对 `app.Dockerfile` 的策略测试源:

```console
$ docker buildx policy eval --file app.Dockerfile .
```

这会加载 `app.Dockerfile.rego` 并测试它是否允许源 `.`(本地目录)。如果未指定,该标志默认为 `Dockerfile`。

针对您的策略测试不同的源:

```console
$ docker buildx policy eval --file app.Dockerfile \
    https://github.com/org/repo.git
$ docker buildx policy eval --file app.Dockerfile docker-image://alpine:3.19
```

要改为从标准输入读取策略,请使用 `--file -`。Buildx 直接读取策略,而不将 `.rego` 附加到文件名:

```console
$ cat app.Dockerfile.rego | docker buildx policy eval --file - \
    docker-image://alpine:3.19
```

#### 评估特定平台

使用 `--platform` 选择策略评估其镜像元数据的平台。如果没有它,Buildx 使用构建器第一个工作进程的第一个平台。

```console
$ docker buildx policy eval --platform linux/arm64 \
    docker-image://alpine:3.19
$ docker buildx policy eval --platform linux/arm64 --print \
    --fields image.labels docker-image://alpine:3.19
```

### 重置自动加载

要仅使用您指定的策略并忽略自动 `.rego` 文件:

```console
$ docker buildx build --policy reset=true,filename=custom.rego .
```

这会跳过 `Dockerfile.rego` 并仅加载 `custom.rego`。

### 临时禁用策略

禁用策略评估以进行测试或紧急情况:

```console
$ docker buildx build --policy disabled=true .
```

构建在没有任何策略检查的情况下继续。谨慎使用 - 您正在绕过安全控制。

## 下一步

- 为您的策略编写单元测试:[测试构建策略](/build/policies/testing)
- 调试策略失败:[调试](/build/policies/debugging)
- 浏览可用示例:[示例策略](/build/policies/examples)
- 参考所有输入字段:[输入参考](/build/policies/inputs)
