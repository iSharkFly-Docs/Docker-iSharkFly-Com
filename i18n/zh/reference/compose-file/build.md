---
title: Compose 构建规范
description: 了解 Compose 构建规范
---

# Compose 构建规范

构建（Build）告诉 Compose 如何从源代码（重新）构建应用程序，并允许您以可移植的方式在 Compose 文件中定义构建过程。`build` 可以指定为定义上下文路径的单个字符串，也可以指定为详细的构建定义。

当 `build` 指定为字符串时，整个路径用作 Docker 上下文来执行 Docker 构建，在目录根目录中查找标准的 `Dockerfile`。

当 `build` 指定为详细结构时，可以指定构建参数，包括备用的 `Dockerfile` 位置。

在这两种情况下，路径可以是绝对路径或相对路径。如果是相对路径，则从包含 Compose 文件的目录进行解析。如果是绝对路径，该路径会阻止 Compose 文件可移植，因此 Compose 会显示警告。

## 同时使用 `build` 和 `image`

当 Compose 同时面对服务的 `build` 子部分和 `image` 属性时，它遵循由 [`pull_policy`](/reference/compose-file/container-spec#pull_policy) 属性定义的规则。

如果服务定义中缺少 `pull_policy`，Compose 会首先尝试拉取镜像，如果在注册表或平台缓存中找不到镜像，则从源代码构建。

## 发布构建的镜像

支持 `build` 的 Compose 提供了将构建的镜像推送到注册表的选项。在这样做时，它不会尝试推送没有 `image` 属性的服务镜像。Compose 会警告您缺少 `image` 属性，这会阻止镜像被推送。

## 示例说明

以下示例通过一个具体的示例应用程序说明了 Compose 构建规范的概念。该示例不具有规范性。

```yaml
services:
  frontend:
    image: example/webapp
    build: ./webapp

  backend:
    image: example/database
    build:
      context: backend
      dockerfile: ../backend.Dockerfile

  custom:
    build: ~/custom
```

当用于从源代码构建服务镜像时，Compose 文件会创建三个 Docker 镜像：

- `example/webapp`：使用 Compose 文件文件夹中的 `webapp` 子目录作为 Docker 构建上下文构建 Docker 镜像。如果此文件夹中缺少 `Dockerfile`，则返回错误。
- `example/database`：使用 Compose 文件文件夹中的 `backend` 子目录构建 Docker 镜像。`backend.Dockerfile` 文件用于定义构建步骤，该文件相对于上下文路径进行搜索，这意味着 `..` 解析为 Compose 文件的文件夹，因此 `backend.Dockerfile` 是同级文件。
- 使用用户 `$HOME` 中的 `custom` 目录作为 Docker 上下文构建 Docker 镜像。Compose 会显示关于用于构建镜像的非可移植路径的警告。

在推送时，`example/webapp` 和 `example/database` Docker 镜像都会被推送到默认注册表。`custom` 服务镜像会被跳过，因为没有设置 `image` 属性，Compose 会显示关于此缺失属性的警告。

## 属性

`build` 子部分定义了 Compose 用于从源代码构建 Docker 镜像的配置选项。
`build` 可以指定为包含构建上下文路径的字符串，也可以指定为详细结构：

使用字符串语法，只能将构建上下文配置为以下任一项：

- Compose 文件文件夹的相对路径。此路径必须是目录，并且必须包含 `Dockerfile`

  ```yml
  services:
    webapp:
      build: ./dir
  ```

- Git 仓库 URL。Git URL 在其片段部分接受上下文配置，用冒号（`:`）分隔。
  第一部分表示 Git 检出的引用，可以是分支、标签或远程引用。
  第二部分表示仓库中用作构建上下文的子目录。

  ```yml
  services:
    webapp:
      build: https://github.com/mycompany/example.git#branch_or_tag:subdirectory
  ```

或者，`build` 可以是具有以下定义字段的对象：

### `additional_contexts`

`additional_contexts` 定义镜像构建器在镜像构建期间应使用的命名上下文列表。

`additional_contexts` 可以是映射或列表：

```yml
build:
  context: .
  additional_contexts:
    - resources=/path/to/resources
    - app=docker-image://my-app:latest
    - source=https://github.com/myuser/project.git
```

```yml
build:
  context: .
  additional_contexts:
    resources: /path/to/resources
    app: docker-image://my-app:latest
    source: https://github.com/myuser/project.git
```

当用作列表时，语法遵循 `NAME=VALUE` 格式，其中 `VALUE` 是字符串。超出此范围的验证是镜像构建器的责任（并且是特定于构建器的）。Compose 至少支持目录的绝对路径和相对路径以及 Git 仓库 URL，就像 [context](#context) 一样。其他上下文类型必须加上前缀以避免与 `type://` 前缀产生歧义。

如果镜像构建器不支持额外的上下文，Compose 会警告您，并可能列出未使用的上下文。

有关示例用法，请参阅 [`docker buildx build --build-context`](https://github.com/docker/buildx/blob/master/docs/reference/buildx_build.md#-additional-build-contexts---build-context) 的参考文档。

`additional_contexts` 也可以引用另一个服务构建的镜像。
这允许服务镜像使用另一个服务镜像作为基础镜像进行构建，并在服务镜像之间共享层。

```yaml
services:
  base:
    build:
      context: .
      dockerfile_inline: |
        FROM alpine
        RUN ...
  my-service:
    build:
      context: .
      dockerfile_inline: |
        FROM base # 为服务 base 构建的镜像
        RUN ...
      additional_contexts:
        base: service:base
```

### `args`

`args` 定义构建参数，即 Dockerfile `ARG` 值。

以下 Dockerfile 为例：

```Dockerfile
ARG GIT_COMMIT
RUN echo "Based on commit: $GIT_COMMIT"
```

可以在 Compose 文件中的 `build` 键下设置 `args` 以定义 `GIT_COMMIT`。`args` 可以设置为映射或列表：

```yml
build:
  context: .
  args:
    GIT_COMMIT: cdc3b19
```

```yml
build:
  context: .
  args:
    - GIT_COMMIT=cdc3b19
```

在指定构建参数时可以省略值，在这种情况下，其构建时的值必须通过用户交互获得，否则在构建 Docker 镜像时不会设置构建参数。

```yml
args:
  - GIT_COMMIT
```

### `cache_from`

`cache_from` 定义镜像构建器应用于缓存解析的源列表。

缓存位置语法遵循全局格式 `[NAME|type=TYPE[,KEY=VALUE]]`。简单的 `NAME` 实际上是 `type=registry,ref=NAME` 的快捷表示法。

Compose Build 实现可能支持自定义类型，Compose 规范定义了必须支持的规范类型：

- `registry`：从由键 `ref` 设置的 OCI 镜像检索构建缓存

```yml
build:
  context: .
  cache_from:
    - alpine:latest
    - type=local,src=path/to/cache
    - type=gha
```

不支持的缓存会被忽略，不会阻止您构建镜像。

### `cache_to`

`cache_to` 定义用于与未来构建共享构建缓存的导出位置列表。

```yml
build:
  context: .
  cache_to:
    - user/app:cache
    - type=local,dest=path/to/cache
```

缓存目标使用与 [`cache_from`](#cache_from) 定义的相同 `type=TYPE[,KEY=VALUE]` 语法。

不支持的缓存会被忽略，不会阻止您构建镜像。

### `context`

`context` 定义包含 Dockerfile 的目录路径或 Git 仓库的 URL。

当提供的值是相对路径时，它被解释为相对于项目目录。
Compose 会警告您用于定义构建上下文的绝对路径，因为这会阻止 Compose 文件可移植。

```yml
build:
  context: ./dir
```

```yml
services:
  webapp:
    build: https://github.com/mycompany/webapp.git
```

如果未明确设置，`context` 默认为项目目录（`.`）。

### `dockerfile`

`dockerfile` 设置备用 Dockerfile。相对路径从构建上下文解析。
Compose 会警告您用于定义 Dockerfile 的绝对路径，因为它会阻止 Compose 文件可移植。

当设置时，不允许使用 `dockerfile_inline` 属性，Compose 拒绝同时设置两者的任何 Compose 文件。

```yml
build:
  context: .
  dockerfile: webapp.Dockerfile
```

### `dockerfile_inline`

`dockerfile_inline` 将 Dockerfile 内容定义为 Compose 文件中的内联字符串。设置时，不允许使用 `dockerfile` 属性，Compose 拒绝同时设置两者的任何 Compose 文件。

建议使用 YAML 多行字符串语法来定义 Dockerfile 内容：

```yml
build:
  context: .
  dockerfile_inline: |
    FROM baseimage
    RUN some command
```

### `entitlements`

`entitlements` 定义在构建期间允许的额外特权权限。

```yaml
entitlements:
  - network.host
  - security.insecure
```

### `extra_hosts`

`extra_hosts` 在构建时添加主机名映射。使用与 [`extra_hosts`](/reference/compose-file/container-spec#extra_hosts) 相同的语法。

```yml
extra_hosts:
  - "somehost=162.242.195.82"
  - "otherhost=50.31.209.229"
  - "myhostv6=::1"
```

IPv6 地址可以用方括号括起来，例如：

```yml
extra_hosts:
  - "myhostv6=[::1]"
```

首选分隔符 `=`，但也可以使用 `:`。在 Docker Compose 版本 [2.24.1](https://github.com/docker/compose/releases/tag/v2.24.1) 中引入。例如：

```yml
extra_hosts:
  - "somehost:162.242.195.82"
  - "myhostv6:::1"
```

Compose 在容器的网络配置中使用 IP 地址和主机名创建匹配条目，这意味着对于 Linux，`/etc/hosts` 将获得额外的行：

```text
162.242.195.82  somehost
50.31.209.229   otherhost
::1             myhostv6
```

### `isolation`

`isolation` 指定构建的容器隔离技术。与 [isolation](/reference/compose-file/container-spec#isolation) 一样，支持的值是特定于平台的。

### `labels`

`labels` 向生成的镜像添加元数据。`labels` 可以设置为数组或映射。

建议使用反向 DNS 表示法，以防止标签与其他软件冲突。

```yml
build:
  context: .
  labels:
    com.example.description: "Accounting webapp"
    com.example.department: "Finance"
    com.example.label-with-empty-value: ""
```

```yml
build:
  context: .
  labels:
    - "com.example.description=Accounting webapp"
    - "com.example.department=Finance"
    - "com.example.label-with-empty-value"
```

### `network`

设置构建期间 `RUN` 指令的网络模式。这与 [`docker build --network`](/reference/cli/docker/buildx/build#network) 相同。
它不是顶级 [`networks`](/reference/compose-file/networks) 键中的 Compose 网络。

值是模式（`default`、`none` 或 `host`），而不是网络名称：

```yaml
build:
  context: .
  network: host
```

使用 `none` 在构建期间禁用网络：

```yaml
build:
  context: .
  network: none
```

### `no_cache`

`no_cache` 禁用镜像构建器缓存，并强制从源代码对所有镜像层进行完全重建。这仅适用于 Dockerfile 中声明的层，只要注册表上的标签已更新，就可以从本地镜像存储中检索引用的镜像（请参阅 [pull](#pull)）。

### `platforms`

`platforms` 定义目标[平台](/reference/compose-file/container-spec#platform)列表。

```yml
build:
  context: "."
  platforms:
    - "linux/amd64"
    - "linux/arm64"
```

当省略 `platforms` 属性时，Compose 在默认构建目标平台列表中包含服务的平台。

当定义了 `platforms` 属性时，Compose 会包含服务的平台，否则用户将无法运行他们构建的镜像。

Compose 在以下情况下报告错误：

- 当列表包含多个平台但实现无法存储多平台镜像时。
- 当列表包含不支持的平台时。

  ```yml
  build:
    context: "."
    platforms:
      - "linux/amd64"
      - "unsupported/unsupported"
  ```

- 当列表非空且不包含服务的平台时。

  ```yml
  services:
    frontend:
      platform: "linux/amd64"
      build:
        context: "."
        platforms:
          - "linux/arm64"
  ```

### `privileged`

`privileged` 配置服务镜像以提升的权限进行构建。支持和实际影响是特定于平台的。

```yml
build:
  context: .
  privileged: true
```

### `provenance`

`provenance` 配置构建器向发布的镜像添加[来源证明](https://slsa.dev/provenance/v0.2#schema)。

该值可以是启用/禁用来源证明的布尔值，也可以是设置来源配置的 key=value 字符串。您可以使用它通过设置 `mode` 参数来选择要包含在来源证明中的详细程度。

```yaml
build:
  context: .
  provenance: true
```

```yaml
build:
  context: .
  provenance: mode=max
```

### `pull`

`pull` 要求镜像构建器拉取引用的镜像（`FROM` Dockerfile 指令），即使这些镜像已在本地镜像存储中可用。

### `sbom`

`sbom` 配置构建器向发布的镜像添加[来源证明](https://slsa.dev/provenance/v0.2#schema)。
该值可以是启用/禁用 sbom 证明的布尔值，也可以是设置 SBOM 生成器配置的 key=value 字符串。这允许您选择替代的 SBOM 生成器镜像（请参阅 https://github.com/moby/buildkit/blob/master/docs/attestations/sbom-protocol.md）

```yaml
build:
  context: .
  sbom: true
```

```yaml
build:
  context: .
  sbom: generator=docker/scout-sbom-indexer:latest # 使用替代的 SBOM 生成器
```

### `secrets`

`secrets` 授予对按服务构建基础上由 [secrets](/reference/compose-file/container-spec#secrets) 定义的敏感数据的访问权限。支持两种不同的语法变体：短语法和长语法。

如果密钥未在此 Compose 文件的 [`secrets`](/reference/compose-file/secrets) 部分中定义，Compose 会报告错误。

#### 短语法

短语法变体仅指定密钥名称。这授予容器对密钥的访问权限，并将其作为只读挂载到容器中的 `/run/secrets/<secret_name>`。源名称和目标挂载点都设置为密钥名称。

以下示例使用短语法授予 `frontend` 服务的构建对 `server-certificate` 密钥的访问权限。`server-certificate` 的值设置为文件 `./server.cert` 的内容。

```yml
services:
  frontend:
    build:
      context: .
      secrets:
        - server-certificate
secrets:
  server-certificate:
    file: ./server.cert
```

#### 长语法

长语法在如何在服务的容器中创建密钥方面提供了更多粒度。

- `source`：密钥在平台上存在的名称。
- `target`：在 Dockerfile 中声明的密钥的 ID。如果未指定，则默认为 `source`。
- `uid` 和 `gid`：拥有服务任务容器中 `/run/secrets/` 内文件的数字 uid 或 gid。默认值为 `USER`。
- `mode`：在服务任务容器中挂载到 `/run/secrets/` 的文件的[权限](https://wintelguy.com/permissions-calc.pl)，以八进制表示法表示。
  默认值为世界可读权限（模式 `0444`）。
  如果设置，必须忽略可写位。可以设置可执行位。

以下示例将 `server-certificate` 密钥文件的名称在容器中设置为 `server.crt`，将模式设置为 `0440`（组可读），并将用户和组设置为 `103`。`server-certificate` 密钥的值由平台通过查找提供，密钥生命周期不直接由 Compose 管理。

```yml
services:
  frontend:
    build:
      context: .
      secrets:
        - source: server-certificate
          target: cert # Dockerfile 中的密钥 ID
          uid: "103"
          gid: "103"
          mode: 0440
secrets:
  server-certificate:
    external: true
```

```dockerfile
# Dockerfile
FROM nginx
RUN --mount=type=secret,id=cert,required=true,target=/root/cert ...
```

服务构建可以被授予对多个密钥的访问权限。密钥的长语法和短语法可以在同一 Compose 文件中使用。在顶级 `secrets` 中定义密钥并不意味着授予任何服务构建对其的访问权限。
此类授予必须在服务规范中作为 [secrets](/reference/compose-file/container-spec#secrets) 服务元素明确声明。

### `ssh`

`ssh` 定义镜像构建器在镜像构建期间应使用的 SSH 身份验证（例如，克隆私有仓库）。

`ssh` 属性语法可以是：

- `default`：让构建器连接到 SSH 代理。
- `ID=path`：ID 和相关路径的键/值定义。它可以是 [PEM](https://en.wikipedia.org/wiki/Privacy-Enhanced_Mail) 文件或 ssh-agent 套接字的路径。

```yaml
build:
  context: .
  ssh:
    - default # 挂载默认 SSH 代理
```

或

```yaml
build:
  context: .
  ssh: ["default"] # 挂载默认 SSH 代理
```

使用自定义 id `myproject` 和本地 SSH 密钥的路径：

```yaml
build:
  context: .
  ssh:
    - myproject=~/.ssh/myproject.pem
```

然后，镜像构建器可以依靠此在构建期间挂载 SSH 密钥。

例如，[SSH 挂载](https://github.com/moby/buildkit/blob/master/frontend/dockerfile/docs/reference.md#run---mounttypessh)可用于挂载由 ID 设置的 SSH 密钥并访问受保护的资源：

```console
RUN --mount=type=ssh,id=myproject git clone ...
```

### `shm_size`

`shm_size` 设置为构建 Docker 镜像分配的共享内存（Linux 上的 `/dev/shm` 分区）的大小。指定为表示字节数的整数值或表示[字节值](/reference/compose-file/extension#specifying-byte-values)的字符串。

```yml
build:
  context: .
  shm_size: "2gb"
```

```yaml
build:
  context: .
  shm_size: 10000000
```

### `tags`

`tags` 定义必须与构建镜像关联的标签映射列表。此列表是对[服务部分中定义的 `image` 属性](/reference/compose-file/container-spec#image)的补充

```yml
tags:
  - "myimage:mytag"
  - "registry/username/myrepos:my-other-tag"
```

### `target`

`target` 定义要构建的阶段，如多阶段 `Dockerfile` 中定义的那样。

```yml
build:
  context: .
  target: prod
```

### `ulimits`

`ulimits` 覆盖容器的默认 `ulimits`。它可以指定为单个限制的整数，也可以指定为软/硬限制的映射。

```yml
services:
  frontend:
    build:
      context: .
      ulimits:
        nproc: 65535
        nofile:
          soft: 20000
          hard: 40000
```
