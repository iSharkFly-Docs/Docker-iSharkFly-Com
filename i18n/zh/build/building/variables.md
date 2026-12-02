---
title: 构建变量
description: 使用构建参数和环境变量配置构建
---

# 构建变量

在 Docker Build 中，构建参数 (`ARG`) 和环境变量 (`ENV`) 都可以作为将信息传递到构建过程的手段。您可以使用它们参数化构建，从而实现更灵活和可配置的构建。

> [!WARNING]
>
> 构建参数和环境变量不适合将密钥传递给构建，因为它们会暴露在最终镜像中。相反，请使用密钥挂载或 SSH 挂载，它们可以安全地将密钥暴露给构建。
>
> 有关更多信息，请参阅[构建密钥](/build/building/secrets)。

## 相似性和差异性

构建参数和环境变量是相似的。它们都在 Dockerfile 中声明，并且可以使用 `docker build` 命令的标志进行设置。两者都可以用于参数化构建。但它们各自有不同的用途。

### 构建参数

构建参数是 Dockerfile 本身的变量。使用它们来参数化 Dockerfile 指令的值。例如，您可以使用构建参数指定要安装的依赖项的版本。

构建参数除非在指令中使用，否则对构建没有影响。它们在从镜像实例化的容器中不可访问或不存在，除非从 Dockerfile 显式传递到镜像文件系统或配置中。它们可能以镜像元数据的形式保留，作为来源证明和镜像历史记录，这就是为什么它们不适合保存密钥。

它们使 Dockerfile 更灵活，更易于维护。

有关如何使用构建参数的示例，请参阅 [`ARG` 使用示例](#arg-usage-example)。

### 环境变量

环境变量被传递到构建执行环境，并在从镜像实例化的容器中持续存在。

环境变量主要用于：

- 配置构建的执行环境
- 为容器设置默认环境变量

如果设置了环境变量，它们可以直接影响构建的执行以及应用程序的行为或配置。

您无法在构建时覆盖或设置环境变量。环境变量的值必须在 Dockerfile 中声明。您可以结合环境变量和构建参数，以允许在构建时配置环境变量。

有关如何使用环境变量配置构建的示例，请参阅 [`ENV` 使用示例](#env-usage-example)。

## `ARG` 使用示例

构建参数通常用于指定组件的版本，例如用于构建的镜像变体或包版本。

将版本指定为构建参数使您可以使用不同的版本进行构建，而无需手动更新 Dockerfile。它还使维护 Dockerfile 更容易，因为它允许您在文件顶部声明版本。

构建参数也可以是在多个位置重用值的一种方式。例如，如果您在构建中使用多种 `alpine` 变体，您可以确保在所有地方使用相同版本的 `alpine`：

- `golang:1.22-alpine${ALPINE_VERSION}`
- `python:3.12-alpine${ALPINE_VERSION}`
- `nginx:1-alpine${ALPINE_VERSION}`

以下示例使用构建参数定义 `node` 和 `alpine` 的版本。

```dockerfile
# syntax=docker/dockerfile:1

ARG NODE_VERSION="24"
ARG ALPINE_VERSION="3.23"

FROM node:${NODE_VERSION}-alpine${ALPINE_VERSION} AS base
WORKDIR /src

FROM base AS build
COPY package*.json ./
RUN npm ci
RUN npm run build

FROM base AS production
COPY package*.json ./
RUN npm ci --omit=dev && npm cache clean --force
COPY --from=build /src/dist/ .
CMD ["node", "app.js"]
```

在这种情况下，构建参数有默认值。在调用构建时指定它们的值是可选的。要覆盖默认值，您可以使用 `--build-arg` CLI 标志：

```console
$ docker build --build-arg NODE_VERSION=current .
```

有关如何使用构建参数的更多信息，请参阅：

- [`ARG` Dockerfile 参考](/reference/dockerfile#arg)
- [`docker build --build-arg` 参考](/reference/cli/docker/buildx/build#build-arg)

## `ENV` 使用示例

使用 `ENV` 声明环境变量使该变量可用于构建阶段中的所有后续指令。以下示例显示了在使用 `npm` 安装 JavaScript 依赖项之前将 `NODE_ENV` 设置为 `production` 的示例。设置该变量使 `npm` 省略仅本地开发所需的包。

```dockerfile
# syntax=docker/dockerfile:1

FROM node:20
WORKDIR /app
COPY package*.json ./
ENV NODE_ENV=production
RUN npm ci && npm cache clean --force
COPY . .
CMD ["node", "app.js"]
```

默认情况下，环境变量在构建时不可配置。如果您想在构建时更改 `ENV` 的值，可以结合环境变量和构建参数：

```dockerfile
# syntax=docker/dockerfile:1

FROM node:20
ARG NODE_ENV=production
ENV NODE_ENV=$NODE_ENV
WORKDIR /app
COPY package*.json ./
RUN npm ci && npm cache clean --force
COPY . .
CMD ["node", "app.js"]
```

使用此 Dockerfile，您可以使用 `--build-arg` 覆盖 `NODE_ENV` 的默认值：

```console
$ docker build --build-arg NODE_ENV=development .
```

请注意，由于您设置的环境变量在容器中持续存在，使用它们可能会导致应用程序运行时出现意外的副作用。

有关如何在构建中使用环境变量的更多信息，请参阅：

- [`ENV` Dockerfile 参考](/reference/dockerfile#env)

## 作用域

在 Dockerfile 的全局作用域中声明的构建参数不会自动继承到构建阶段中。它们只能在全局作用域中访问。

```dockerfile
# syntax=docker/dockerfile:1

# 以下构建参数在全局作用域中声明：
ARG NAME="joe"

FROM alpine
# 以下指令无法访问 $NAME 构建参数
# 因为参数在全局作用域中定义，而不是为此阶段定义。
RUN echo "hello ${NAME}!"
```

此示例中的 `echo` 命令求值为 `hello !`，因为 `NAME` 构建参数的值超出范围。要将全局构建参数继承到阶段中，您必须使用它们：

```dockerfile
# syntax=docker/dockerfile:1

# 在全局作用域中声明构建参数
ARG NAME="joe"

FROM alpine
# 在构建阶段中使用构建参数
ARG NAME
RUN echo $NAME
```

一旦在阶段中声明或使用构建参数，它就会自动由子阶段继承。

```dockerfile
# syntax=docker/dockerfile:1
FROM alpine AS base
# 在构建阶段中声明构建参数
ARG NAME="joe"

# 基于 "base" 创建新阶段
FROM base AS build
# NAME 构建参数在这里可用
# 因为它在父阶段中声明
RUN echo "hello $NAME!"
```

以下图表进一步说明了多阶段构建的构建参数和环境变量继承如何工作。

![ARG 和 ENV 作用域图：全局构建参数必须在构建阶段中重新声明；子阶段继承其父级的参数和环境变量。](/assets/build/images/build-variables.svg)

## 预定义的构建参数

本节描述默认情况下可用于所有构建的预定义构建参数。

### 多平台构建参数

多平台构建参数描述构建的构建平台和目标平台。

构建平台是运行构建器（BuildKit 守护进程）的主机系统的操作系统、架构和平台变体。

- `BUILDPLATFORM`
- `BUILDOS`
- `BUILDARCH`
- `BUILDVARIANT`

目标平台参数为使用 `docker build` 命令的 `--platform` 标志指定的构建目标平台保存相同的值。

- `TARGETPLATFORM`
- `TARGETOS`
- `TARGETARCH`
- `TARGETVARIANT`

这些参数对于在多平台构建中进行交叉编译很有用。它们在 Dockerfile 的全局作用域中可用，但不会自动由构建阶段继承。要在阶段内使用它们，您必须声明它们：

```dockerfile
# syntax=docker/dockerfile:1

# 预定义的构建参数在全局作用域中可用
FROM --platform=$BUILDPLATFORM golang
# 要将它们继承到阶段，请使用 ARG 声明它们
ARG TARGETOS
RUN GOOS=$TARGETOS go build -o ./exe .
```

有关多平台构建参数的更多信息，请参阅[多平台参数](/reference/dockerfile#automatic-platform-args-in-the-global-scope)

### 代理参数

代理构建参数允许您指定用于构建的代理。您不需要在 Dockerfile 中声明或引用这些参数。使用 `--build-arg` 指定代理足以使构建使用代理。

默认情况下，代理参数会自动从构建缓存和 `docker history` 的输出中排除。如果您在 Dockerfile 中引用参数，代理配置最终会出现在构建缓存中。

构建器遵循以下代理构建参数。变量不区分大小写。

- `HTTP_PROXY`
- `HTTPS_PROXY`
- `FTP_PROXY`
- `NO_PROXY`
- `ALL_PROXY`

要为构建配置代理：

```console
$ docker build --build-arg HTTP_PROXY=https://my-proxy.example.com .
```

有关代理构建参数的更多信息，请参阅[代理参数](/reference/dockerfile#predefined-args)。

## 构建工具配置变量

以下环境变量启用、禁用或更改 Buildx 和 BuildKit 的行为。请注意，这些变量不用于配置构建容器；它们在构建内不可用，并且与 `ENV` 指令无关。它们用于配置 Buildx 客户端或 BuildKit 守护进程。

| 变量                                                                    | 类型              | 描述                                                     |
|-------------------------------------------------------------------------|-------------------|----------------------------------------------------------|
| [BUILDKIT_COLORS](#buildkit_colors)                                     | String            | 配置终端输出的文本颜色。                                 |
| [BUILDKIT_HOST](#buildkit_host)                                         | String            | 指定用于远程构建器的主机。                               |
| [BUILDKIT_PROGRESS](#buildkit_progress)                                 | String            | 配置进度输出的类型。                                     |
| [BUILDKIT_TTY_LOG_LINES](#buildkit_tty_log_lines)                       | String            | TTY 模式下活动步骤的日志行数。                           |
| [BUILDX_BAKE_DISABLE_VARS_ENV_LOOKUP](#buildx_bake_disable_vars_env_lookup) | Boolean       | 禁用 Bake 定义中的环境查找。                             |
| [BUILDX_BAKE_FILE](#buildx_bake_file)                                   | String            | 指定 `docker buildx bake` 的构建定义文件。               |
| [BUILDX_BAKE_FILE_RELATIVE_PATHS](#buildx_bake_file_relative_paths)     | Boolean           | 从其定义文件解析本地构建上下文。                         |
| [BUILDX_BAKE_FILE_SEPARATOR](#buildx_bake_file_separator)               | String            | 指定 `BUILDX_BAKE_FILE` 的文件路径分隔符。               |
| [BUILDX_BAKE_GIT_ADVICE](#buildx_bake_git_advice)                       | Boolean           | 获取远程 Bake 定义时显示 Git 建议。                      |
| [BUILDX_BAKE_GIT_AUTH_HEADER](#buildx_bake_git_auth_header)             | String            | 远程 Bake 文件的 HTTP 认证方案。                         |
| [BUILDX_BAKE_GIT_AUTH_TOKEN](#buildx_bake_git_auth_token)               | String            | 远程 Bake 文件的 HTTP 认证令牌。                         |
| [BUILDX_BAKE_GIT_SSH](#buildx_bake_git_ssh)                             | String            | 远程 Bake 文件的 SSH 认证。                              |
| [BUILDX_BUILDER](#buildx_builder)                                       | String            | 指定要使用的构建器实例。                                 |
| [BUILDX_CONFIG](#buildx_config)                                         | String            | 指定配置、状态和日志的位置。                             |
| [BUILDX_CPU_PROFILE](#buildx_cpu_profile)                               | String            | 在指定位置生成 `pprof` CPU 配置文件。                    |
| [BUILDX_EXPERIMENTAL](#buildx_experimental)                             | Boolean           | 启用实验性功能。                                         |
| [BUILDX_GIT_CHECK_DIRTY](#buildx_git_check_dirty)                       | Boolean           | 启用脏 Git 检出检测。                                    |
| [BUILDX_GIT_INFO](#buildx_git_info)                                     | Boolean           | 删除来源证明中的 Git 信息。                              |
| [BUILDX_GIT_LABELS](#buildx_git_labels)                                 | String \| Boolean | 向镜像添加 Git 来源标签。                                |
| [BUILDX_MEM_PROFILE](#buildx_mem_profile)                               | String            | 在指定位置生成 `pprof` 内存配置文件。                    |
| [BUILDX_METADATA_PROVENANCE](#buildx_metadata_provenance)               | String \| Boolean | 自定义元数据文件中包含的来源信息。                       |
| [BUILDX_METADATA_WARNINGS](#buildx_metadata_warnings)                   | String            | 在元数据文件中包含构建警告。                             |
| [BUILDX_NO_DEFAULT_ATTESTATIONS](#buildx_no_default_attestations)       | Boolean           | 关闭默认来源证明。                                       |
| [BUILDX_NO_DEFAULT_OCI_ARTIFACT](#buildx_no_default_oci_artifact)       | Boolean           | 默认关闭证明的 OCI 工件存储。                            |
| [BUILDX_NO_DEFAULT_LOAD](#buildx_no_default_load)                       | Boolean           | 默认关闭将镜像加载到镜像存储。                           |
| [BUILDX_SEND_GIT_QUERY_AS_INPUT](#buildx_send_git_query_as_input)       | Boolean           | 在 Buildx 中解析 Git URL 查询以实现前端兼容性。          |
| [EXPERIMENTAL_BUILDKIT_SOURCE_POLICY](#experimental_buildkit_source_policy) | String        | 指定 BuildKit 源策略文件。                               |

BuildKit 还支持一些额外的配置参数。请参阅 [BuildKit 内置构建参数](/reference/dockerfile#buildkit-built-in-build-args)。

您可以以不同的方式表示环境变量的布尔值。例如，`true`、`1` 和 `T` 都求值为 true。求值是使用 Go 标准库中的 `strconv.ParseBool` 函数完成的。有关详细信息，请参阅[参考文档](https://pkg.go.dev/strconv#ParseBool)。

<!-- vale Docker.HeadingSentenceCase = NO -->

### BUILDKIT_COLORS

更改终端输出的颜色。将 `BUILDKIT_COLORS` 设置为以下格式的 CSV 字符串：

```console
$ export BUILDKIT_COLORS="run=123,20,245:error=yellow:cancel=blue:warning=white"
```

颜色值可以是任何有效的 RGB 十六进制代码，或 [BuildKit 预定义颜色](https://github.com/moby/buildkit/blob/master/util/progress/progressui/colors.go)之一。

将 `NO_COLOR` 设置为任何值都会关闭彩色输出，如 [no-color.org](https://no-color.org/) 所建议。

### BUILDKIT_HOST

> **需要：** Docker Buildx [0.9.0](https://github.com/docker/buildx/releases/tag/v0.9.0) 及更高版本

您使用 `BUILDKIT_HOST` 指定要用作远程构建器的 BuildKit 守护进程的地址。这与将地址指定为 `docker buildx create` 的位置参数相同。

用法：

```console
$ export BUILDKIT_HOST=tcp://localhost:1234
$ docker buildx create --name=remote --driver=remote
```

如果您同时指定 `BUILDKIT_HOST` 环境变量和位置参数，则参数优先。

### BUILDKIT_PROGRESS

设置 BuildKit 进度输出的类型。有效值为：

- `auto`（默认）：在交互式终端中自动使用 `tty`，否则使用 `plain`
- `plain`：以简单文本格式按顺序显示构建步骤
- `tty`：具有格式化进度条和构建步骤的交互式输出
- `quiet`：抑制进度输出，仅显示错误和最终镜像 ID
- `none`：无进度输出，仅显示错误
- `rawjson`：将构建进度输出为原始 JSON（对其他工具进行解析很有用）

用法：

```console
$ export BUILDKIT_PROGRESS=plain
```

### BUILDKIT_TTY_LOG_LINES

您可以通过将 `BUILDKIT_TTY_LOG_LINES` 设置为数字（默认为 `6`）来更改 TTY 模式下活动步骤可见的日志行数。

```console
$ export BUILDKIT_TTY_LOG_LINES=8
```

### EXPERIMENTAL_BUILDKIT_SOURCE_POLICY

允许您指定 [BuildKit 源策略](https://github.com/moby/buildkit/blob/master/docs/build-repro.md#reproducing-the-pinned-dependencies)文件，用于创建具有固定依赖项的可重现构建。

```console
$ export EXPERIMENTAL_BUILDKIT_SOURCE_POLICY=./policy.json
```

示例：

```json
{
  "rules": [
    {
      "action": "CONVERT",
      "selector": {
        "identifier": "docker-image://docker.io/library/alpine:latest"
      },
      "updates": {
        "identifier": "docker-image://docker.io/library/alpine:latest@sha256:4edbd2beb5f78b1014028f4fbb99f3237d9561100b6881aabbf5acce2c4f9454"
      }
    },
    {
      "action": "CONVERT",
      "selector": {
        "identifier": "https://raw.githubusercontent.com/moby/buildkit/v0.10.1/README.md"
      },
      "updates": {
        "attrs": {"http.checksum": "sha256:6e4b94fc270e708e1068be28bd3551dc6917a4fc5a61293d51bb36e6b75c4b53"}
      }
    },
    {
      "action": "DENY",
      "selector": {
        "identifier": "docker-image://docker.io/library/golang*"
      }
    }
  ]
}
```

有关用不可变注册中心 blob 替换 HTTP 下载的工作流，请参阅[将 HTTP 下载固定到注册中心 blob](/build/building/reproducible-builds#pin-an-http-download-to-a-registry-blob)。

### BUILDX_BAKE_DISABLE_VARS_ENV_LOOKUP

设置 `BUILDX_BAKE_DISABLE_VARS_ENV_LOOKUP=1` 以防止 Bake 定义从进程环境读取变量值。对于 HCL 输入，这会禁用声明变量的环境覆盖。它还在未提供值时禁用 `--set app.arg.NAME` 的隐式环境查找。

例如，即使 shell 定义了 `TAG` 环境变量，也保留 Bake 文件的默认 `TAG`：

```console
$ BUILDX_BAKE_DISABLE_VARS_ENV_LOOKUP=1 TAG=dev docker buildx bake --print
```

您仍然可以使用 `--var TAG=dev` 或 `--set app.arg.NAME=value` 显式传递值。

对于 Compose 输入，此设置从变量插值中排除进程环境。Bake 仍然从工作目录加载 `.env` 并接受显式 `--var` 值。该设置不会禁用用于配置 Buildx 本身的环境变量，例如 `BUILDX_BUILDER`。

### BUILDX_BAKE_FILE

> **需要：** Docker Buildx [0.26.0](https://github.com/docker/buildx/releases/tag/v0.26.0) 及更高版本

指定 `docker buildx bake` 的一个或多个构建定义文件。

此环境变量提供了 `-f` / `--file` 命令行标志的替代方案。

可以使用系统路径分隔符（Linux/macOS 上为 ":"，Windows 上为 ";"）分隔多个文件：

```console
export BUILDX_BAKE_FILE=file1.hcl:file2.hcl
```

或使用 [BUILDX_BAKE_FILE_SEPARATOR](#buildx_bake_file_separator) 变量定义的自定义分隔符：

```console
export BUILDX_BAKE_FILE_SEPARATOR=@
export BUILDX_BAKE_FILE=file1.hcl@file2.hcl
```

如果同时设置了 `BUILDX_BAKE_FILE` 和 `-f` 标志，则仅使用通过 `-f` 提供的文件。

如果列出的文件不存在或无效，bake 将返回错误。

### BUILDX_BAKE_FILE_RELATIVE_PATHS

默认情况下，Bake 从您运行命令的目录解析 `target.context` 和 `target.contexts` 中的本地目录路径。设置 `BUILDX_BAKE_FILE_RELATIVE_PATHS=1` 以从定义文件解析这些路径。

对于 HCL 文件，每个路径相对于定义它的 Bake 文件。省略的 `context` 使用相对于定义目标的文件的 `.`。对于 Compose 输入，路径相对于第一个 Compose 文件的目录，包括覆盖文件添加的路径。

例如，如果 `build/docker-bake.hcl` 包含 `context = "./src"`，则以下命令使用 `build/src` 作为其上下文：

```console
$ BUILDX_BAKE_FILE_RELATIVE_PATHS=1 \
    docker buildx bake -f build/docker-bake.hcl
```

使用 `cwd://` 前缀，例如 `context = "cwd://src"`，以保持路径相对于调用目录。绝对路径、远程 URL 和特殊上下文（如 `target:app`）保持其现有含义。

### BUILDX_BAKE_FILE_SEPARATOR

> **需要：** Docker Buildx [0.26.0](https://github.com/docker/buildx/releases/tag/v0.26.0) 及更高版本

控制 `BUILDX_BAKE_FILE` 环境变量中文件路径之间使用的分隔符。

如果您的文件路径包含默认分隔符字符，或者您想在不同平台上标准化分隔符，这很有用。

```console
export BUILDX_BAKE_PATH_SEPARATOR=@
export BUILDX_BAKE_FILE=file1.hcl@file2.hcl
```

### BUILDX_BAKE_GIT_ADVICE

设置 `BUILDX_BAKE_GIT_ADVICE=1` 以在获取远程 Bake 定义时显示 Git 建议消息。建议包括诸如 Git 的分离 HEAD 通知之类的消息。默认情况下禁用建议。

```console
$ BUILDX_BAKE_GIT_ADVICE=1 docker buildx bake --progress=plain \
    https://github.com/user/myrepo.git
```

此变量控制获取 Bake 定义。要为 Git 构建上下文显示建议，请改为传递 `BUILDKIT_GIT_ADVICE` 构建参数：

```console
$ docker buildx build --progress=plain --build-arg BUILDKIT_GIT_ADVICE=1 \
    https://github.com/user/myrepo.git
```

请参阅[内置参数](/reference/dockerfile#buildkit-built-in-build-args)。

### BUILDX_BAKE_GIT_AUTH_HEADER

> **需要：** Docker Buildx [0.14.0](https://github.com/docker/buildx/releases/tag/v0.14.0) 及更高版本

在私有 Git 仓库中使用远程 Bake 定义时设置 HTTP 认证方案。这等效于 [`GIT_AUTH_HEADER` 密钥](/build/building/secrets#http-authentication-scheme)，但在加载远程 Bake 文件时便于 Bake 中的预检认证。支持的值为 `bearer`（默认）和 `basic`。

Bake 还在与远程定义相同的主机上认证 Git 构建上下文时使用此方案。有关详细信息，请参阅 [`BUILDX_BAKE_GIT_AUTH_TOKEN`](#buildx_bake_git_auth_token)。

用法：

```console
$ export BUILDX_BAKE_GIT_AUTH_HEADER=basic
```

### BUILDX_BAKE_GIT_AUTH_TOKEN

> **需要：** Docker Buildx [0.14.0](https://github.com/docker/buildx/releases/tag/v0.14.0) 及更高版本

在私有 Git 仓库中使用远程 Bake 定义时设置 HTTP 认证令牌。这等效于 [`GIT_AUTH_TOKEN` 密钥](/build/building/secrets#git-authentication-for-remote-contexts)，但在加载远程 Bake 文件时便于 Bake 中的预检认证。

用法：

```console
$ export BUILDX_BAKE_GIT_AUTH_TOKEN=$(cat git-token.txt)
```

当您从远程 Bake 定义构建时，Bake 还使用此令牌来认证同一主机上的 Git 构建上下文。例如，从 `https://git.example.com/team/app.git` 获取的定义可以为 `git.example.com` 上的 Git 上下文使用令牌。其他主机上的私有 Git 上下文需要单独的凭据。

Bake 从远程定义 URL 确定哪个主机可以使用这些凭据。

当您仅使用本地 Bake 定义文件时，`BUILDX_BAKE_GIT_AUTH_TOKEN` 和 `BUILDX_BAKE_GIT_AUTH_HEADER` 不为 Git 构建上下文提供凭据。请为这些上下文配置 [Git 认证密钥](/build/building/secrets#git-authentication-for-remote-contexts)。

### BUILDX_BAKE_GIT_SSH

> **需要：** Docker Buildx [0.14.0](https://github.com/docker/buildx/releases/tag/v0.14.0) 及更高版本

允许您指定要转发给 Bake 的 SSH 代理套接字文件路径列表，以便在私有仓库中使用远程 Bake 定义时对 Git 服务器进行认证。这类似于构建的 SSH 挂载，但便于在解析构建定义时 Bake 中的预检认证。

通常不需要设置此环境，因为 Bake 默认情况下会使用 `SSH_AUTH_SOCK` 代理套接字。仅当您想使用具有不同文件路径的套接字时，才需要指定此变量。此变量可以使用逗号分隔的字符串接受多个路径。

用法：

```console
$ export BUILDX_BAKE_GIT_SSH=/run/foo/listener.sock,~/.creds/ssh.sock
```

### BUILDX_BUILDER

覆盖配置的构建器实例。与 `docker buildx --builder` CLI 标志相同。

用法：

```console
$ export BUILDX_BUILDER=my-builder
```

### BUILDX_CONFIG

您可以使用 `BUILDX_CONFIG` 指定用于构建配置、状态和日志的目录。此目录的查找顺序如下：

- `$BUILDX_CONFIG`
- `$DOCKER_CONFIG/buildx`
- `~/.docker/buildx`（默认）

用法：

```console
$ export BUILDX_CONFIG=/usr/local/etc
```

有关存储在此目录下的仓库和范围特定凭据，请参阅[注册中心认证](/build/building/registry-auth)。

### BUILDX_CPU_PROFILE

> **需要：** Docker Buildx [0.18.0](https://github.com/docker/buildx/releases/tag/v0.18.0) 及更高版本

如果指定，Buildx 会在指定位置生成 `pprof` CPU 配置文件。

> [!NOTE]
> 此属性仅在开发 Buildx 时有用。配置文件数据与分析构建性能无关。

用法：

```console
$ export BUILDX_CPU_PROFILE=buildx_cpu.prof
```

### BUILDX_EXPERIMENTAL

启用实验性构建功能。

用法：

```console
$ export BUILDX_EXPERIMENTAL=1
```

### BUILDX_GIT_CHECK_DIRTY

> **需要：** Docker Buildx [0.10.4](https://github.com/docker/buildx/releases/tag/v0.10.4) 及更高版本

设置为 true 时，检查[来源证明](/build/metadata/attestations/slsa-provenance)的源代码控制信息中的脏状态。

用法：

```console
$ export BUILDX_GIT_CHECK_DIRTY=1
```

### BUILDX_GIT_INFO

> **需要：** Docker Buildx [0.10.0](https://github.com/docker/buildx/releases/tag/v0.10.0) 及更高版本

设置为 false 时，从[来源证明](/build/metadata/attestations/slsa-provenance)中删除源代码控制信息。

用法：

```console
$ export BUILDX_GIT_INFO=0
```

### BUILDX_GIT_LABELS

> **需要：** Docker Buildx [0.10.0](https://github.com/docker/buildx/releases/tag/v0.10.0) 及更高版本

根据 Git 信息向您构建的镜像添加来源标签。标签为：

- `com.docker.image.source.entrypoint`：Dockerfile 相对于项目根的位置
- `org.opencontainers.image.revision`：Git 提交修订版本
- `org.opencontainers.image.source`：仓库的 SSH 或 HTTPS 地址

示例：

```json
  "Labels": {
    "com.docker.image.source.entrypoint": "Dockerfile",
    "org.opencontainers.image.revision": "5734329c6af43c2ae295010778cd308866b95d9b",
    "org.opencontainers.image.source": "git@github.com:foo/bar.git"
  }
```

用法：

- 设置 `BUILDX_GIT_LABELS=1` 以包含 `entrypoint` 和 `revision` 标签。
- 设置 `BUILDX_GIT_LABELS=full` 以包含所有标签。

如果仓库处于脏状态，`revision` 会获得 `-dirty` 后缀。

### BUILDX_MEM_PROFILE

> **需要：** Docker Buildx [0.18.0](https://github.com/docker/buildx/releases/tag/v0.18.0) 及更高版本

如果指定，Buildx 会在指定位置生成 `pprof` 内存配置文件。

> [!NOTE]
> 此属性仅在开发 Buildx 时有用。配置文件数据与分析构建性能无关。

用法：

```console
$ export BUILDX_MEM_PROFILE=buildx_mem.prof
```

### BUILDX_METADATA_PROVENANCE

> **需要：** Docker Buildx [0.14.0](https://github.com/docker/buildx/releases/tag/v0.14.0) 及更高版本

默认情况下，Buildx 通过 [`--metadata-file` 标志](/reference/cli/docker/buildx/build#metadata-file)在元数据文件中包含最小来源信息。此环境变量允许您自定义元数据文件中包含的来源信息：
* `min` 设置最小来源（默认）。
* `max` 设置完整来源。
* `disabled`、`false` 或 `0` 不设置任何来源。

### BUILDX_METADATA_WARNINGS

> **需要：** Docker Buildx [0.16.0](https://github.com/docker/buildx/releases/tag/v0.16.0) 及更高版本

默认情况下，Buildx 不通过 [`--metadata-file` 标志](/reference/cli/docker/buildx/build#metadata-file)在元数据文件中包含构建警告。您可以将此环境变量设置为 `1` 或 `true` 以包含它们。

### BUILDX_NO_DEFAULT_ATTESTATIONS

> **需要：** Docker Buildx [0.10.4](https://github.com/docker/buildx/releases/tag/v0.10.4) 及更高版本

默认情况下，BuildKit v0.11 及更高版本向您构建的镜像添加[来源证明](/build/metadata/attestations/slsa-provenance)。设置 `BUILDX_NO_DEFAULT_ATTESTATIONS=1` 以禁用默认来源证明。

用法：

```console
$ export BUILDX_NO_DEFAULT_ATTESTATIONS=1
```

### BUILDX_NO_DEFAULT_OCI_ARTIFACT

> **需要：** Docker Buildx [0.36.1](https://github.com/docker/buildx/releases/tag/v0.36.1) 及更高版本

从 BuildKit v0.32.0 开始，当启用 OCI 媒体类型时，BuildKit 将证明存储为 OCI 工件。设置 `BUILDX_NO_DEFAULT_OCI_ARTIFACT=1` 以使 Buildx 在构建使用支持证明的导出器且您尚未显式设置 `oci-artifact` 导出器属性时设置 `oci-artifact=false`。

用法：

```console
$ export BUILDX_NO_DEFAULT_OCI_ARTIFACT=1
```

### BUILDX_NO_DEFAULT_LOAD

当您使用 `docker` 驱动程序构建镜像时，构建完成后镜像会自动加载到镜像存储中。设置 `BUILDX_NO_DEFAULT_LOAD` 以禁用将镜像自动加载到本地容器存储。

用法：

```console
$ export BUILDX_NO_DEFAULT_LOAD=1
```

### BUILDX_SEND_GIT_QUERY_AS_INPUT

设置 `BUILDX_SEND_GIT_QUERY_AS_INPUT=1` 以将 Git URL 查询与不支持 Git 查询字符串格式的 BuildKit 守护进程或 Dockerfile 前端一起使用。Buildx 将 Git URL 解析为源输入，而不是要求前端解释查询。默认值为 `false`。

例如，在使用较旧的构建器时选择标签并验证其提交：

```console
$ BUILDX_SEND_GIT_QUERY_AS_INPUT=1 docker buildx build \
    'https://github.com/moby/buildkit.git?tag=v0.21.1&checksum=66735c67'
```

这适用于主 Git 上下文和使用 URL 查询的其他 Git 上下文。它改变了上下文在来源中的表示方式：上下文作为源输入提供，而不是通常的上下文字符串。如果您消费来源，请在工作流中启用该设置之前考虑该差异。

有关查询语法，请参阅 [Git URL 查询](/build/concepts/context#url-queries)。

<!-- vale Docker.HeadingSentenceCase = YES -->
