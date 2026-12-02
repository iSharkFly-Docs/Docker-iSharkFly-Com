---
title: docker buildx build
description: 启动构建
---

# docker buildx build

**描述：** 启动构建

**用法：** `docker buildx build [OPTIONS] PATH | URL | -`

**别名：** `docker build`, `docker builder build`, `docker image build`, `docker buildx b`

## 描述

`docker buildx build` 命令使用 BuildKit 启动构建。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--add-host` |  | 添加自定义的主机到 IP 映射（格式：`host:ip`） |
| `--allow` |  | 允许额外的特权授权（例如，`network.host`、`security.insecure`、`device`、`buildx.local.delete`） |
| `--annotation` |  | 向镜像添加注解 |
| `--attest` |  | 证明参数（格式：`type=sbom,generator=image`） |
| `--build-arg` |  | 设置构建时变量 |
| `--build-context` |  | 附加构建上下文（例如，name=path） |
| `--cache-from` |  | 外部缓存源（例如，`user/app:cache`、`type=local,src=path/to/dir`） |
| `--cache-to` |  | 缓存导出目标（例如，`user/app:cache`、`type=local,dest=path/to/dir`） |
| `--call` | `build` | 设置评估构建的方法（`check`、`outline`、`targets`） |
| `--cgroup-parent` |  | 为构建期间的 `RUN` 指令设置父 cgroup |
| `--check` |  | `--call=check` 的简写形式 |
| `-f`, `--file` |  | Dockerfile 的名称（默认：`PATH/Dockerfile`） |
| `--iidfile` |  | 将镜像 ID 写入文件 |
| `--label` |  | 为镜像设置元数据 |
| `--load` |  | `--output=type=docker` 的简写形式 |
| `--metadata-file` |  | 将构建结果元数据写入文件 |
| `--network` |  | 为构建期间的 `RUN` 指令设置网络模式 |
| `--no-cache` |  | 构建镜像时不使用缓存 |
| `--no-cache-filter` |  | 不缓存指定的阶段 |
| `-o`, `--output` |  | 输出目标（格式：`type=local,dest=path`） |
| `--platform` |  | 设置构建的目标平台 |
| `--policy` |  | 策略配置（格式：`filename=path[,filename=path][,reset=true\|false][,disabled=true\|false][,strict=true\|false][,log-level=level]`） |
| `--progress` | `auto` | 设置进度输出类型（`auto`、`none`、`plain`、`quiet`、`rawjson`、`tty`）。使用 plain 显示容器输出 |
| `--provenance` |  | `--attest=type=provenance` 的简写形式 |
| `--pull` |  | 始终尝试拉取所有引用的镜像 |
| `--push` |  | `--output=type=registry,unpack=false` 的简写形式 |
| `-q`, `--quiet` |  | 抑制构建输出并在成功时打印镜像 ID |
| `--resource` |  | 构建容器的资源限制（格式：`memory=2g`、`cpu-quota=50000`） |
| `--sbom` |  | `--attest=type=sbom` 的简写形式 |
| `--secret` |  | 向构建公开密钥（格式：`id=mysecret[,src=/local/secret]`） |
| `--shm-size` |  | 构建容器的共享内存大小 |
| `--ssh` |  | SSH 代理套接字或密钥以供构建公开（格式：`default\|<id>[=<socket>\|<key>[,<key>]]`） |
| `-t`, `--tag` |  | 镜像标识符（格式：`[registry/]repository[:tag]`） |
| `--target` |  | 设置要构建的目标构建阶段 |
| `--ulimit` |  | Ulimit 选项 |

## 示例

### 向容器 hosts 文件添加条目（--add-host） {#add-host}

您可以通过使用一个或多个 `--add-host` 标志，将其他主机添加到构建容器的 `/etc/hosts` 文件中。此示例为名为 `my-hostname` 和 `my_hostname_v6` 的主机添加静态地址：

```console
$ docker buildx build --add-host my_hostname=8.8.8.8 --add-host my_hostname_v6=2001:4860:4860::8888 .
```

如果您需要构建连接到在主机上运行的服务，可以为 `--add-host` 使用特殊的 `host-gateway` 值。在以下示例中，构建容器将 `host.docker.internal` 解析为主机的网关 IP。

```console
$ docker buildx build --add-host host.docker.internal=host-gateway .
```

您可以在方括号中包装 IPv6 地址。
`=` 和 `:` 都是有效的分隔符。
以下示例中的两种格式都是有效的：

```console
$ docker buildx build --add-host my-hostname:10.180.0.1 --add-host my-hostname_v6=[2001:4860:4860::8888] .
```

### 创建注解（--annotation） {#annotation}

```text
--annotation="key=value"
--annotation="[type:]key=value"
```

向镜像索引、清单或描述符添加 OCI 注解。
以下示例向镜像清单添加 `foo=bar` 注解：

```console
$ docker buildx build -t TAG --annotation "foo=bar" --push .
```

您可以选择添加类型前缀来指定注解的级别。默认情况下，会对镜像清单进行注解。以下示例将 `foo=bar` 注解添加到镜像索引而不是清单：

```console
$ docker buildx build -t TAG --annotation "index:foo=bar" --push .
```

您可以指定多个类型，用逗号（,）分隔，以将注解添加到多个镜像组件。以下示例将 `foo=bar` 注解添加到镜像索引、描述符、清单：

```console
$ docker buildx build -t TAG --annotation "index,manifest,manifest-descriptor:foo=bar" --push .
```

您还可以在类型前缀中用方括号（`[os/arch]`）指定平台限定符，以将注解应用于具有匹配平台的清单子集。以下示例仅将 `foo=bar` 注解添加到具有 `linux/amd64` 平台的清单：

```console
$ docker buildx build -t TAG --annotation "manifest[linux/amd64]:foo=bar" --push .
```

平台限定符不支持通配符；您不能指定像 `manifest[linux/*]` 这样的类型前缀，以仅向将 `linux` 作为 OS 平台的清单添加注解。

有关注解的更多信息，请参阅[注解](https://docs.docker.com/build/building/annotations/)。

### 创建证明（--attest） {#attest}

```text
--attest=type=sbom,...
--attest=type=provenance,...
```

创建[镜像证明](/build/metadata/attestations/)。
BuildKit 目前支持：

- `sbom` - 软件物料清单。

  使用 `--attest=type=sbom` 在构建时为镜像生成 SBOM。
  或者，您可以使用 [`--sbom` 简写形式](#sbom)。

  有关更多信息，请参阅[这里](/build/metadata/attestations/sbom)。

- `provenance` - SLSA 来源

  使用 `--attest=type=provenance` 在构建时为镜像生成来源。
  或者，您可以使用 [`--provenance` 简写形式](#provenance)。

  默认情况下，将为构建结果创建最小的来源证明，该证明仅附加到推送到注册表的镜像。

  有关更多信息，请参阅[这里](/build/metadata/attestations/slsa-provenance)。

### 允许额外的特权授权（--allow） {#allow}

```text
--allow=ENTITLEMENT
```

允许额外的特权授权。授权列表：

- `network.host` - 允许使用主机网络执行。
- `security.insecure` - 允许在没有沙盒的情况下执行。请参阅[相关的 Dockerfile 扩展](/reference/dockerfile#run---security)。
- `device` - 允许访问容器设备接口（CDI）设备。
   - `--allow device` - 授予对所有设备的访问权限。
   - `--allow device=kind|name` - 授予对特定设备的访问权限。
   - `--allow device=kind|name,alias=kind|name` - 授予对特定设备的访问权限，并可选择使用别名。
- `buildx.local.delete` - 允许本地输出在目标是当前工作目录或其外部时使用 `mode=delete` 删除过时的目标文件。

要启用 BuildKit 授权，BuildKit 守护进程还需要使用 `--allow-insecure-entitlement` 允许它们（请参阅 [`create --buildkitd-flags`](/reference/cli/docker/buildx/create#buildkitd-flags)）。
`buildx.local.delete` 授权由 Buildx 检查，不会发送到 BuildKit 守护进程。

```console
$ docker buildx create --use --name insecure-builder --buildkitd-flags '--allow-insecure-entitlement security.insecure'
$ docker buildx build --allow security.insecure .
```

### 设置构建时变量（--build-arg） {#build-arg}

您可以在 Dockerfile 中使用 `ENV` 指令来定义变量值。这些值会保留在构建的镜像中。通常，持久性并不是您想要的。用户希望根据构建镜像的主机不同地指定变量。

一个很好的例子是 `http_proxy` 或用于拉取中间文件的源版本。`ARG` 指令让 Dockerfile 作者定义用户可以在构建时使用 `--build-arg` 标志设置的值：

```console
$ docker buildx build --build-arg HTTP_PROXY=http://10.20.30.2:1234 --build-arg FTP_PROXY=http://40.50.60.5:4567 .
```

此标志允许您传递构建时变量，这些变量在 Dockerfile 的 `RUN` 指令中像常规环境变量一样访问。这些值不会像 `ENV` 值那样持久保留在中间或最终镜像中。您必须为每个构建参数添加 `--build-arg`。

使用此标志不会改变构建过程回显 Dockerfile 中 `ARG` 行时看到的输出。

有关使用 `ARG` 和 `ENV` 指令的详细信息，请参阅 [Dockerfile 参考](/reference/dockerfile)。

您还可以使用不带值的 `--build-arg` 标志，在这种情况下，守护进程会将本地环境中的值传播到正在构建的 Docker 容器中：

```console
$ export HTTP_PROXY=http://10.20.30.2:1234
$ docker buildx build --build-arg HTTP_PROXY .
```

此示例类似于 `docker run -e` 的工作方式。有关更多信息，请参阅 [`docker run` 文档](/reference/cli/docker/container/run#env)。

还有一些有用的内置构建参数，例如：

* `BUILDKIT_CONTEXT_KEEP_GIT_DIR=<bool>`：触发 git 上下文以保留 `.git` 目录
* `BUILDKIT_INLINE_CACHE=<bool>`：是否将缓存元数据内联到镜像配置中
* `BUILDKIT_MULTI_PLATFORM=<bool>`：选择加入确定性输出，无论是否有多平台输出

```console
$ docker buildx build --build-arg BUILDKIT_MULTI_PLATFORM=1 .
```

在 [Dockerfile 参考文档](/reference/dockerfile#buildkit-built-in-build-args)中了解有关内置构建参数的更多信息。

### 附加构建上下文（--build-context） {#build-context}

```text
--build-context=name=VALUE
```

使用指定的内容定义附加构建上下文。

在 Dockerfile 中：

- 当使用 `FROM name` 或 `--from=name` 时可以访问上下文
- 当用作 `FROM ... AS name` 时，上下文会覆盖名为 `name` 的阶段
- 当用作 `#syntax=name` 时，上下文会覆盖 `#syntax` 指令

值可以是：

- 本地源目录
- [符合本地 OCI 布局的目录](https://github.com/opencontainers/image-spec/blob/main/image-layout.md)
- 容器镜像
- Git URL
- HTTP URL

#### 使用本地路径 {#local-path}

公开辅助本地源目录：

```console
$ docker buildx build --build-context project=path/to/project/source .
# docker buildx build --build-context project=https://github.com/myuser/project.git .
```

#### 使用容器镜像 {#docker-image}

使用 `docker-image://` 方案。

用固定版本替换 `alpine:latest`：

```console
$ docker buildx build --build-context alpine=docker-image://alpine@sha256:0123456789 .
```

```dockerfile
# syntax=docker/dockerfile:1
FROM alpine
COPY --from=project myfile /
```

#### 使用 OCI 布局目录作为构建上下文 {#source-oci-layout}

使用 `oci-layout:///` 方案。

从符合本地 [OCI 布局的目录](https://github.com/opencontainers/image-spec/blob/main/image-layout.md)获取镜像，通过标签或摘要：

```console
$ docker buildx build --build-context foo=oci-layout:///path/to/local/layout:<tag>
$ docker buildx build --build-context foo=oci-layout:///path/to/local/layout@sha256:<digest>
```

```dockerfile
# syntax=docker/dockerfile:1
FROM alpine
RUN apk add git
COPY --from=foo myfile /

FROM foo
```

OCI 布局目录必须符合 [OCI 布局规范](https://github.com/opencontainers/image-spec/blob/main/image-layout.md)。

### 覆盖配置的构建器实例（--builder） {#builder}

与 [`buildx --builder`](/reference/cli/docker/buildx/#builder) 相同。

### 为构建使用外部缓存源（--cache-from） {#cache-from}

```text
--cache-from=[NAME|type=TYPE[,KEY=VALUE]]
```

为构建使用外部缓存源。支持的类型有：

- [`registry`](/build/cache/backends/registry)
  可以从注册表上的缓存清单或（特殊）镜像配置导入缓存。
- [`local`](/build/cache/backends/local) 可以从先前使用 `--cache-to` 导出的本地文件导入缓存。
- [`gha`](/build/cache/backends/gha)
  可以从您的 GitHub 仓库中先前使用 `--cache-to` 导出的缓存导入缓存。
- [`s3`](/build/cache/backends/s3)
  可以从您的 S3 存储桶中先前使用 `--cache-to` 导出的缓存导入缓存。
- [`azblob`](/build/cache/backends/azblob)
  可以从您的 Azure 存储桶中先前使用 `--cache-to` 导出的缓存导入缓存。

如果未指定类型，则使用带有指定引用的 `registry` 导出器。

```console
$ docker buildx build --cache-from=user/app:cache .
$ docker buildx build --cache-from=user/app .
$ docker buildx build --cache-from=type=registry,ref=user/app .
$ docker buildx build --cache-from=type=local,src=path/to/cache .
$ docker buildx build --cache-from=type=gha .
$ docker buildx build --cache-from=type=s3,region=eu-west-1,bucket=mybucket .
```

> [!NOTE]
> 有关缓存导出器和可用属性的更多信息，可以在[缓存存储后端文档](/build/cache/backends/)中找到

### 将构建缓存导出到外部缓存目标（--cache-to） {#cache-to}

```text
--cache-to=[NAME|type=TYPE[,KEY=VALUE]]
```

将构建缓存导出到外部缓存目标。支持的类型有：

- [`registry`](/build/cache/backends/registry) 将构建缓存导出到注册表中的缓存清单。
- [`local`](/build/cache/backends/local) 将缓存导出到客户端上的本地目录。
- [`inline`](/build/cache/backends/inline) 将缓存元数据写入镜像配置。
- [`gha`](/build/cache/backends/gha) 通过 GitHub Actions Cache 服务 API 导出缓存。
- [`s3`](/build/cache/backends/s3) 将缓存导出到 S3 存储桶。
- [`azblob`](/build/cache/backends/azblob) 将缓存导出到 Azure 存储桶。

```console
$ docker buildx build --cache-to=user/app:cache .
$ docker buildx build --cache-to=type=inline .
$ docker buildx build --cache-to=type=registry,ref=user/app .
$ docker buildx build --cache-to=type=local,dest=path/to/cache .
$ docker buildx build --cache-to=type=gha .
$ docker buildx build --cache-to=type=s3,region=eu-west-1,bucket=mybucket .
```

> [!NOTE]
> 有关缓存导出器和可用属性的更多信息，可以在[缓存存储后端文档](/build/cache/backends/)中找到

### 调用前端方法（--call） {#call}

```text
--call=[build|check|outline|targets]
```

BuildKit 前端可以支持用于构建的替代执行模式，使用前端方法。前端方法是一种更改或扩展构建调用行为的方法，它允许您例如检查、验证或从构建生成替代输出。

`docker buildx build` 的 `--call` 标志允许您指定要执行的前端方法。如果未指定此标志，则默认执行构建并评估[构建检查](/reference/build-checks/)。

对于 Dockerfile，可用的方法有：

| 命令                        | 描述                                                                                                         |
| ------------------------------ | ------------------------------------------------------------------------------------------------------------------- |
| `build`（默认）              | 执行构建并评估当前构建目标的构建检查。                                           |
| `check`                        | 评估整个 Dockerfile 或选定目标的构建检查，而不执行构建。       |
| `outline`                      | 显示可以为目标设置的构建参数及其默认值。                                   |
| `targets`                      | 列出 Dockerfile 中的所有构建目标。                                                                       |
| `subrequests.describe`         | 列出当前前端支持的所有前端方法。                                                   |

请注意，其他前端可能实现这些方法或其他方法。
要查看您正在使用的前端的可用方法列表，请使用 `--call=subrequests.describe`。

```console
$ docker buildx build -q --call=subrequests.describe .

NAME                 VERSION DESCRIPTION
outline              1.0.0   List all parameters current build target supports
targets              1.0.0   List all targets current build supports
subrequests.describe 1.0.0   List available subrequest types
```

#### 描述

[`--call=targets`](#call-targets) 和 [`--call=outline`](#call-outline) 方法包括构建目标和参数的描述（如果可用）。
描述是从 Dockerfile 中的注释生成的。`FROM` 指令之前一行的注释成为构建目标的描述，`ARG` 指令之前的注释成为构建参数的描述。注释必须以阶段或参数的名称开头，例如：

```dockerfile
# syntax=docker/dockerfile:1

# GO_VERSION sets the Go version for the build
ARG GO_VERSION=1.22

# base-builder is the base stage for building the project
FROM golang:${GO_VERSION} AS base-builder
```

当您运行 `docker buildx build --call=outline` 时，输出包括描述，如下所示：

```console
$ docker buildx build -q --call=outline .

TARGET:      base-builder
DESCRIPTION: is the base stage for building the project

BUILD ARG    VALUE   DESCRIPTION
GO_VERSION   1.22    sets the Go version for the build
```

有关如何编写 Dockerfile 文档字符串的更多示例，请查看 [Docker 文档的 Dockerfile](https://github.com/docker/docs/blob/main/Dockerfile)。

#### Call: check（--check） {#check}

`check` 方法在不执行构建的情况下评估构建检查。`--check` 标志是 `--call=check` 的便捷简写形式。在启动构建之前，使用 `check` 方法验证构建配置。

```console
$ docker buildx build -q --check https://github.com/docker/docs.git

WARNING: InvalidBaseImagePlatform
Base image wjdp/htmltest:v0.17.0 was pulled with platform "linux/amd64", expected "linux/arm64" for current build
Dockerfile:43
--------------------
  41 |         "#content/desktop/previous-versions/*.md"
  42 |
  43 | >>> FROM wjdp/htmltest:v${HTMLTEST_VERSION} AS test
  44 |     WORKDIR /test
  45 |     COPY --from=build /out ./public
--------------------
```

在不指定目标的情况下使用 `--check` 会评估整个 Dockerfile。
如果要评估特定目标，请使用 `--target` 标志。

#### Call: outline

`outline` 方法打印指定目标的名称（如果未指定 `--target`，则为默认目标），以及目标使用的构建参数及其默认值（如果已设置）。

以下示例显示默认目标 `release` 及其构建参数：

```console
$ docker buildx build -q --call=outline https://github.com/docker/docs.git

TARGET:      release
DESCRIPTION: is an empty scratch image with only compiled assets

BUILD ARG          VALUE     DESCRIPTION
GO_VERSION         1.22      sets the Go version for the base stage
HUGO_VERSION       0.127.0
HUGO_ENV                     sets the hugo.Environment (production, development, preview)
DOCS_URL                     sets the base URL for the site
PAGEFIND_VERSION   1.1.0
```

这意味着 `release` 目标可使用这些构建参数进行配置：

```console
$ docker buildx build \
  --build-arg GO_VERSION=1.22 \
  --build-arg HUGO_VERSION=0.127.0 \
  --build-arg HUGO_ENV=production \
  --build-arg DOCS_URL=https://example.com \
  --build-arg PAGEFIND_VERSION=1.1.0 \
  --target release https://github.com/docker/docs.git
```

#### Call: targets

`targets` 方法列出 Dockerfile 中的所有构建目标。这些是您可以使用 `--target` 标志构建的阶段。它还指示默认目标，这是您不指定目标时将构建的目标。

```console
$ docker buildx build -q --call=targets https://github.com/docker/docs.git

TARGET            DESCRIPTION
base              is the base stage with build dependencies
node              installs Node.js dependencies
hugo              downloads and extracts the Hugo binary
build-base        is the base stage for building the site
dev               is for local development with Docker Compose
build             creates production builds with Hugo
lint              lints markdown files
test              validates HTML output and checks for broken links
update-modules    downloads and vendors Hugo modules
vendor            is an empty stage with only vendored Hugo modules
build-upstream    builds an upstream project with a replacement module
validate-upstream validates HTML output for upstream builds
unused-media      checks for unused graphics and other media
pagefind          installs the Pagefind runtime
index             generates a Pagefind index
test-go-redirects checks that the /go/ redirects are valid
release (default) is an empty scratch image with only compiled assets
```

### 使用自定义父 cgroup（--cgroup-parent） {#cgroup-parent}

当您使用 `--cgroup-parent` 选项运行 `docker buildx build` 时，守护进程会使用[相应的 `docker run` 标志](/reference/cli/docker/container/run#cgroup-parent)运行构建中使用的容器。

### 指定 Dockerfile（-f，--file） {#file}

```console
$ docker buildx build -f [PATH|URL|-] .
```

指定要使用的 Dockerfile 的位置。
如果未指定，默认情况下使用构建上下文根目录下名为 `Dockerfile` 的文件。

支持的输入格式有：

- [`本地文件路径`](#local-file-path)
- [`远程 URL`](#remote-url)
- [`标准输入`](#standard-input)

#### 本地文件路径

要指定本地 Dockerfile 的路径：

```console
$ docker buildx build -f path/to/Dockerfile .
```

#### 远程 URL

要指定远程 Dockerfile 的 URL：

```console
$ docker buildx build -f https://raw.githubusercontent.com/docker/buildx/refs/tags/v0.29.0/Dockerfile .
```

#### 标准输入

要从标准输入读取 Dockerfile，请使用 `-` 作为参数：

```console
$ cat Dockerfile | docker buildx build -f - .
```

### 将单平台构建结果加载到 `docker images`（--load） {#load}

[`--output=type=docker`](#docker) 的简写形式。将自动将单平台构建结果加载到 `docker images`。

### 将构建结果元数据写入文件（--metadata-file） {#metadata-file}

要输出构建元数据（例如镜像摘要），请传递 `--metadata-file` 标志。
元数据将作为 JSON 对象写入指定的文件。指定文件的目录必须已存在且可写。

```console
$ docker buildx build --load --metadata-file metadata.json .
$ cat metadata.json
```

```json
{
  "buildx.build.provenance": {},
  "buildx.build.ref": "mybuilder/mybuilder0/0fjb6ubs52xx3vygf6fgdl611",
  "buildx.build.warnings": {},
  "containerimage.config.digest": "sha256:2937f66a9722f7f4a2df583de2f8cb97fc9196059a410e7f00072fc918930e66",
  "containerimage.descriptor": {
    "annotations": {
      "config.digest": "sha256:2937f66a9722f7f4a2df583de2f8cb97fc9196059a410e7f00072fc918930e66",
      "org.opencontainers.image.created": "2022-02-08T21:28:03Z"
    },
    "digest": "sha256:19ffeab6f8bc9293ac2c3fdf94ebe28396254c993aea0b5a542cfb02e0883fa3",
    "mediaType": "application/vnd.oci.image.manifest.v1+json",
    "size": 506
  },
  "containerimage.digest": "sha256:19ffeab6f8bc9293ac2c3fdf94ebe28396254c993aea0b5a542cfb02e0883fa3"
}
```

> [!NOTE]
> 构建记录[来源](/build/metadata/attestations/slsa-provenance#provenance-attestation-example)
> （`buildx.build.provenance`）默认包含最小来源。设置 `BUILDX_METADATA_PROVENANCE` 环境变量以自定义此行为：
>
> - `min` 设置最小来源（默认）。
> - `max` 设置完整来源。
> - `disabled`、`false` 或 `0` 不设置任何来源。

> [!NOTE]
> 构建警告（`buildx.build.warnings`）默认不包含。将 `BUILDX_METADATA_WARNINGS` 环境变量设置为 `1` 或 `true` 以包含它们。

### 为构建期间的 RUN 指令设置网络模式（--network） {#network}

网络模式的可用选项有：

- `default`（默认）：在默认网络中运行。
- `none`：在没有网络访问的情况下运行。
- `host`：在主机的网络环境中运行。

在 [Dockerfile 参考](/reference/dockerfile#run---network)中查找更多详细信息。

### 忽略特定阶段的构建缓存（--no-cache-filter） {#no-cache-filter}

`--no-cache-filter` 允许您指定多阶段 Dockerfile 的一个或多个阶段，这些阶段应忽略构建缓存。要指定多个阶段，请使用逗号分隔的语法：

```console
$ docker buildx build --no-cache-filter stage1,stage2,stage3 .
```

例如，以下 Dockerfile 包含四个阶段：

- `base`
- `install`
- `test`
- `release`

```dockerfile
# syntax=docker/dockerfile:1

FROM oven/bun:1 AS base
WORKDIR /app

FROM base AS install
WORKDIR /temp/dev
RUN --mount=type=bind,source=package.json,target=package.json \
    --mount=type=bind,source=bun.lockb,target=bun.lockb \
    bun install --frozen-lockfile

FROM base AS test
COPY --from=install /temp/dev/node_modules node_modules
COPY . .
RUN bun test

FROM base AS release
ENV NODE_ENV=production
COPY --from=install /temp/dev/node_modules node_modules
COPY . .
ENTRYPOINT ["bun", "run", "index.js"]
```

要忽略 `install` 阶段的缓存：

```console
$ docker buildx build --no-cache-filter install .
```

要忽略 `install` 和 `release` 阶段的缓存：

```console
$ docker buildx build --no-cache-filter install,release .
```

`--no-cache-filter` 标志的参数必须是阶段的名称。

### 为构建结果设置导出操作（-o，--output） {#output}

```text
-o, --output=[PATH,-,type=TYPE[,KEY=VALUE]
```

为构建结果设置导出操作。在使用 `docker` [构建驱动](/build/builders/drivers/)时，默认输出是将容器镜像导出到本地镜像存储。`--output` 标志使此步骤可配置，允许将结果直接导出到客户端的文件系统、OCI 镜像 tarball、注册表等。

具有 `docker` 驱动的 Buildx 仅支持本地、tarball 和镜像[导出器](/build/exporters/)。`docker-container` 驱动支持所有导出器。

如果您仅将文件路径指定为 `--output` 的参数，Buildx 将使用本地导出器。如果值为 `-`，Buildx 将使用 `tar` 导出器并将输出写入 stdout。

```console
$ docker buildx build -o . .
$ docker buildx build -o outdir .
$ docker buildx build -o - . > out.tar
$ docker buildx build -o type=docker .
$ docker buildx build -o type=docker,dest=- . > myimage.tar
$ docker buildx build -t tonistiigi/foo -o type=registry
```

您可以通过重复该标志来导出多个输出。

支持的导出类型有：

- [`local`](#local)
- [`tar`](#tar)
- [`oci`](#oci)
- [`docker`](#docker)
- [`image`](#image)
- [`registry`](#registry)

#### `local`

`local` 导出类型将所有结果文件写入客户端上的目录。新文件将由当前用户拥有。在多平台构建中，所有结果将按其平台放入子目录中。

属性键：

- `dest` - 将写入文件的目标目录
- `mode` - 写入模式，可以是 `copy` 或 `delete`。默认值为 `copy`。
  `delete` 在导出构建结果后从目标中删除过时的文件。当 `dest` 解析为当前工作目录的子目录时，可以在不使用 `--allow` 的情况下使用它。如果 `dest` 是当前工作目录或解析到其外部，请传递 `--allow=buildx.local.delete`。

有关更多信息，请参阅[本地和 tar 导出器](/build/exporters/local-tar)。

#### `tar`

`tar` 导出类型将所有结果文件作为单个 tarball 写入客户端。
在多平台构建中，所有结果将按其平台放入子目录中。

属性键：

- `dest` - 将写入 tarball 的目标路径。"-" 写入 stdout。

有关更多信息，请参阅[本地和 tar 导出器](/build/exporters/local-tar)。

#### `oci`

`oci` 导出类型将结果镜像或清单列表作为 [OCI 镜像布局](https://github.com/opencontainers/image-spec/blob/v1.0.1/image-layout.md) tarball 写入客户端。

属性键：

- `dest` - 将写入 tarball 的目标路径。"-" 写入 stdout。

有关更多信息，请参阅 [OCI 和 Docker 导出器](/build/exporters/oci-docker)。

#### `docker`

`docker` 导出类型将单平台结果镜像作为 [Docker 镜像规范](https://github.com/docker/docker/blob/v20.10.2/image/spec/v1.2.md) tarball 写入客户端。此导出器创建的 tarball 也兼容 OCI。

Docker Engine 中的默认镜像存储不支持加载多平台镜像。您可以启用 containerd 镜像存储，或者将多平台镜像直接推送到注册表，请参阅 [`registry`](#registry)。

属性键：

- `dest` - 将写入 tarball 的目标路径。如果未指定，tar 将自动加载到本地镜像存储。
- `context` - 要导入结果的 Docker 上下文的名称

有关更多信息，请参阅 [OCI 和 Docker 导出器](/build/exporters/oci-docker)。

#### `image`

`image` 导出器将构建结果写入为镜像或清单列表。使用 `docker` 驱动时，镜像将显示在 `docker images` 中。可选地，可以通过指定属性自动将镜像推送到注册表。

属性键：

- `name` - 新镜像的名称（引用）。
- `push` - 布尔值，自动推送镜像。

有关更多信息，请参阅[镜像和注册表导出器](/build/exporters/image-registry)。

#### `registry`

`registry` 导出器是 `type=image,push=true` 的简写形式。

有关更多信息，请参阅[镜像和注册表导出器](/build/exporters/image-registry)。

### 为构建设置目标平台（--platform） {#platform}

```text
--platform=value[,value]
```

为构建设置目标平台。Dockerfile 中所有没有自己的 `--platform` 标志的 `FROM` 命令都会为此平台拉取基础镜像，此值也将是生成镜像的平台。

默认值是运行构建的 BuildKit 守护进程的平台。
该值采用 `os/arch` 或 `os/arch/variant` 的形式。例如，`linux/amd64` 或 `linux/arm/v7`。此外，`--platform` 标志还支持一个特殊的 `local` 值，它告诉 BuildKit 使用调用构建的 BuildKit 客户端的平台。

在使用 buildx 的 `docker-container` 驱动时，此标志可以接受多个以逗号分隔的值作为输入。对于多个值，将为所有指定的平台构建结果，并将它们连接到单个清单列表中。

如果 `Dockerfile` 需要调用 `RUN` 命令，构建器需要对指定平台的运行时支持。在干净的设置中，您只能为系统架构执行 `RUN` 命令。
如果您的内核支持次要架构的 [`binfmt_misc`](https://en.wikipedia.org/wiki/Binfmt_misc) 启动器，buildx 将自动获取它们。
Docker Desktop 版本附带自动配置的 `arm64` 和 `arm` 架构的 `binfmt_misc`。您可以通过运行 `docker buildx inspect --bootstrap` 查看当前构建器实例支持的运行时平台。

在 `Dockerfile` 中，您可以通过 `TARGETPLATFORM` 构建参数访问当前平台值。有关自动平台参数变体的完整描述，请参阅 [Dockerfile 参考](/reference/dockerfile#automatic-platform-args-in-the-global-scope)。

您可以在 [containerd 源代码](https://github.com/containerd/containerd/blob/v1.4.3/platforms/platforms.go#L63)中找到平台说明符的格式定义。

```console
$ docker buildx build --platform=linux/arm64 .
$ docker buildx build --platform=linux/amd64,linux/arm64,linux/arm/v7 .
$ docker buildx build --platform=darwin .
```

### 设置进度输出类型（--progress） {#progress}

```text
--progress=VALUE
```

设置进度输出类型。支持的值有：
- `auto`（默认）：如果客户端是 TTY，则使用 `tty` 模式，否则使用 `plain`
- `tty`：具有颜色和重绘的输出的交互式流
- `plain`：以纯文本格式打印原始构建进度
- `quiet`：抑制构建输出并在成功时打印镜像 ID（与 `--quiet` 相同）
- `rawjson`：将原始构建进度打印为 JSON 行

> [!NOTE]
> 您还可以使用 `BUILDKIT_PROGRESS` 环境变量设置其值。

以下示例在构建期间使用 `plain` 输出：

```console
$ docker buildx build --load --progress=plain .

#1 [internal] load build definition from Dockerfile
#1 transferring dockerfile: 227B 0.0s done
#1 DONE 0.1s

#2 [internal] load .dockerignore
#2 transferring context: 129B 0.0s done
#2 DONE 0.0s
...
```

> [!NOTE]
> 还请查看 [`BUILDKIT_COLORS`](/build/building/variables#buildkit_colors) 环境变量以修改终端输出的颜色。

`rawjson` 输出将 BuildKit 的解决状态事件编组为 JSON 行。
此模式旨在由外部程序读取。

### 创建来源证明（--provenance） {#provenance}

[`--attest=type=provenance`](#attest) 的简写形式，用于为构建结果配置来源证明。例如，`--provenance=mode=max` 可用作 `--attest=type=provenance,mode=max` 的缩写。

此外，`--provenance` 可以与布尔值一起使用以启用或禁用来源证明。例如，`--provenance=false` 禁用所有来源证明，而 `--provenance=true` 启用所有来源证明。

默认情况下，将为构建结果创建最小的来源证明。请注意，Docker Engine 中的默认镜像存储不支持证明。如果您使用默认镜像存储，来源证明仅持久保存直接推送到注册表的镜像。或者，您可以切换到使用 containerd 镜像存储。

有关来源证明的更多信息，请参阅[这里](/build/metadata/attestations/slsa-provenance)。

### 将构建结果推送到注册表（--push） {#push}

[`--output=type=registry`](#registry) 的简写形式。将自动将构建结果推送到注册表。

### 创建 SBOM 证明（--sbom） {#sbom}

[`--attest=type=sbom`](#attest) 的简写形式，用于为构建结果配置 SBOM 证明。例如，`--sbom=generator=<user>/<generator-image>` 可用作 `--attest=type=sbom,generator=<user>/<generator-image>` 的缩写。

此外，`--sbom` 可以与布尔值一起使用以启用或禁用 SBOM 证明。例如，`--sbom=false` 禁用所有 SBOM 证明。

请注意，Docker Engine 中的默认镜像存储不支持证明。如果您使用默认镜像存储，来源证明仅持久保存直接推送到注册表的镜像。或者，您可以切换到使用 containerd 镜像存储。

有关更多信息，请参阅[这里](/build/metadata/attestations/sbom)。

### 向构建公开密钥（--secret） {#secret}

```text
--secret=[type=TYPE[,KEY=VALUE]
```

向构建公开密钥（身份验证凭据、令牌）。
可以使用 [Dockerfile](/reference/dockerfile#run---mounttypesecret) 中的 `RUN --mount=type=secret` 挂载将密钥挂载到构建中。
有关如何使用构建密钥的更多信息，请参阅[构建密钥](/build/building/secrets)。

支持的类型有：

- [`type=file`](#typefile)
- [`type=env`](#typeenv)

如果未设置，Buildx 会尝试自动检测 `type`。如果设置了与 `id` 相同键的环境变量，则 Buildx 使用 `type=env`，变量值成为密钥。如果未设置此类环境变量，并且未设置 `type`，则 Buildx 回退到 `type=file`。

#### `type=file`

从文件获取构建密钥。

##### `type=file` 概要

```console
$ docker buildx build --secret [type=file,]id=<ID>[,src=<FILEPATH>] .
```

##### `type=file` 属性

| 键             | 描述                                                                                           | 默认值                    |
| --------------- | ----------------------------------------------------------------------------------------------------- | -------------------------- |
| `id`            | 密钥的 ID。                                                                                     | N/A（此键是必需的） |
| `src`、`source` | 包含密钥值的文件的文件路径（相对于当前工作目录的绝对路径或相对路径）。 | 如果未设置，则为 `id`。             |

###### `type=file` 用法

在以下示例中，自动检测到 `type=file`，因为没有设置与 `aws`（ID）匹配的环境变量。

```console
$ docker buildx build --secret id=aws,src=$HOME/.aws/credentials .
```

```dockerfile
# syntax=docker/dockerfile:1
FROM python:3
RUN pip install awscli
RUN --mount=type=secret,id=aws,target=/root/.aws/credentials \
  aws s3 cp s3://... ...
```

#### `type=env`

从环境变量获取构建密钥。

##### `type=env` 概要

```console
$ docker buildx build --secret [type=env,]id=<ID>[,env=<VARIABLE>] .
```

##### `type=env` 属性

| 键                    | 描述                                     | 默认值                    |
| ---------------------- | ----------------------------------------------- | -------------------------- |
| `id`                   | 密钥的 ID。                               | N/A（此键是必需的） |
| `env`、`src`、`source` | 从中获取密钥的环境变量。 | 如果未设置，则为 `id`。             |

##### `type=env` 用法

在以下示例中，自动检测到 `type=env`，因为设置了与 `id` 匹配的环境变量。

```console
$ SECRET_TOKEN=token docker buildx build --secret id=SECRET_TOKEN .
```

```dockerfile
# syntax=docker/dockerfile:1
FROM node:alpine
RUN --mount=type=bind,target=. \
  --mount=type=secret,id=SECRET_TOKEN,env=SECRET_TOKEN \
  yarn run test
```

在以下示例中，构建参数 `SECRET_TOKEN` 设置为包含环境变量 `API_KEY` 的值。

```console
$ API_KEY=token docker buildx build --secret id=SECRET_TOKEN,env=API_KEY .
```

您还可以使用 `src` 或 `source` 指定环境变量的名称：

```console
$ API_KEY=token docker buildx build --secret type=env,id=SECRET_TOKEN,src=API_KEY .
```

> [!NOTE]
> 使用 `src` 或 `source` 指定环境变量名称时，您必须明确设置 `type=env`，否则 Buildx 会假设密钥为 `type=file`，并查找名为 `src` 或 `source` 的文件（在本例中，是相对于执行 `docker buildx build` 命令的位置名为 `API_KEY` 的文件）。

### 构建容器的共享内存大小（--shm-size） {#shm-size}

在使用 `RUN` 指令时，设置为构建容器分配的共享内存大小。

格式为 `<number><unit>`。`number` 必须大于 `0`。单位是可选的，可以是 `b`（字节）、`k`（千字节）、`m`（兆字节）或 `g`（千兆字节）。如果省略单位，系统使用字节。

> [!NOTE]
> 在大多数情况下，建议让构建器自动确定适当的配置。仅当复杂构建场景需要特定的性能调优时才应考虑手动调整。

### 向构建公开 SSH 代理套接字或密钥（--ssh） {#ssh}

```text
--ssh=default|<id>[=<socket>|<key>[,<key>]]
```

当 Dockerfile 中的某些命令需要特定的 SSH 身份验证时（例如，克隆私有仓库），这会很有用。

`--ssh` 向构建公开 SSH 代理套接字或密钥，并可与 [`RUN --mount=type=ssh` 挂载](/reference/dockerfile#run---mounttypessh)一起使用。

使用 SSH 代理套接字访问 Gitlab 的示例：

```dockerfile
# syntax=docker/dockerfile:1
FROM alpine
RUN apk add --no-cache openssh-client
RUN mkdir -p -m 0700 ~/.ssh && ssh-keyscan gitlab.com >> ~/.ssh/known_hosts
RUN --mount=type=ssh ssh -q -T git@gitlab.com 2>&1 | tee /hello
# "Welcome to GitLab, @GITLAB_USERNAME_ASSOCIATED_WITH_SSHKEY" should be printed here
# with the type of build progress is defined as `plain`.
```

```console
$ eval $(ssh-agent)
$ ssh-add ~/.ssh/id_rsa
(Input your passphrase here)
$ docker buildx build --ssh default=$SSH_AUTH_SOCK .
```

### 标记镜像（-t，--tag） {#tag}

```console
$ docker buildx build -t docker/apache:2.0 .
```

此示例以与前一个示例相同的方式构建，但随后标记生成的镜像。仓库名称将是 `docker/apache`，标签为 `2.0`。

[阅读有关有效标签的更多信息](/reference/cli/docker/image/tag)。

您可以将多个标签应用于镜像。例如，您可以将 `latest` 标签应用于新构建的镜像，并添加另一个引用特定版本的标签。

例如，要将镜像同时标记为 `docker/fedora-jboss:latest` 和 `docker/fedora-jboss:v2.1`，请使用以下命令：

```console
$ docker buildx build -t docker/fedora-jboss:latest -t docker/fedora-jboss:v2.1 .
```

### 指定目标构建阶段（--target） {#target}

在构建具有多个构建阶段的 Dockerfile 时，使用 `--target` 选项按名称指定一个中间构建阶段作为生成镜像的最终阶段。构建器会跳过目标阶段之后的命令。

```dockerfile
FROM debian AS build-env
# ...

FROM alpine AS production-env
# ...
```

```console
$ docker buildx build -t mybuildimage --target build-env .
```

### 设置 ulimits（--ulimit） {#ulimit}

`--ulimit` 在使用 `RUN` 指令时覆盖构建容器的默认 ulimits，并使用软限制和硬限制指定，例如：
`<type>=<soft limit>[:<hard limit>]`，例如：

```console
$ docker buildx build --ulimit nofile=1024:1024 .
```

> [!NOTE]
> 如果您不提供 `hard limit`，则两个值都使用 `soft limit`。如果未设置 `ulimits`，它们会继承在守护进程上设置的默认 `ulimits`。

> [!NOTE]
> 在大多数情况下，建议让构建器自动确定适当的配置。仅当复杂构建场景需要特定的性能调优时才应考虑手动调整。

### 为构建容器设置 CPU 和内存限制（--resource） {#resource}

`--resource` 标志限制在构建期间运行 `RUN` 指令的容器可用的资源。它是可重复的，并采用 `key=value` 对，其中 `key` 是以下之一：

| 键           | 描述                                                                  |
|:--------------|:-----------------------------------------------------------------------------|
| `memory`      | 内存限制（格式：`<number><unit>`，例如 `512m`、`2g`）。                  |
| `memory-swap` | 总内存加交换限制。设置为 `-1` 以允许无限交换。           |
| `cpu-shares`  | CPU 份额（相对权重）。                                                |
| `cpu-period`  | CPU CFS（完全公平调度器）周期的长度，以微秒为单位。     |
| `cpu-quota`   | 在每个 `cpu-period` 内的 CPU CFS 配额，以微秒为单位。                    |
| `cpuset-cpus` | 允许执行的 CPU（`0-3`、`0,1`）。                             |
| `cpuset-mems` | 允许执行的内存节点（MEM）（`0-3`、`0,1`）。              |

```console
$ docker buildx build --resource memory=2g --resource cpu-quota=50000 --resource cpu-period=100000 .
```

这些映射到传统 `docker build` API 的 cgroup 资源限制，仅适用于单个构建步骤。它们不影响构建缓存键。

> [!NOTE]
> 这些限制需要支持每步资源限制（`exec.meta.linux.resources` 功能）的 BuildKit 守护进程，并且仅在 Linux 上生效。

> [!NOTE]
> 由于 BuildKit 可以并行运行构建步骤，因此这些限制独立应用于每个步骤，而不是整个构建。当以不同的限制请求相同的步骤时，使用最宽松的限制。

> [!NOTE]
> 在大多数情况下，建议让构建器自动确定适当的配置。仅当复杂构建场景需要特定的性能调优时才应考虑手动调整。
