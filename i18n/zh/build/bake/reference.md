---
title: Bake 文件参考
---

# Bake 文件参考

Bake 文件是用于定义工作流的文件,您可以使用 `docker buildx bake` 命令来运行这些工作流。

## 文件格式

您可以使用以下文件格式定义 Bake 文件:

- HashiCorp Configuration Language (HCL)
- JSON
- YAML (Compose 文件)

默认情况下,Bake 使用以下查找顺序来查找配置文件:

1. `compose.yaml`
2. `compose.yml`
3. `docker-compose.yml`
4. `docker-compose.yaml`
5. `docker-bake.json`
6. `docker-bake.hcl`
7. `docker-bake.override.json`
8. `docker-bake.override.hcl`

您可以使用 `--file` 标志显式指定文件位置:

```console
$ docker buildx bake --file ../docker/bake.hcl --print
```

如果您没有显式指定文件,Bake 会在当前工作目录中搜索文件。如果找到多个 Bake 文件,所有文件都会合并为单个定义。文件按照查找顺序进行合并。这意味着如果您的项目同时包含 `compose.yaml` 文件和 `docker-bake.hcl` 文件,Bake 会首先加载 `compose.yaml` 文件,然后加载 `docker-bake.hcl` 文件。

如果合并的文件包含重复的属性定义,这些定义会根据属性的不同,被最后出现的值覆盖或合并。以下属性会被最后出现的值覆盖:

- `target.cache-to`
- `target.dockerfile-inline`
- `target.dockerfile`
- `target.output`
- `target.platforms`
- `target.pull`
- `target.tags`
- `target.target`

例如,如果 `compose.yaml` 和 `docker-bake.hcl` 都定义了 `tags` 属性,则使用 `docker-bake.hcl` 中的值。

```console
$ cat compose.yaml
services:
  webapp:
    build:
      context: .
      tags:
        - bar
$ cat docker-bake.hcl
target "webapp" {
  tags = ["foo"]
}
$ docker buildx bake --print webapp
{
  "group": {
    "default": {
      "targets": [
        "webapp"
      ]
    }
  },
  "target": {
    "webapp": {
      "context": ".",
      "dockerfile": "Dockerfile",
      "tags": [
        "foo"
      ]
    }
  }
}
```

所有其他属性会被合并。例如,如果 `compose.yaml` 和 `docker-bake.hcl` 都为 `labels` 属性定义了唯一的条目,所有条目都会被包含在内。相同标签的重复条目会被覆盖。

```console
$ cat compose.yaml
services:
  webapp:
    build:
      context: .
      labels: 
        com.example.foo: "foo"
        com.example.name: "Alice"
$ cat docker-bake.hcl
target "webapp" {
  labels = {
    "com.example.bar" = "bar"
    "com.example.name" = "Bob"
  }
}
$ docker buildx bake --print webapp
{
  "group": {
    "default": {
      "targets": [
        "webapp"
      ]
    }
  },
  "target": {
    "webapp": {
      "context": ".",
      "dockerfile": "Dockerfile",
      "labels": {
        "com.example.foo": "foo",
        "com.example.bar": "bar",
        "com.example.name": "Bob"
      }
    }
  }
}
```

## 语法

Bake 文件支持以下属性类型:

- `target`: 构建目标
- `group`: 构建目标的集合
- `variable`: 构建参数和变量
- `function`: 自定义 Bake 函数

您在 Bake 文件中将属性定义为层次化的块。
您可以为属性分配一个或多个属性。

以下代码片段显示了一个简单 Bake 文件的 JSON 表示。
此 Bake 文件定义了三个属性:一个变量、一个组和一个目标。

```json
{
  "variable": {
    "TAG": {
      "default": "latest"
    }
  },
  "group": {
    "default": {
      "targets": ["webapp"]
    }
  },
  "target": {
    "webapp": {
      "dockerfile": "Dockerfile",
      "tags": ["docker.io/username/webapp:${TAG}"]
    }
  }
}
```

在 Bake 文件的 JSON 表示中,属性是对象,
而属性是分配给这些对象的值。

以下示例显示了相同的 Bake 文件的 HCL 格式:

```hcl
variable "TAG" {
  default = "latest"
}

group "default" {
  targets = ["webapp"]
}

target "webapp" {
  dockerfile = "Dockerfile"
  tags = ["docker.io/username/webapp:${TAG}"]
}
```

HCL 是 Bake 文件的首选格式。
除了语法差异之外,
HCL 还允许您使用 JSON 和 YAML 格式不支持的功能。

本文档中的示例使用 HCL 格式。

## Target

目标反映了单个 `docker build` 调用。
考虑以下构建命令:

```console
$ docker build \
  --file=Dockerfile.webapp \
  --tag=docker.io/username/webapp:latest \
  https://github.com/username/webapp
```

您可以在 Bake 文件中按如下方式表达此命令:

```hcl
target "webapp" {
  dockerfile = "Dockerfile.webapp"
  tags = ["docker.io/username/webapp:latest"]
  context = "https://github.com/username/webapp"
}
```

下表显示了您可以分配给目标的完整属性列表:

| 名称                                            | 类型    | 描述                                                          |
|-------------------------------------------------|---------|--------------------------------------------------------------|
| [`args`](#targetargs)                           | Map     | 构建参数                                                      |
| [`annotations`](#targetannotations)             | List    | 导出器注解                                                    |
| [`attest`](#targetattest)                       | List    | 构建证明                                                      |
| [`cache-from`](#targetcache-from)               | List    | 外部缓存源                                                    |
| [`cache-to`](#targetcache-to)                   | List    | 外部缓存目标                                                  |
| [`call`](#targetcall)                           | String  | 指定要为目标调用的前端方法                                    |
| [`context`](#targetcontext)                     | String  | 位于指定路径或 URL 的文件集                                   |
| [`contexts`](#targetcontexts)                   | Map     | 额外的构建上下文                                              |
| [`description`](#targetdescription)             | String  | 目标的描述                                                    |
| [`dockerfile-inline`](#targetdockerfile-inline) | String  | 内联 Dockerfile 字符串                                        |
| [`dockerfile`](#targetdockerfile)               | String  | Dockerfile 位置                                               |
| [`entitlements`](#targetentitlements)           | List    | 构建进程运行所需的权限                                        |
| [`extra-hosts`](#targetextra-hosts)             | List    | 自定义主机到 IP 的映射                                        |
| [`inherits`](#targetinherits)                   | List    | 从其他目标继承属性                                            |
| [`labels`](#targetlabels)                       | Map     | 镜像的元数据                                                  |
| [`matrix`](#targetmatrix)                       | Map     | 定义一组变量,将目标分叉为多个目标                            |
| [`name`](#targetname)                           | String  | 使用矩阵时覆盖目标名称                                        |
| [`no-cache-filter`](#targetno-cache-filter)     | List    | 禁用特定阶段的构建缓存                                        |
| [`no-cache`](#targetno-cache)                   | Boolean | 完全禁用构建缓存                                              |
| [`output`](#targetoutput)                       | List    | 输出目标                                                      |
| [`policy`](#targetpolicy)                       | List    | 用于验证构建源和元数据的策略                                  |
| [`platforms`](#targetplatforms)                 | List    | 目标平台                                                      |
| [`pull`](#targetpull)                           | Boolean | 始终拉取镜像                                                  |
| [`resources`](#targetresources)                 | Map     | 构建容器的资源限制                                            |
| [`secret`](#targetsecret)                       | List    | 要向构建公开的密钥                                            |
| [`shm-size`](#targetshm-size)                   | List    | `/dev/shm` 的大小                                             |
| [`ssh`](#targetssh)                             | List    | 要向构建公开的 SSH 代理套接字或密钥                           |
| [`tags`](#targettags)                           | List    | 镜像名称和标签                                                |
| [`target`](#targettarget)                       | String  | 目标构建阶段                                                  |
| [`ulimits`](#targetulimits)                     | List    | Ulimit 选项                                                   |

### `target.args`

使用 `args` 属性为目标定义构建参数。
这与向构建命令传递 [`--build-arg`][build-arg] 标志具有相同的效果。

```hcl
target "default" {
  args = {
    VERSION = "0.0.0+unknown"
  }
}
```

您可以将 `args` 属性设置为使用 `null` 值。
这样做会强制 `target` 使用 Dockerfile 中指定的 `ARG` 值。

```hcl
variable "GO_VERSION" {
  default = "1.20.3"
}

target "webapp" {
  dockerfile = "webapp.Dockerfile"
  tags = ["docker.io/username/webapp"]
}

target "db" {
  args = {
    GO_VERSION = null
  }
  dockerfile = "db.Dockerfile"
  tags = ["docker.io/username/db"]
}
```

### `target.annotations`

`annotations` 属性允许您向使用 bake 构建的镜像添加注解。
该键接受注解列表,格式为 `KEY=VALUE`。

```hcl
target "default" {
  output = [{ type = "image", name = "foo" }]
  annotations = ["org.opencontainers.image.authors=dvdksn"]
}
```

默认情况下,注解会添加到镜像清单中。您可以通过在注解前添加前缀来配置注解的级别,该前缀包含要注解的所有级别的逗号分隔列表。以下示例将注解添加到镜像索引和清单中。

```hcl
target "default" {
  output = [
    {
      type = "image"
      name = "foo"
    }
  ]
  annotations = ["index,manifest:org.opencontainers.image.authors=dvdksn"]
}
```

阅读[指定注解级别](https://docs.docker.com/build/building/annotations/#specifying-annotation-levels)中支持的级别。

### `target.attest`

`attest` 属性允许您对目标应用[构建证明][attestations]。
此属性接受证明参数的长格式 CSV 版本。

```hcl
target "default" {
  attest = [
    {
      type = "provenance"
      mode = "max"
    },
    {
      type = "sbom"
    }
  ]
}
```

### `target.cache-from`

构建缓存源。
构建器从您指定的位置导入缓存。
它使用 [Buildx 缓存存储后端][cache-backends],
并且其工作方式与 [`--cache-from`][cache-from] 标志相同。
这接受一个列表值,因此您可以指定多个缓存源。

```hcl
target "app" {
  cache-from = [
    {
      type = "s3"
      region = "eu-west-1"
      bucket = "mybucket"
    },
    {
      type = "registry"
      ref = "user/repo:cache"
    }
  ]
}
```

### `target.cache-to`

构建缓存导出目标。
构建器将其构建缓存导出到您指定的位置。
它使用 [Buildx 缓存存储后端][cache-backends],
并且其工作方式与 [`--cache-to` 标志][cache-to] 相同。
这接受一个列表值,因此您可以指定多个缓存导出目标。

```hcl
target "app" {
  cache-to = [
    {
      type = "s3"
      region = "eu-west-1"
      bucket = "mybucket"
    },
    {
      type = "inline"
    }
  ]
}
```

### `target.call`

指定要使用的前端方法。前端方法允许您,例如,仅执行构建检查,而不是运行构建。这与 `--call` 标志相同。

```hcl
target "app" {
  call = "check"
}
```

支持的值包括:

- `build` 构建目标(默认)
- `check`: 评估目标的[构建检查](/build/checks)
- `outline`: 显示目标的构建参数及其默认值(如果可用)
- `targets`: 列出已加载定义中的所有 Bake 目标,以及其[描述](#targetdescription)。

有关前端方法的更多信息,请参阅
[`docker buildx build --call`](/reference/cli/docker/buildx/build#call) 的 CLI 参考。

### `target.context`

指定用于此目标的构建上下文的位置。
接受 URL 或目录路径。
这与您传递给构建命令的[构建上下文][context]位置参数相同。

```hcl
target "app" {
  context = "./src/www"
}
```

这默认解析为当前工作目录 (`"."`)。
设置 `BUILDX_BAKE_FILE_RELATIVE_PATHS=1` 以将 `target.context` 和 `target.contexts` 中的本地目录路径解析为相对于定义每个路径的 Bake 文件的路径。Compose 文件使用第一个 Compose 文件目录作为基础,这与 Compose 项目目录语义相匹配。当启用此选项时,使用 `cwd://` 作为应相对于当前工作目录保持相对的路径。

```console
$ docker buildx bake --print -f - <<< 'target "default" {}'
[+] Building 0.0s (0/0)
{
  "target": {
    "default": {
      "context": ".",
      "dockerfile": "Dockerfile"
    }
  }
}
```

### `target.contexts`

额外的构建上下文。
这与 [`--build-context` 标志][build-context] 相同。
此属性接受一个映射,其中键会生成您可以在构建中引用的命名上下文。

您可以指定不同类型的上下文,例如本地目录、Git URL,甚至其他 Bake 目标。Bake 会根据上下文值的模式自动确定上下文的类型。

| 上下文类型    | 示例                                      |
| --------------- | ----------------------------------------- |
| 容器镜像 | `docker-image://alpine@sha256:0123456789` |
| Git URL         | `https://github.com/user/proj.git`        |
| HTTP URL        | `https://example.com/files`               |
| 本地目录 | `../path/to/src`                          |
| Bake 目标     | `target:base`                             |

#### 固定镜像版本

```hcl
# docker-bake.hcl
target "app" {
  contexts = {
    alpine = "docker-image://alpine:3.13"
  }
}
```

```Dockerfile
# Dockerfile
FROM alpine
RUN echo "Hello world"
```

#### 使用本地目录

```hcl
# docker-bake.hcl
target "app" {
  contexts = {
    src = "../path/to/source"
  }
}
```

```Dockerfile
# Dockerfile
FROM scratch AS src
FROM golang
COPY --from=src . .
```

#### 使用另一个目标作为基础

> [!NOTE]
> 您应该优先使用常规的多阶段构建,而不是此选项。当您有多个无法轻松合并为一个的 Dockerfile 时,可以使用此功能。

```hcl
# docker-bake.hcl
target "base" {
  dockerfile = "baseapp.Dockerfile"
}

target "app" {
  contexts = {
    baseapp = "target:base"
  }
}
```

```Dockerfile
# Dockerfile
FROM baseapp
RUN echo "Hello world"
```

### `target.description`

定义目标的人类可读描述,阐明其目的或功能。

```hcl
target "lint" {
  description = "Runs golangci-lint to detect style errors"
  args = {
    GOLANGCI_LINT_VERSION = null
  }
  dockerfile = "lint.Dockerfile"
}
```

当与 `docker buildx bake --list=targets` 选项结合使用时,此属性非常有用,在列出 Bake 文件中可用的构建目标时提供更详细的输出。

### `target.dockerfile-inline`

使用字符串值作为构建目标的内联 Dockerfile。

```hcl
target "default" {
  dockerfile-inline = "FROM alpine\nENTRYPOINT [\"echo\", \"hello\"]"
}
```

`dockerfile-inline` 优先于 `dockerfile` 属性。
如果您同时指定两者,Bake 会使用内联版本。

### `target.dockerfile`

用于构建的 Dockerfile 的名称。
这与 `docker build` 命令的 [`--file` 标志][file] 相同。

```hcl
target "default" {
  dockerfile = "./src/www/Dockerfile"
}
```

默认解析为 `"Dockerfile"`。

```console
$ docker buildx bake --print -f - <<< 'target "default" {}'
[+] Building 0.0s (0/0)
{
  "target": {
    "default": {
      "context": ".",
      "dockerfile": "Dockerfile"
    }
  }
}
```

### `target.entitlements`

权限是构建进程运行所需的权限。

当前支持的权限包括:

- `network.host`: 允许构建使用访问主机网络的命令。在 Dockerfile 中,使用 [`RUN --network=host`](/reference/dockerfile#run---networkhost) 以启用主机网络运行命令。

- `security.insecure`: 允许构建在不受默认安全沙箱限制的特权容器中运行命令。这样的容器可能访问和修改系统资源。在 Dockerfile 中,使用 [`RUN --security=insecure`](/reference/dockerfile#run---security) 在特权容器中运行命令。

```hcl
target "integration-tests" {
  # 此目标需要特权容器来运行嵌套容器
  entitlements = ["security.insecure"]
}
```

权限通过两步过程启用。首先,目标必须声明其所需的权限。其次,在调用 `bake` 命令时,用户必须通过传递 `--allow` 标志或在交互式终端中确认权限来授予权限。这是为了确保用户知道他们正在授予构建进程可能不安全的权限。

### `target.extra-hosts`

使用 `extra-hosts` 属性为目标定义自定义主机到 IP 的映射。这与向构建命令传递 [`--add-host`][add-host] 标志具有相同的效果。

```hcl
target "default" {
  extra-hosts = {
    my_hostname = "8.8.8.8"
  }
}
```

### `target.inherits`

目标可以从其他目标继承属性。
使用 `inherits` 从一个目标引用另一个目标。

在以下示例中,
`app-dev` 目标指定了镜像名称和标签。
`app-release` 目标使用 `inherits` 重用标签名称。

```hcl
variable "TAG" {
  default = "latest"
}

target "app-dev" {
  tags = ["docker.io/username/myapp:${TAG}"]
}

target "app-release" {
  inherits = ["app-dev"]
  platforms = ["linux/amd64", "linux/arm64"]
}
```

`inherits` 属性是一个列表,
这意味着您可以从多个其他目标重用属性。
在以下示例中,`app-release` 目标重用来自 `app-dev` 和 `_release` 目标的属性。

```hcl
target "app-dev" {
  args = {
    GO_VERSION = "1.20"
    BUILDX_EXPERIMENTAL = 1
  }
  tags = ["docker.io/username/myapp"]
  dockerfile = "app.Dockerfile"
  labels = {
    "org.opencontainers.image.source" = "https://github.com/username/myapp"
  }
}

target "_release" {
  args = {
    BUILDKIT_CONTEXT_KEEP_GIT_DIR = 1
    BUILDX_EXPERIMENTAL = 0
  }
}

target "app-release" {
  inherits = ["app-dev", "_release"]
  platforms = ["linux/amd64", "linux/arm64"]
}
```

当从多个目标继承属性并且存在冲突时,继承列表中最后出现的目标优先。上一个示例为 `app-release` 目标定义了两次 `BUILDX_EXPERIMENTAL` 参数。它解析为 `0`,因为 `_release` 目标在继承链中最后出现:

```console
$ docker buildx bake --print app-release
[+] Building 0.0s (0/0)
{
  "group": {
    "default": {
      "targets": [
        "app-release"
      ]
    }
  },
  "target": {
    "app-release": {
      "context": ".",
      "dockerfile": "app.Dockerfile",
      "args": {
        "BUILDKIT_CONTEXT_KEEP_GIT_DIR": "1",
        "BUILDX_EXPERIMENTAL": "0",
        "GO_VERSION": "1.20"
      },
      "labels": {
        "org.opencontainers.image.source": "https://github.com/username/myapp"
      },
      "tags": [
        "docker.io/username/myapp"
      ],
      "platforms": [
        "linux/amd64",
        "linux/arm64"
      ]
    }
  }
}
```

### `target.labels`

为构建分配镜像标签。
这与 `docker build` 的 `--label` 标志相同。

```hcl
target "default" {
  labels = {
    "org.opencontainers.image.source" = "https://github.com/username/myapp"
    "com.docker.image.source.entrypoint" = "Dockerfile"
  }
}
```

标签可以使用 `null` 值。
如果您这样做,构建器会使用 Dockerfile 中指定的标签值。

### `target.matrix`

矩阵策略允许您根据您指定的参数将单个目标分叉为多个不同的变体。
这的工作方式类似于 [GitHub Actions 的矩阵策略][Matrix strategies for GitHub Actions]。
您可以使用它来减少 bake 定义中的重复。

`matrix` 属性是参数名称到值列表的映射。
Bake 将每个可能的值组合构建为单独的目标。

每个生成的目标**必须**具有唯一的名称。
要指定目标名称应如何解析,请使用 `name` 属性。

以下示例将 `app` 目标解析为 `app-foo` 和 `app-bar`。
它还使用矩阵值来定义[目标构建阶段](#targettarget)。

```hcl
target "app" {
  name = "app-${tgt}"
  matrix = {
    tgt = ["foo", "bar"]
  }
  target = tgt
}
```

```console
$ docker buildx bake --print app
[+] Building 0.0s (0/0)
{
  "group": {
    "app": {
      "targets": [
        "app-foo",
        "app-bar"
      ]
    },
    "default": {
      "targets": [
        "app"
      ]
    }
  },
  "target": {
    "app-bar": {
      "context": ".",
      "dockerfile": "Dockerfile",
      "target": "bar"
    },
    "app-foo": {
      "context": ".",
      "dockerfile": "Dockerfile",
      "target": "foo"
    }
  }
}
```

#### 多轴

您可以在矩阵中指定多个键,以在多个轴上分叉目标。
使用多个矩阵键时,Bake 会构建每个可能的变体。

以下示例构建四个目标:

- `app-foo-1-0`
- `app-foo-2-0`
- `app-bar-1-0`
- `app-bar-2-0`

```hcl
target "app" {
  name = "app-${tgt}-${replace(version, ".", "-")}"
  matrix = {
    tgt = ["foo", "bar"]
    version = ["1.0", "2.0"]
  }
  target = tgt
  args = {
    VERSION = version
  }
}
```

#### 每个矩阵目标的多个值

如果您想在多个值上区分矩阵,而不仅仅是单个值,
您可以使用映射作为矩阵值。Bake 为每个映射创建一个目标,
您可以使用点表示法访问嵌套值。

以下示例构建两个目标:

- `app-foo-1-0`
- `app-bar-2-0`

```hcl
target "app" {
  name = "app-${item.tgt}-${replace(item.version, ".", "-")}"
  matrix = {
    item = [
      {
        tgt = "foo"
        version = "1.0"
      },
      {
        tgt = "bar"
        version = "2.0"
      }
    ]
  }
  target = item.tgt
  args = {
    VERSION = item.version
  }
}
```

### `target.name`

为使用矩阵策略的目标指定名称解析。
以下示例将 `app` 目标解析为 `app-foo` 和 `app-bar`。

```hcl
target "app" {
  name = "app-${tgt}"
  matrix = {
    tgt = ["foo", "bar"]
  }
  target = tgt
}
```

### `target.network`

为整个构建请求指定网络模式。这将覆盖 Dockerfile 中所有 `RUN` 指令的默认网络模式。接受的值为 `default`、`host` 和 `none`。

通常,为构建步骤设置网络模式的更好方法是在 Dockerfile 中使用 `RUN --network=<value>`。这样,您可以为单个构建步骤设置网络模式,并且构建 Dockerfile 的每个人都能获得一致的行为,而无需传递额外的标志到构建命令。

如果您在 Bake 文件中将网络模式设置为 `host`,则在调用 `bake` 命令时还必须授予 `network.host` 权限。这是因为 `host` 网络模式需要提升的权限,并且可能存在安全风险。
您可以向 `docker buildx bake` 命令传递 `--allow=network.host` 以授予权限,或者如果您使用交互式终端,可以在提示时确认权限。

```hcl
target "app" {
  # 确保此构建不访问互联网
  network = "none"
}
```

### `target.no-cache-filter`

不为指定的阶段使用构建缓存。
这与 `docker build` 的 `--no-cache-filter` 标志相同。
以下示例避免为 `foo` 构建阶段使用构建缓存。

```hcl
target "default" {
  no-cache-filter = ["foo"]
}
```

### `target.no-cache`

构建镜像时不使用缓存。
这与 `docker build` 的 `--no-cache` 标志相同。

```hcl
target "default" {
  no-cache = true
}
```

### `target.output`

用于导出构建输出的配置。
这与 [`--output` 标志][output] 相同。
以下示例将目标配置为使用仅缓存输出,

```hcl
target "default" {
  output = [{ type = "cacheonly" }]
}
```

> [!NOTE]
> 带有 `mode=delete` 的本地输出需要在调用 `docker buildx bake` 时授予 `--allow=buildx.local.delete` 权限。

### `target.policy`

用于验证构建源和元数据的策略。每个条目使用与 `docker buildx build` 的 `--policy` 标志相同的键(`filename`、`reset`、`disabled`、`strict`、`log-level`)。Bake 还会在存在时自动加载目标 Dockerfile 旁边的 `Dockerfile.rego`。

```hcl
target "default" {
  policy = [
    { filename = "extra.rego" },
  ]
}
```

### `target.platforms`

为构建目标设置目标平台。
这与 [`--platform` 标志][platform] 相同。
以下示例为三个架构创建多平台构建。

```hcl
target "default" {
  platforms = ["linux/amd64", "linux/arm64", "linux/arm/v7"]
}
```

### `target.pull`

配置构建器在构建目标时是否应尝试拉取镜像。
这与 `docker build` 的 `--pull` 标志相同。
以下示例强制构建器始终拉取构建目标中引用的所有镜像。

```hcl
target "default" {
  pull = true
}
```

### `target.resources`

为在构建期间运行 `RUN` 指令的容器设置 cgroup 资源限制。
支持的键包括 `memory`、`memory-swap`、`cpu-shares`、`cpu-period`、`cpu-quota`、`cpuset-cpus` 和 `cpuset-mems`。这些映射到等效的 `docker build` 标志以及 `docker buildx build` 的 [`--resource`](/reference/cli/docker/buildx/build#resource) 标志。

```hcl
target "default" {
  resources = {
    memory      = "2g"
    memory-swap = "4g"
    cpu-quota   = 50000
  }
}
```

> [!NOTE]
> 这些限制需要支持每步资源限制的 BuildKit 守护进程,并且仅在 Linux 上生效。它们不影响构建缓存键。

### `target.secret`

定义要向构建目标公开的密钥。
这与 [`--secret` 标志][secret] 相同。

```hcl
variable "HOME" {
  default = null
}

target "default" {
  secret = [
    {
      type = "env"
      id = "KUBECONFIG"
    },
    {
      type = "file"
      id = "aws"
      src = "${HOME}/.aws/credentials"
    }
  ]
}
```

这允许您在 Dockerfile 中[挂载密钥][run_mount_secret]。

```dockerfile
RUN --mount=type=secret,id=aws,target=/root/.aws/credentials \
    aws cloudfront create-invalidation ...
RUN --mount=type=secret,id=KUBECONFIG,env=KUBECONFIG \
    helm upgrade --install
```

您可以在不更改目标密钥 ID 的情况下覆盖现有密钥的源。密钥必须已由目标声明。

```console
$ docker buildx bake --set default.secret.aws=env=AWS_CREDENTIALS
$ docker buildx bake --set default.secret.KUBECONFIG=src=/path/to/kubeconfig
```

### `target.shm-size`

设置使用 `RUN` 指令时为构建容器分配的共享内存大小。

格式为 `<number><unit>`。`number` 必须大于 `0`。unit 是可选的,可以是 `b`(字节)、`k`(千字节)、`m`(兆字节)或 `g`(千兆字节)。如果省略单位,系统使用字节。

这与 `docker build` 的 `--shm-size` 标志相同。

```hcl
target "default" {
  shm-size = "128m"
}
```

> [!NOTE]
> 在大多数情况下,建议让构建器自动确定适当的配置。只有在复杂构建场景需要特定性能调优时才应考虑手动调整。

### `target.ssh`

定义要向构建公开的 SSH 代理套接字或密钥。
这与 [`--ssh` 标志][ssh] 相同。
如果您需要在构建期间访问私有存储库,这可能很有用。

```hcl
target "default" {
  ssh = [{ id = "default" }]
}
```

```dockerfile
FROM alpine
RUN --mount=type=ssh \
    apk add git openssh-client \
    && install -m 0700 -d ~/.ssh \
    && ssh-keyscan github.com >> ~/.ssh/known_hosts \
    && git clone git@github.com:user/my-private-repo.git
```

> [!NOTE]
> 当使用 `--set` 从命令行覆盖 `ssh` 时,请使用内联 `id=path` 字符串形式,而不是上面显示的对象形式,例如 `docker buildx bake --set "*.ssh=default=$HOME/.ssh/id_ed25519"`。用逗号分隔多个路径。有关详细信息,请参阅 [`bake --set`][set]。

### `target.tags`

用于构建目标的镜像名称和标签。
这与 [`--tag` 标志][tag] 相同。

```hcl
target "default" {
  tags = [
    "org/repo:latest",
    "myregistry.azurecr.io/team/image:v1"
  ]
}
```

### `target.target`

设置要构建的目标构建阶段。
这与 [`--target` 标志][target] 相同。

```hcl
target "default" {
  target = "binaries"
}
```

### `target.ulimits`

在使用 `RUN` 指令时覆盖构建容器的默认 ulimits,并指定为软限制和硬限制,例如:
`<type>=<soft limit>[:<hard limit>]`,例如:

```hcl
target "app" {
  ulimits = [
    "nofile=1024:1024"
  ]
}
```

> [!NOTE]
> 如果您不提供 `hard limit`,则 `soft limit` 用于两个值。如果未设置 `ulimits`,它们将从守护进程上设置的默认 `ulimits` 继承。

> [!NOTE]
> 在大多数情况下,建议让构建器自动确定适当的配置。只有在复杂构建场景需要特定性能调优时才应考虑手动调整。

## Group

组允许您一次调用多个构建(目标)。

```hcl
group "default" {
  targets = ["db", "webapp-dev"]
}

target "webapp-dev" {
  dockerfile = "Dockerfile.webapp"
  tags = ["docker.io/username/webapp:latest"]
}

target "db" {
  dockerfile = "Dockerfile.db"
  tags = ["docker.io/username/db"]
}
```

如果组和目标同名,组优先。
以下 bake 文件构建 `default` 组。
Bake 会忽略 `default` 目标。

```hcl
target "default" {
  dockerfile-inline = "FROM ubuntu"
}

group "default" {
  targets = ["alpine", "debian"]
}
target "alpine" {
  dockerfile-inline = "FROM alpine"
}
target "debian" {
  dockerfile-inline = "FROM debian"
}
```

## Variable

HCL 文件格式支持变量块定义。
您可以将变量用作 Dockerfile 中的构建参数,
或在 Bake 文件中插入属性值中。

```hcl
variable "TAG" {
  type = string
  default = "latest"
  description = "Tag to use for build"
}

target "webapp-dev" {
  dockerfile = "Dockerfile.webapp"
  tags = ["docker.io/username/webapp:${TAG}"]
}
```

您可以在 Bake 文件中为变量分配默认值,
或为其分配 `null` 值。如果您分配 `null` 值,
Buildx 会使用 Dockerfile 中的默认值。

您还可以使用 `description` 字段添加变量目的的描述。当与 `docker buildx bake --list=variables` 选项结合使用时,此属性很有用,在列出 Bake 文件中可用的变量时提供更详细的输出。

您可以使用环境变量覆盖 Bake 文件中设置的变量默认值。
以下示例将 `TAG` 变量设置为 `dev`,
覆盖前面示例中显示的默认 `latest` 值。

```console
$ TAG=dev docker buildx bake webapp-dev
```

变量也可以分配显式类型。
如果提供,它将用于验证默认值(如果设置),以及任何覆盖。
当使用旨在被覆盖的复杂类型时,这特别有用。
前面的示例可以扩展为应用任意系列的标签。
```hcl
variable "TAGS" {
  default = ["latest"]
  type = list(string)
}

target "webapp-dev" {
  dockerfile = "Dockerfile.webapp"
  tags = [for tag in TAGS: "docker.io/username/webapp:${tag}"]
}
```

此示例显示如何生成三个标签,而无需更改文件或使用自定义函数/解析:
```console
$ TAGS=dev,latest,2 docker buildx bake webapp-dev
```

### 变量类型

以下基本类型可用:
* `string`
* `number`
* `bool`

类型表示为关键字;它必须表示为字面量:
```hcl
variable "OK" {
  type = string
}

# 不能是实际的字符串
variable "BAD" {
  type = "string"
}

# 不能是表达式的结果
variable "ALSO_BAD" {
  type = lower("string")
}
```
指定基本类型可能对显示意图很有价值(特别是当未提供默认值时),
但 bake 通常会按预期行为,而无需显式类型。

复杂类型使用"类型构造函数"表示;它们是:
* `tuple([<type>,...])`
* `list(<type>)`
* `set(<type>)`
* `map(<type>)`
* `object({<attr>=<type>},...})`

以下是每个示例,以及(可选)默认值的表达方式:
```hcl
# 表示"1.2.3-alpha"的结构化方式
variable "MY_VERSION" {
  type = tuple([number, number, number, string])
  default = [1, 2, 3, "alpha"]
}

# 矩阵构建中使用的 JDK 版本
variable "JDK_VERSIONS" {
  type = list(number)
  default = [11, 17, 21]
}

# 表示前面示例的更好方式;这也将
# 强制集合语义并允许使用基于集合的函数
variable "JDK_VERSIONS" {
  type = set(number)
  default = [11, 17, 21]
}

# 借助 lookup(),将"feature"转换为标签
variable "FEATURE_TO_NAME" {
  type = map(string)
  default = {featureA = "slim", featureB = "tiny"}
}

# 将分支名称映射到注册表位置
variable "PUSH_DESTINATION" {
  type = object({branch = string, registry = string})
  default = {branch = "main", registry = "prod-registry.invalid.com"}
}

# 使用组合使前面的示例更有用
variable "PUSH_DESTINATIONS" {
  type = list(object({branch = string, registry = string}))
  default = [
    {branch = "develop", registry = "test-registry.invalid.com"},
    {branch = "main", registry = "prod-registry.invalid.com"},
  ]
}
```
请注意,在每个示例中,即使不存在类型,默认值也将是有效的。
如果省略类型,前三个都将被视为 `tuple`;
您将受限于对 `tuple` 操作的函数,例如无法添加元素。
类似地,第三个和第四个都将被视为 `object`,具有该类型的限制和语义。
简而言之,在没有类型的情况下,任何由 `[]` 分隔的值都是 `tuple`,
由 `{}` 分隔的值是 `object`。
对复杂类型的显式类型不仅开放了使用适用于该专用类型的函数的能力,
还是提供覆盖的前提条件。

> [!NOTE]
> 有关更多详细信息,请参阅 [HCL 类型表达式][typeexpr] 页面。

### 覆盖变量

如[变量介绍](#variable)中所述,基本类型(`string`、`number` 和 `bool`)
可以在没有类型的情况下覆盖,并且通常会按预期行为。
(当未提供显式类型时,当默认值缺少 `{}` 或 `[]` 分隔符时,假定变量是基本类型;
既没有类型也没有默认值的变量被视为 `string`。)
自然,这些相同的覆盖也可以与显式类型一起使用;
它们可能在边缘情况下有所帮助,在这些情况下您希望 `VAR=true` 是 `string`,
而在没有类型的情况下,它可能是 `string` 或 `bool`,具体取决于它的使用方式/位置。
只有在提供类型时,才能覆盖具有复杂类型的变量。
这仍然通过环境变量完成,但值可以通过 CSV 或 JSON 提供。

#### CSV 覆盖

这被视为规范方法,非常适合交互式使用。
假定 `list` 和 `set` 将是最常见的复杂类型,
以及最常见的设计为被覆盖的复杂类型。
因此,对 `list` 和 `set` 有完整的 CSV 支持
(以及 `tuple`;尽管被视为结构类型,但在这方面它更像是集合类型)。


对 `map` 和 `object` 的支持有限,对于复合类型没有支持;
对于这些高级情况,可以使用[使用 JSON](#json-overrides) 的替代机制。

#### JSON 覆盖

覆盖也可以通过 JSON 提供。
这是提供某些复杂类型的唯一可用方法,并且如果覆盖已经是 JSON(例如,如果它们来自 JSON API)可能会很方便。
当处理难以或不可能使用 CSV 指定的值时(例如,包含引号或逗号的值),它也可以使用。
要使用 JSON,只需在变量名称后附加 `_JSON`。
在这个人为的示例中,CSV 无法处理第二个值;尽管它是受支持的 CSV 类型,但必须使用 JSON:
```hcl
variable "VALS" {
  type = list(string)
  default = ["some", "list"]
}
```
```console
$ cat data.json
["hello","with,comma","with\"quote"]
$ VALS_JSON=$(< data.json) docker buildx bake

# CSV 等效,尽管第二个值根本无法表达
$ VALS='hello,"with""quote"' docker buildx bake
```

此示例说明了一些优先级和使用规则:
```hcl
variable "FOO" {
  type = string
  default = "foo"
}

variable "FOO_JSON" {
  type = string
  default = "foo"
}
```

变量 `FOO` *只能*使用 CSV 覆盖,因为 `FOO_JSON`(通常用于 JSON 覆盖)已经是定义的变量。
由于 `FOO_JSON` 是实际变量,设置该环境变量将期望 CSV 值。
对于此变量,JSON 覆盖*是*可能的,使用环境变量 `FOO_JSON_JSON`。

```Console
# 这三个都是等效的,设置变量 FOO=bar
$ FOO=bar docker buildx bake <...>
$ FOO='bar' docker buildx bake <...>
$ FOO="bar" docker buildx bake <...>

# 仅设置变量 FOO_JSON;FOO 未触碰
$ FOO_JSON=bar docker buildx bake <...>

# 这也设置 FOO_JSON,但由于不是有效的 JSON 而失败
$ FOO_JSON_JSON=bar docker buildx bake <...>

# 这些都是等效的
$ cat data.json
"bar"
$ FOO_JSON_JSON=$(< data.json) docker buildx bake <...>
$ FOO_JSON_JSON='"bar"' docker buildx bake <...>
$ FOO_JSON=bar docker buildx bake <...>

# 这导致设置两个不同的变量,都指定为 CSV(FOO=bar 和 FOO_JSON="baz")
$ FOO=bar FOO_JSON='"baz"' docker buildx bake <...>

# 这些引用同一个变量,FOO_JSON_JSON 优先并读取为 JSON(FOO_JSON=baz)
$ FOO_JSON=bar FOO_JSON_JSON='"baz"' docker buildx bake <...>
```

### 内置变量

以下变量是内置的,您可以在 Bake 中使用而无需定义它们。

| 变量              | 描述                                                                         |
| --------------------- | ----------------------------------------------------------------------------------- |
| `BAKE_CMD_CONTEXT`    | 使用远程 Bake 文件构建时保存主上下文。                      |
| `BAKE_LOCAL_PLATFORM` | 返回当前平台的默认平台规范(例如 `linux/amd64`)。 |

### 使用环境变量作为默认值

如果存在与声明的 Bake 变量同名的环境变量,Bake 会使用该环境变量值而不是声明的默认值。

要禁用此基于环境的变量查找,请设置
`BUILDX_BAKE_DISABLE_VARS_ENV_LOOKUP=1`。


```hcl
variable "HOME" {
  default = "/root"
}
```

### 将变量插入到属性中

要将变量插入到属性字符串值中,
您必须使用花括号。
以下方法不起作用:

```hcl
variable "HOME" {
  default = "$HOME"
}

target "default" {
  ssh = ["default=$HOME/.ssh/id_rsa"]
}
```

在要插入变量的位置用花括号包装变量:

```diff
  variable "HOME" {
    default = "$HOME"
  }

  target "default" {
-   ssh = ["default=$HOME/.ssh/id_rsa"]
+   ssh = ["default=${HOME}/.ssh/id_rsa"]
  }
```

在将变量插入到属性之前,
首先您必须在 bake 文件中声明它,
如以下示例所示。

```console
$ cat docker-bake.hcl
target "default" {
  dockerfile-inline = "FROM ${BASE_IMAGE}"
}
$ docker buildx bake
[+] Building 0.0s (0/0)
docker-bake.hcl:2
--------------------
   1 |     target "default" {
   2 | >>>   dockerfile-inline = "FROM ${BASE_IMAGE}"
   3 |     }
   4 |
--------------------
ERROR: docker-bake.hcl:2,31-41: Unknown variable; There is no variable named "BASE_IMAGE"., and 1 other diagnostic(s)
$ cat >> docker-bake.hcl

variable "BASE_IMAGE" {
  default = "alpine"
}

$ docker buildx bake
[+] Building 0.6s (5/5) FINISHED
```

## Function

[go-cty][go-cty] 提供的[一组通用函数][bake_stdlib]可在 HCL 文件中使用:

```hcl
# docker-bake.hcl
target "webapp-dev" {
  dockerfile = "Dockerfile.webapp"
  tags = ["docker.io/username/webapp:latest"]
  args = {
    buildno = "${add(123, 1)}"
  }
}
```

此外,还支持[用户定义的函数][userfunc]:

```hcl
# docker-bake.hcl
function "increment" {
  params = [number]
  result = number + 1
}

target "webapp-dev" {
  dockerfile = "Dockerfile.webapp"
  tags = ["docker.io/username/webapp:latest"]
  args = {
    buildno = "${increment(123)}"
  }
}
```

> [!NOTE]
> 有关更多详细信息,请参阅[用户定义的 HCL 函数][hcl-funcs]页面。

<!-- external links -->

[add-host]: /reference/cli/docker/buildx/build#add-host
[attestations]: https://docs.docker.com/build/attestations/
[bake_stdlib]: https://github.com/docker/buildx/blob/master/docs/bake-stdlib.md
[build-arg]: /reference/cli/docker/image/build#build-arg
[build-context]: /reference/cli/docker/buildx/build#build-context
[cache-backends]: /build/cache/backends/
[cache-from]: /reference/cli/docker/buildx/build#cache-from
[cache-to]: /reference/cli/docker/buildx/build#cache-to
[context]: /reference/cli/docker/buildx/build#build-context
[file]: /reference/cli/docker/image/build#file
[go-cty]: https://github.com/zclconf/go-cty/tree/main/cty/function/stdlib
[hcl-funcs]: https://docs.docker.com/build/bake/hcl-funcs/
[output]: /reference/cli/docker/buildx/build#output
[platform]: /reference/cli/docker/buildx/build#platform
[run_mount_secret]: /reference/dockerfile#run---mounttypesecret
[secret]: /reference/cli/docker/buildx/build#secret
[set]: /reference/cli/docker/buildx/bake#set
[ssh]: /reference/cli/docker/buildx/build#ssh
[tag]: /reference/cli/docker/image/build#tag
[target]: /reference/cli/docker/image/build#target
[typeexpr]: https://github.com/hashicorp/hcl/tree/main/ext/typeexpr
[userfunc]: https://github.com/hashicorp/hcl/tree/main/ext/userfunc
[Matrix strategies for GitHub Actions]: https://docs.github.com/en/actions/using-jobs/using-a-matrix-for-your-jobs
