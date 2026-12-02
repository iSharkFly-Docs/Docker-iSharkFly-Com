---
title: docker buildx bake
description: 从文件构建
---

# docker buildx bake

**描述：** 从文件构建

**用法：** `docker buildx bake [OPTIONS] [TARGET...]`

**别名：** `docker buildx f`

## 描述

Bake 是一个高级构建命令。每个指定的目标作为构建的一部分并行运行。

阅读[使用 Bake 的高级构建选项](/build/bake/)指南，了解如何编写 bake 文件。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--allow` |  | 允许构建访问指定资源 |
| `--call` | `build` | 设置评估构建的方法（`check`、`outline`、`targets`） |
| `--check` |  | `--call=check` 的简写 |
| `-f`, `--file` |  | 构建定义文件 |
| `-j`, `--jobs` | `fail-fast` | 设置目标执行行为（格式：`N` 或 `mode[,parallel=N]`） |
| `--list` |  | 列出目标或变量 |
| `--load` |  | `--set=*.output=type=docker` 的简写。有条件的。 |
| `--metadata-file` |  | 将构建结果元数据写入文件 |
| `--no-cache` |  | 构建镜像时不使用缓存 |
| `--policy` |  | 全局策略评估选项（格式：`[disabled=true\|false][,strict=true\|false][,log-level=level]`） |
| `--print` |  | 打印选项而不构建 |
| `--progress` | `auto` | 设置进度输出类型（`auto`、`none`、`plain`、`quiet`、`rawjson`、`tty`）。使用 plain 显示容器输出 |
| `--provenance` |  | `--set=*.attest=type=provenance` 的简写 |
| `--pull` |  | 始终尝试拉取所有引用的镜像 |
| `--push` |  | `--set=*.output=type=registry` 的简写。有条件的。 |
| `--sbom` |  | `--set=*.attest=type=sbom` 的简写 |
| `--set` |  | 覆盖目标值（例如 `targetpattern.key=value`） |
| `--var` |  | 设置变量值（例如 `name=value`） |

## 示例

### 允许额外的特权授权 (--allow) {#allow}

```text
--allow=ENTITLEMENT[=VALUE]
```

授权旨在提供对特权操作的受控访问。默认情况下，Buildx 和 BuildKit 以受限权限运行，以保护用户及其系统免受意外副作用或安全风险。`--allow` 标志显式授予对额外授权的访问权限，明确指出构建或 bake 操作何时需要提升权限。

除了 BuildKit 的 `network.host` 和 `security.insecure` 授权（参见 [`docker buildx build --allow`](/reference/cli/docker/buildx/build#allow)）外，Bake 还支持文件系统授权，提供对文件系统访问的精细控制。这些在处理需要访问默认工作目录之外文件的构建时特别有用。

Bake 支持以下文件系统授权：

- `--allow fs=<path|*>` - 授予对工作目录之外文件的读写访问权限。
- `--allow fs.read=<path|*>` - 授予对工作目录之外文件的读访问权限。
- `--allow fs.write=<path|*>` - 授予对工作目录之外文件的写访问权限。

`fs` 授权接受文件系统上目录的路径值（相对或绝对）。或者，您可以传递通配符（`*`）以允许 Bake 访问整个文件系统。

Bake 还支持 `--allow=buildx.local.delete` 授予本地输出在设置 `mode=delete` 时删除过时文件的权限。

### 示例：fs.read

给定以下 Bake 配置，Bake 需要访问相对于 Bake 文件的父目录。

```hcl
target "app" {
  context = "../src"
}
```

假设 `docker buildx bake app` 在与 `docker-bake.hcl` 文件相同的目录中执行，您需要明确允许 Bake 从 `../src` 目录读取。在这种情况下，以下调用都有效：

```console
$ docker buildx bake --allow fs.read=* app
$ docker buildx bake --allow fs.read=../src app
$ docker buildx bake --allow fs=* app
```

### 示例：fs.write

以下 `docker-bake.hcl` 文件需要对 `/tmp` 目录的写访问权限。

```hcl
target "app" {
  output = "/tmp"
}
```

假设 `docker buildx bake app` 在 `/tmp` 目录之外执行，您需要允许 `fs.write` 授权，可以通过指定路径或使用通配符：

```console
$ docker buildx bake --allow fs=/tmp app
$ docker buildx bake --allow fs.write=/tmp app
$ docker buildx bake --allow fs.write=* app
```

### 覆盖配置的构建器实例 (--builder) {#builder}

与 [`buildx --builder`](/reference/cli/docker/buildx/#builder) 相同。

### 调用前端方法 (--call) {#call}

与 [`build --call`](/reference/cli/docker/buildx/build#call) 相同。

#### 调用：check (--check) {#check}

与 [`build --check`](/reference/cli/docker/buildx/build#check) 相同。

### 配置目标执行行为 (--jobs, -j) {#jobs}

```text
--jobs=N
--jobs=[mode,]parallel=N
--jobs=mode
```

`--jobs` 标志（简写 `-j`）控制目标并发性、输出同步以及 Bake 如何处理目标失败。它接受整数作为 `parallel=N` 的简写，或逗号分隔的模式和并行选项。例如，`-j=2` 等同于 `--jobs=parallel=2`，而 `--jobs=defer-error,parallel=2` 将模式与并发限制结合起来。模式也可以写作 `mode=defer-error`。

默认模式是 `fail-fast`，当目标失败时停止构建并取消仍在运行的目标。成功目标已写入的输出不会被删除。

`defer-output` 模式等待所有参与的目标成功评估其构建结果后，才允许任何目标开始导出输出。当多个目标生成相关工件并且您希望在构建失败时保留其输出时，这很有用。导出不是事务性的：导出失败仍可能留下部分输出，完成的导出不会回滚。

对于多节点目标，`defer-output` 适用于每个目标的 BuildKit 求解和导出边界。Buildx 在每个节点求解完成后执行的任何清单列表合并或注册表推送都不属于此同步屏障的一部分。

`defer-error` 模式允许独立目标在另一个目标失败后继续运行。Bake 在所有可能的目标完成后仍会返回错误，但成功的目标可以完成并写入其输出。依赖于失败目标的目标无法成功完成。当设置 `--metadata-file` 时，即使另一个目标失败，Bake 也会为成功的目标写入元数据。

```console
$ docker buildx bake --jobs=defer-output # 在导出之前等待所有构建结果
$ docker buildx bake --jobs=defer-error  # 允许独立目标在返回错误之前完成
```

`parallel` 选项限制同时运行的 Bake 目标数量。它需要一个非负整数。当省略或设置为 `0` 时，Bake 不应用目标并发限制。这控制目标调度，而不是 BuildKit 在目标内构建步骤的内部并行性。在同一标志值中指定模式和限制；重复 `--jobs` 会替换先前的值。

```console
$ docker buildx bake -j=2                          # 同时最多运行两个目标
$ docker buildx bake --jobs=parallel=1             # 按顺序运行目标
$ docker buildx bake --jobs=defer-error,parallel=2 # 限制并发并允许独立目标在失败后完成
```

使用 `defer-output` 时，每个参与的目标都必须能够到达输出边界，然后才能完成任何目标。因此，小于参与目标数量的非零作业限制将被拒绝。当存在链接目标时，同样的限制适用，因为它们的求解可能需要同时活动。计数包括通过 `target:` 上下文引用的隐式目标。

### 指定构建定义文件 (-f, --file) {#file}

使用 `-f` / `--file` 选项指定要使用的构建定义文件。该文件可以是 HCL、JSON 或 Compose 文件。如果指定了多个文件，则会读取所有文件并组合构建配置。

或者，可以使用环境变量 `BUILDX_BAKE_FILE` 指定要使用的构建定义。这与 `-f` / `--file` 互斥；如果同时指定两者，则忽略环境变量。可以使用系统路径分隔符（通常在 Windows 上为 `;`，在其他地方为 `:`）分隔多个定义，但可以使用 `BUILDX_BAKE_PATH_SEPARATOR` 更改。

默认情况下，Bake 文件中的本地目录构建上下文从当前工作目录解析。要选择从定义每个路径的 Bake 文件解析本地目录构建上下文，请设置 `BUILDX_BAKE_FILE_RELATIVE_PATHS=1`。Compose 文件使用第一个 Compose 文件目录作为基础，这与 Compose 项目目录语义匹配。对于应保持相对于当前工作目录的路径，使用 `cwd://` 前缀。

您可以传递要构建的目标名称，以仅构建特定目标。以下示例构建 `docker-bake.dev.hcl` 文件中定义的 `db` 和 `webapp-release` 目标：

```hcl
# docker-bake.dev.hcl
group "default" {
  targets = ["db", "webapp-dev"]
}

target "webapp-dev" {
  dockerfile = "Dockerfile.webapp"
  tags = ["docker.io/username/webapp"]
}

target "webapp-release" {
  inherits = ["webapp-dev"]
  platforms = ["linux/amd64", "linux/arm64"]
}

target "db" {
  dockerfile = "Dockerfile.db"
  tags = ["docker.io/username/db"]
}
```

```console
$ docker buildx bake -f docker-bake.dev.hcl db webapp-release
```

有关更多详细信息，请参阅 [Bake 文件参考](/build/bake/reference)。

### 列出目标和变量 (--list) {#list}

`--list` 标志显示 Bake 配置中的所有可用目标或变量，以及描述（如果在 Bake 文件中使用 `description` 属性设置）。

列出所有目标：

```console [列出目标]
$ docker buildx bake --list=targets
TARGET              DESCRIPTION
binaries
default             binaries
update-docs
validate
validate-golangci   验证 .golangci.yml 模式（不运行 Go linter）
```

列出变量：

```console
$ docker buildx bake --list=variables
VARIABLE      TYPE      VALUE                DESCRIPTION
REGISTRY      string    docker.io/username   注册表和命名空间
IMAGE_NAME    string    my-app               镜像名称
GO_VERSION              <null>
DEBUG         bool      false                添加调试符号
```

在 Bake 文件中使用 `type` 属性设置时，将显示变量类型。

`--list=variables` 选项显示 Bake 文件中定义的变量，包括它们的描述和默认值。

### 示例：列出带描述的变量

```hcl
variable "GO_VERSION" {
  default     = "1.22"
  description = "用于构建应用程序的 Go 版本"
}
```

```console
$ docker buildx bake --list=variables

NAME          DESCRIPTION                      DEFAULT
GO_VERSION    用于构建应用程序的 Go 版本        1.22
```

默认情况下，`docker buildx bake --list` 的输出以表格格式呈现。或者，您可以使用长格式 CSV 语法并指定 `format` 属性以 JSON 格式输出列表。

```console
$ docker buildx bake --list=type=targets,format=json
```

### 将镜像加载到 Docker (--load) {#load}

`--load` 标志是添加类型为 `docker` 的镜像导出的便捷简写：

```console
--load   ≈   --set=*.output=type=docker
```

但是，其行为是有条件的：

- 如果构建定义没有定义输出，`--load` 添加 `type=docker`。
- 如果构建定义的输出是 `docker`、`image`、`registry`、`oci`，如果还没有 `type=docker` 导出，`--load` 将添加一个。
- 如果构建定义包含 `local` 或 `tar` 输出，`--load` 不执行任何操作。它不会覆盖这些输出。

例如，使用以下 bake 文件：

```hcl
target "default" {
  output = ["type=tar,dest=hi.tar"]
}
```

使用 `--load`：

```console
$ docker buildx bake --load --print
...
"output": [
  {
    "dest": "hi.tar"
    "type": "tar",
   }
]
```

`tar` 输出保持不变。

### 将构建结果元数据写入文件 (--metadata-file) {#metadata-file}

类似于 [`buildx build --metadata-file`](/reference/cli/docker/buildx/build#metadata-file)，但为每个目标写入结果映射，例如：

```hcl
# docker-bake.hcl
group "default" {
  targets = ["db", "webapp-dev"]
}

target "db" {
  dockerfile = "Dockerfile.db"
  tags = ["docker.io/username/db"]
}

target "webapp-dev" {
  dockerfile = "Dockerfile.webapp"
  tags = ["docker.io/username/webapp"]
}
```

```console
$ docker buildx bake --load --metadata-file metadata.json .
$ cat metadata.json
```

```json
{
  "buildx.build.warnings": {},
  "db": {
    "buildx.build.provenance": {},
    "buildx.build.ref": "mybuilder/mybuilder0/0fjb6ubs52xx3vygf6fgdl611",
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
  },
  "webapp-dev": {
    "buildx.build.provenance": {},
    "buildx.build.ref": "mybuilder/mybuilder0/kamngmcgyzebqxwu98b4lfv3n",
    "containerimage.config.digest": "sha256:9651cc2b3c508f697c9c43b67b64c8359c2865c019e680aac1c11f4b875b67e0",
    "containerimage.descriptor": {
      "annotations": {
        "config.digest": "sha256:9651cc2b3c508f697c9c43b67b64c8359c2865c019e680aac1c11f4b875b67e0",
        "org.opencontainers.image.created": "2022-02-08T21:28:15Z"
      },
      "digest": "sha256:6d9ac9237a84afe1516540f40a0fafdc86859b2141954b4d643af7066d598b74",
      "mediaType": "application/vnd.oci.image.manifest.v1+json",
      "size": 506
    },
    "containerimage.digest": "sha256:6d9ac9237a84afe1516540f40a0fafdc86859b2141954b4d643af7066d598b74"
  }
}
```

> [!NOTE]
> 构建记录[来源](/build/metadata/attestations/slsa-provenance#provenance-attestation-example)（`buildx.build.provenance`）默认包含最小来源。设置 `BUILDX_METADATA_PROVENANCE` 环境变量以自定义此行为：
> * `min` 设置最小来源（默认）。
> * `max` 设置完整来源。
> * `disabled`、`false` 或 `0` 不设置任何来源。

> [!NOTE]
> 构建警告（`buildx.build.warnings`）默认不包含。将 `BUILDX_METADATA_WARNINGS` 环境变量设置为 `1` 或 `true` 以包含它们。

### 构建镜像时不使用缓存 (--no-cache) {#no-cache}

与 `build --no-cache` 相同。构建镜像时不使用缓存。

### 打印选项而不构建 (--print) {#print}

以 JSON 格式打印要构建的目标的结果选项，而不启动构建。

```console
$ docker buildx bake -f docker-bake.hcl --print db
{
  "group": {
    "default": {
      "targets": [
        "db"
      ]
    }
  },
  "target": {
    "db": {
      "context": "./",
      "dockerfile": "Dockerfile",
      "tags": [
        "docker.io/tiborvass/db"
      ]
    }
  }
}
```

### 设置进度输出类型 (--progress) {#progress}

与 [`build --progress`](/reference/cli/docker/buildx/build#progress) 相同。

### 创建来源证明 (--provenance) {#provenance}

与 [`build --provenance`](/reference/cli/docker/buildx/build#provenance) 相同。

### 始终尝试拉取镜像的较新版本 (--pull) {#pull}

与 `build --pull` 相同。

### 将镜像推送到注册表 (--push) {#push}

`--push` 标志遵循与 `--load` 相同的逻辑：

- 如果未定义输出，它会添加 `type=image,push=true` 导出。
- 对于现有的 `image` 输出，它设置 `push=true`。
- 如果输出设置为 `local` 或 `tar`，它不会覆盖它们。

### 创建 SBOM 证明 (--sbom) {#sbom}

与 [`build --sbom`](/reference/cli/docker/buildx/build#sbom) 相同。

### 从命令行覆盖目标配置 (--set) {#set}

```
--set targetpattern.key[.subkey]=value
```

从命令行覆盖目标配置。模式匹配语法在 https://golang.org/pkg/path/#Match 中定义。

```console
$ docker buildx bake --set target.arg.mybuildarg=value
$ docker buildx bake --set target.platform=linux/arm64
$ docker buildx bake --set foo*.arg.mybuildarg=value    # 覆盖所有以 'foo' 开头的目标的构建参数
$ docker buildx bake --set *.platform=linux/arm64       # 覆盖所有目标的平台
$ docker buildx bake --set foo*.no-cache                # 仅对以 'foo' 开头的目标绕过缓存
$ docker buildx bake --set target.platform+=linux/arm64 # 将 'linux/arm64' 附加到平台列表
$ docker buildx bake --set target.contexts.bar=../bar   # 覆盖 'bar' 命名上下文
$ docker buildx bake --set target.resource.memory=2g    # 覆盖内存资源限制
$ docker buildx bake --set target.secret.aws=env=AWS    # 覆盖现有密钥的源
$ docker buildx bake --set target.tag=                  # 清除所有标签值
```

> [!NOTE]
>
> `--set` 是可重复标志。对于数组字段（如 `tag`），重复 `--set` 以提供多个值或使用 `+=` 运算符追加而不替换。不支持数组文字语法（如 `--set target.tag=[a,b]`）。对于数组字段，带有空值的非追加赋值会清除 Bake 定义和较早 `--set` 标志中的值。后续赋值或追加将值添加到清除的数组。

您可以覆盖以下字段：

* `annotation`
* `attest`
* `arg.<name>`
* `cache-from`
* `cache-to`
* `call`
* `context`
* `contexts.<name>`
* `dockerfile`
* `entitlement`
* `extra-host.<hostname>`
* `label.<name>`
* `load`
* `no-cache`
* `no-cache-filter`
* `network`
* `output`
* `platform`
* `policy`
* `pull`
* `push`
* `resource.<field>`
* `secret`
* `secret.<id>`
* `shm-size`
* `ssh`
* `tag`
* `target`
* `ulimit`

您可以对以下字段使用 `+=` 运算符追加：

* `annotation`¹
* `attest`¹
* `cache-from`
* `cache-to`
* `entitlement`¹
* `no-cache-filter`
* `output`
* `platform`
* `policy`
* `secret`
* `ssh`
* `tag`
* `ulimit`

> [!NOTE]
> ¹ 这些字段默认已追加。

覆盖键使用单数名称。现有的复数 Bake 字段名称和历史 `--set` 拼写仍然作为别名支持：

| 别名           | 规范键 |
|----------------|---------------|
| `annotations`  | `annotation`  |
| `args`         | `arg`         |
| `entitlements` | `entitlement` |
| `extra-hosts`  | `extra-host`  |
| `labels`       | `label`       |
| `platforms`    | `platform`    |
| `resources`    | `resource`    |
| `secrets`      | `secret`      |
| `tags`         | `tag`         |
| `ulimits`      | `ulimit`      |

别名在应用覆盖之前进行规范化，因此它们可以在重复的 `--set` 选项中与规范键混合使用。`context` 和 `contexts` 不是别名：`context` 设置构建上下文，而 `contexts.<name>` 设置命名上下文。`secret.<id>` 也有单独的语义：它更改目标已声明的密钥的源。复数别名不支持此形式；`secrets.<id>` 无效。

#### 可组合属性的内联值

可组合字段（如 `ssh`、`secret`、`output`、`cache-to`、`cache-from`、`attest` 和 `annotation`）在 Bake 文件中接受对象值列表。当您使用 `--set` 覆盖这些字段时，请使用与相应构建标志相同的内联字符串语法提供每个值，而不是 HCL 对象形式。覆盖整体替换或追加到列表，不使用子键寻址单个对象字段。

只有 `arg`、`contexts`、`extra-host`、`label`、`resource` 和 `secret` 支持条目寻址子键。例如，使用 `--set target.arg.MYARG=value` 覆盖一个构建参数。如上所述，`secret.<id>` 更改现有密钥的源，而不是对象字段。

例如，要为目标设置 SSH 代理套接字或密钥，请使用 [`build --ssh`](/reference/cli/docker/buildx/build#ssh) 接受的相同 `id=path` 形式：

```console
$ docker buildx bake --set "*.ssh=default=$HOME/.ssh/id_ed25519"
```

要为同一 `id` 公开多个路径，请在第二部分用逗号分隔它们：

```console
$ docker buildx bake --set "*.ssh=default=$HOME/.ssh/id_ed25519,$HOME/.ssh/id_rsa"
```

您的 shell 在 buildx 看到值之前展开 `$HOME`。等效的 Bake 文件定义使用 [`homedir`](/build/bake/stdlib#homedir) HCL 函数：

```hcl
target "default" {
  ssh = [{ id = "default", paths = ["${homedir()}/.ssh/id_ed25519", "${homedir()}/.ssh/id_rsa"] }]
}
```
