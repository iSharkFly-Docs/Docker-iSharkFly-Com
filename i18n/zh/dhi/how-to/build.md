---
title: 创建和构建 Docker 强化镜像
description: 了解如何编写 DHI 定义文件并从声明式 YAML 模式构建您自己的 Docker 强化镜像。
---

# 创建和构建 Docker 强化镜像

Docker 强化镜像（DHI）是从声明式 YAML 定义文件构建的，而不是传统的 Dockerfile。单个 YAML 文件精确描述了镜像中包含的内容：软件包、用户、环境变量、入口点和元数据。DHI 构建系统生成一个仅包含所需软件包的签名镜像，并附带软件物料清单（SBOM）和 SLSA 构建 Level 3 来源证明。

本页说明如何编写 DHI 定义文件、在本地构建镜像，以及使用高级模式，如构建阶段、第三方仓库、文件路径和 dev 变体。

> [!IMPORTANT]
>
> DHI 构建系统从 `dhi.io` 拉取基础镜像和构建工具，因此您必须在构建定义文件之前对该注册表进行身份验证。登录时使用您的 Docker ID 凭据（与用于 Docker Hub 的用户名和密码相同）。
>
> 运行 `docker login dhi.io` 进行身份验证。

## DHI 构建与 Dockerfile 的区别

Dockerfile 是一系列命令式指令：`RUN`、`COPY`、`FROM`。DHI 定义文件是声明式规范。您描述镜像的期望状态，构建系统会确定如何生成它。

每个 DHI 定义都以语法指令开始，该指令告诉 BuildKit 使用哪个 DHI 构建前端。前端是解析和处理 YAML 定义的组件，而不是默认的 Dockerfile 解析器：

```yaml
# syntax=dhi.io/build:2-alpine3.23
```

前端版本对应于基础发行版：

| 发行版              | 语法指令                                   |
|--------------------|------------------------------------------|
| Alpine 3.22         | `# syntax=dhi.io/build:2-alpine3.22`  |
| Alpine 3.23         | `# syntax=dhi.io/build:2-alpine3.23`  |
| Alpine 3.24         | `# syntax=dhi.io/build:2-alpine3.24`  |
| Debian 12 (Bookworm)| `# syntax=dhi.io/build:2-debian12`    |
| Debian 13 (Trixie)  | `# syntax=dhi.io/build:2-debian13`    |

DHI 构建系统读取 YAML，从指定的仓库解析软件包，组装文件系统，创建用户账户，设置元数据，并生成签名的 OCI 镜像。

## 探索目录以供参考

[DHI 目录仓库](https://github.com/docker-hardened-images/catalog) 是 Apache 2.0 许可证下的开源项目，包含每个官方镜像定义。研究现有定义是学习不同镜像类型的 YAML 模式的最佳方式。

目录遵循此目录结构：

```text
catalog/
├── image/
│   ├── alpine-base/
│   │   ├── alpine-3.23/
│   │   │   ├── 3.23.yaml            # runtime 变体
│   │   │   └── 3.23-dev.yaml        # dev 变体
│   │   ├── guides.md
│   │   ├── info.yaml
│   │   ├── logo.svg
│   │   └── overview.md
│   ├── nginx/
│   │   ├── alpine-3.22/
│   │   ├── alpine-3.23/
│   │   │   ├── mainline.yaml
│   │   │   ├── mainline-dev.yaml
│   │   │   ├── stable.yaml
│   │   │   └── stable-dev.yaml
│   │   ├── debian-12/
│   │   ├── debian-13/
│   │   ├── bin/
│   │   ├── guides.md
│   │   ├── info.yaml
│   │   ├── logo.svg
│   │   └── overview.md
│   └── redis/
│       ├── debian-13/
│       │   ├── 8.0.yaml              # runtime
│       │   ├── 8.0-dev.yaml          # dev
│       │   ├── 8.0-compat.yaml       # compat runtime
│       │   └── 8.0-compat-dev.yaml   # compat dev
│       ├── guides.md
│       ├── info.yaml
│       ├── logo.svg
│       └── overview.md
├── chart/
└── package/
```

每个镜像按发行版组织其变体。镜像支持多种变体类型：

- `runtime` 变体最小化，通常以非 root 用户身份运行。
- `dev` 变体添加了 shell、包管理器和开发工具。
- 兼容性变体添加了常见的 shell 工具，如 `bash`、`coreutils`、`grep` 和 `sed`，用于现有工作流程。兼容性镜像在 `runtime` 或 `dev` 变体旁边使用 `flavor: compat` 字段。
- 兼容性-dev 变体将兼容性软件包与 dev 工具结合在一起。

某些镜像还支持其他风格，如 `sfw`（软件框架）变体。请参阅目录以获取每个镜像可用变体的完整列表。

## 试试看：构建目录镜像

在编写自己的定义之前，请尝试直接从 GitHub 构建现有的目录镜像：

```console
$ docker buildx build \
    https://raw.githubusercontent.com/docker-hardened-images/catalog/refs/heads/main/image/alpine-base/alpine-3.23/3.23.yaml \
    --sbom=generator=dhi.io/scout-sbom-indexer:1 \
    --provenance=1 \
    --tag my-alpine-base:3.23 \
    --load
```

这会直接从 GitHub 下载定义文件并在本地构建它。构建完成后，验证镜像：

```console
$ docker images my-alpine-base
```

要修改镜像，请克隆目录并在本地编辑 YAML 文件：

```console
$ git clone https://github.com/docker-hardened-images/catalog.git
$ cd catalog
```

## YAML 模式参考

以下部分描述 DHI 定义文件中可用的字段。

### 必需字段

每个定义都必须包含这些顶级字段：

| 字段       | 描述                                                         |
|-------------|---------------------------------------------------------------------|
| `name`      | 镜像的可读名称。                                  |
| `image`     | 完整的注册表路径，如 `dhi.io/my-image`。                      |
| `variant`   | 镜像变体类型：`runtime` 或 `dev`。                             |
| `tags`      | 镜像标签列表。                                                 |
| `platforms`  | 目标架构，如 `linux/amd64` 和 `linux/arm64`。     |
| `contents`  | 要安装的软件包仓库和软件包。                       |

### 镜像元数据

这些字段向镜像添加元数据：

| 字段         | 描述                                                       |
|---------------|-------------------------------------------------------------------|
| `os-release`  | 定义镜像内的 `/etc/os-release` 内容。          |
| `annotations` | OCI 镜像注释，如描述和许可证。            |
| `dates`       | 发布日期和生命周期结束日期。                                |
| `vars`        | 用于模板化的构建时变量。                              |
| `flavor`      | 镜像风格修饰符，如用于兼容性镜像的 `compat`。|

### 容器配置

这些字段控制容器的运行方式：

| 字段         | 描述                                                       |
|---------------|-------------------------------------------------------------------|
| `accounts`    | 用户、组和 `run-as` 用户。                             |
| `environment` | 环境变量。                                            |
| `entrypoint`  | 容器入口点命令。                                     |
| `cmd`         | 默认命令参数。                                        |
| `work-dir`    | 容器内的工作目录。                           |
| `volumes`     | 卷挂载点。                                              |
| `ports`       | 暴露的网络端口。                                            |
| `paths`       | 要创建的目录、文件和符号链接。                       |

### 高级字段

这些字段支持更复杂的构建模式：

| 字段                | 描述                                                  |
|----------------------|--------------------------------------------------------------|
| `contents.builds`    | 带有 shell 管道的构建阶段。                           |
| `contents.keyring`   | 第三方软件包仓库的签名密钥。           |
| `contents.artifacts` | 要包含的预构建 OCI 工件。                          |
| `contents.mappings`  | 用于 SBOM 准确性的软件包 URL（purl）映射。               |
| `contents.files`     | 从 Git URL 获取的带有校验和的源文件。            |

## 创建最小镜像

从最简单的定义开始：一个带有非 root 用户的 Alpine 基础镜像。

为您的项目创建一个目录并添加一个名为 `base.yaml` 的文件：

```yaml
# syntax=dhi.io/build:2-alpine3.23

name: My Base Image
image: my-registry/my-base
variant: runtime
tags:
  - "1.0.0"
  - "1.0"
platforms:
  - linux/amd64
  - linux/arm64

contents:
  repositories:
    - https://dl-cdn.alpinelinux.org/alpine/v3.23/main
    - https://dl-cdn.alpinelinux.org/alpine/v3.23/community
  packages:
    - alpine-baselayout-data
    - busybox
    - ca-certificates-bundle

accounts:
  run-as: nonroot
  users:
    - name: nonroot
      uid: 65532
      gid: 65532
  groups:
    - name: nonroot
      gid: 65532
      members:
        - nonroot

os-release:
  name: Docker Hardened Images (Alpine)
  id: alpine
  version-id: "3.23"
  pretty-name: My Hardened Image
  home-url: https://docker.com/products/hardened-images/
  bug-report-url: https://docker.com/support/

environment:
  SSL_CERT_FILE: /etc/ssl/certs/ca-certificates.crt

annotations:
  org.opencontainers.image.description: A minimal Alpine base image

cmd:
  - /bin/sh
```

在此定义中：

- `contents.repositories` 使用 Alpine 软件包镜像的完整 URL。
- `contents.packages` 列出确切的 Alpine 软件包名称。
- `accounts` 块创建一个 `nonroot` 用户（UID 65532）并将其设置为容器的默认用户。
- `os-release` 块定义了 `/etc/os-release` 中出现的内容。始终在 `home-url` 旁边包含 `bug-report-url`。
- `annotations` 块添加了在注册表和 Docker Scout 报告中可见的 OCI 元数据。

构建镜像：

```console
$ docker buildx build . -f base.yaml \
    --sbom=generator=dhi.io/scout-sbom-indexer:1 \
    --provenance=1 \
    --tag my-base:latest \
    --load
```
> [!NOTE]
>
> 规范文件中的 `tags` 字段定义镜像元数据（嵌入在镜像清单中的变体和版本标签）。CLI 上的 `--tag` 标志设置用于推送或加载镜像的 OCI 镜像引用。这些服务于不同的目的 - 规范文件标签描述*镜像是什么*，而 CLI 标签确定*它存储在哪里*。

## 使用带有第三方仓库的 Debian 基础

对于需要 Debian 软件包或第三方 APT 仓库的应用程序，请使用 Debian 语法指令。以下示例从官方 Redis APT 仓库构建 Redis 镜像。

创建一个名为 `redis.yaml` 的文件：

```yaml
# syntax=dhi.io/build:2-debian13

name: Redis 8.0.x
image: my-registry/my-redis
variant: runtime
tags:
  - "8.0"
  - "8.0.5"
platforms:
  - linux/amd64
  - linux/arm64

contents:
  repositories:
    - deb [signed-by=/usr/share/keyrings/redis-archive-keyring.gpg] https://packages.redis.io/deb trixie main
  keyring:
    - https://packages.redis.io/gpg
  packages:
    - '!libelogind0'
    - '!mawk'
    - '!original-awk'
    - base-files
    - libpcre2-8-0
    - libssl3t64
    - libstdc++6
    - libsystemd0
    - redis=6:8.0.5-1rl1~trixie1
    - redis-server=6:8.0.5-1rl1~trixie1
    - redis-tools=6:8.0.5-1rl1~trixie1
    - tini
  mappings:
    redis: pkg:deb/redis/redis@6:8.0.5-1rl1~trixie1?os_name=debian&os_version=13
    redis-server: pkg:deb/redis/redis-server@6:8.0.5-1rl1~trixie1?os_name=debian&os_version=13
    redis-tools: pkg:deb/redis/redis-tools@6:8.0.5-1rl1~trixie1?os_name=debian&os_version=13

accounts:
  run-as: nonroot
  users:
    - name: nonroot
      uid: 65532
      gid: 65532
  groups:
    - name: nonroot
      gid: 65532
      members:
        - nonroot

os-release:
  name: Docker Hardened Images (Debian)
  id: debian
  version-id: "13"
  version-codename: trixie
  pretty-name: Docker Hardened Images/Debian GNU/Linux 13 (trixie)
  home-url: https://docker.com/products/hardened-images/
  bug-report-url: https://docker.com/support/

work-dir: /data

environment:
  REDIS_VERSION: 8.0.5

annotations:
  org.opencontainers.image.description: A minimal Redis image
  org.opencontainers.image.licenses: AGPL-3.0-only

entrypoint:
  - /usr/bin/tini
  - --

cmd:
  - redis-server
  - /etc/redis/redis.conf
  - --include
  - /etc/redis/conf.d/*.conf
```

此示例引入了几个模式：

- **第三方仓库**：`repositories` 字段使用 Debian `deb [signed-by=...] URL suite component` 格式用于 APT 源。
- **密钥环**：`keyring` 字段下载用于验证来自第三方仓库的软件包的 GPG 密钥。
- **软件包排除**：在软件包名称前加上 `!` 以明确排除它。这可以防止安装不需要的依赖项。在这种情况下，`!libelogind0`、`!mawk` 和 `!original-awk` 被排除。
- **Debian 版本固定**：使用完整的 epoch 格式，`redis-server=6:8.0.5-1rl1~trixie1`，固定确切的软件包版本。
- **SBOM 映射**：`mappings` 字段提供软件包 URL（purl）元数据，以便 Docker Scout 可以准确识别 SBOM 中的软件。
- **Init 进程**：`entrypoint` 使用 `tini` 作为轻量级 init 进程（PID 1）来处理信号转发和僵尸进程回收。
- **配置包含**：`cmd` 使用 `--include /etc/redis/conf.d/*.conf`，以便在启动时加载 `paths` 部分中创建的配置文件。

## 创建路径

使用 `paths` 字段在镜像内创建目录、带有内联内容的文件和符号链接。以下示例使用操作所需的路径扩展 Redis 定义：

```yaml
paths:
  - type: directory
    path: /var/lib/redis
    uid: 65532
    gid: 65532
    mode: "0755"
  - type: directory
    path: /var/log/redis
    uid: 65532
    gid: 65532
    mode: "0755"
  - type: directory
    path: /run/redis/
    uid: 65532
    gid: 65532
    mode: "0755"
  - type: directory
    path: /data
    uid: 65532
    gid: 65532
    mode: "0755"
  - type: file
    path: /etc/redis/conf.d/docker.conf
    content: |
      daemonize no
      bind 0.0.0.0 -::1
      logfile ""
    uid: 0
    gid: 0
    mode: "0555"
  - type: symlink
    path: /usr/bin/redis-sentinel
    uid: 0
    gid: 0
    source: /usr/bin/redis-check-rdb
```

有三种路径类型可用：

| 类型        | 必需字段                  | 描述                          |
|-------------|----------------------------------|--------------------------------------|
| `directory` | `path`, `uid`, `gid`, `mode`     | 创建一个空目录。          |
| `file`      | `path`, `content`, `uid`, `gid`, `mode` | 创建一个带有内联内容的文件。 |
| `symlink`   | `path`, `source`, `uid`, `gid`   | 创建一个符号链接。             |

`mode` 字段使用八进制权限位的字符串表示，例如 `"0755"` 表示所有者的读-写-执行权限，或 `"0555"` 表示所有人的读-执行权限。请注意，`file` 类型支持使用 YAML 多行字符串的内联 `content`。

## 添加构建阶段

对于在构建期间需要运行 shell 命令的镜像，例如配置文件、创建符号链接或调整权限，请使用 `contents.builds` 字段。每个构建阶段都有自己的软件包、命名步骤的管道和输出映射。

以下示例在构建期间配置 Nginx 以在非特权端口上运行并禁用服务器令牌：

```yaml
# syntax=dhi.io/build:2-alpine3.23

name: Nginx mainline
image: my-registry/my-nginx
variant: runtime
tags:
  - "1.29"
platforms:
  - linux/amd64
  - linux/arm64

contents:
  repositories:
    - https://dl-cdn.alpinelinux.org/alpine/v3.23/main
    - https://dl-cdn.alpinelinux.org/alpine/v3.23/community
    - http://nginx.org/packages/mainline/alpine/v3.23/main
  keyring:
    - https://nginx.org/keys/nginx_signing.rsa.pub
  packages:
    - alpine-baselayout-data
    - busybox
    - musl-utils
    - nginx=1.29.5-r1
  builds:
    - name: nginx
      contents:
        repositories:
          - https://dl-cdn.alpinelinux.org/alpine/v3.23/main
          - https://dl-cdn.alpinelinux.org/alpine/v3.23/community
          - http://nginx.org/packages/mainline/alpine/v3.23/main
        keyring:
          - https://nginx.org/keys/nginx_signing.rsa.pub
        packages:
          - alpine-baselayout-data
          - bash
          - musl-utils
          - nginx=1.29.5-r1
      pipeline:
        - name: install
          runs: |
            set -eux -o pipefail

            ln -sf /dev/stdout /var/log/nginx/access.log
            ln -sf /dev/stderr /var/log/nginx/error.log

            sed -i "s,listen       80;,listen       8080;," /etc/nginx/conf.d/default.conf
            sed -i "/user  nginx;/d" /etc/nginx/nginx.conf
            sed -i "s,pid        /run/nginx.pid;,pid        /var/run/nginx.pid;," /etc/nginx/nginx.conf
            sed -i '/^http {$/a\    server_tokens off;' /etc/nginx/nginx.conf

            chown -R 65532:65532 /var/cache/nginx
            chmod -R g+w /var/cache/nginx
            chown -R 65532:65532 /etc/nginx
            chmod -R g+w /etc/nginx
            chown -R 65532:65532 /run
            chown -R 65532:65532 /run/lock
            chown -R 65532:65532 /var/run
            chown -R 65532:65532 /var/log/nginx
      outputs:
        - source: /
          target: /
          uid: 0
          gid: 0
          diff: true

accounts:
  run-as: nginx
  users:
    - name: nginx
      uid: 65532
      gid: 65532
  groups:
    - name: nginx
      gid: 65532
      members:
        - nginx
    - name: www-data
      gid: 82

os-release:
  name: Docker Hardened Images (Alpine)
  id: alpine
  version-id: "3.23"
  pretty-name: Docker Hardened Images/Alpine Linux v3.23
  home-url: https://docker.com/products/hardened-images/
  bug-report-url: https://docker.com/support/

environment:
  NGINX_VERSION: 1.29.5-r1

annotations:
  org.opencontainers.image.description: A minimal Nginx image
  org.opencontainers.image.licenses: BSD-2-Clause

entrypoint:
  - nginx

cmd:
  - -g
  - daemon off;

ports:
  - 8080/tcp
```

此定义中的关键模式：

| 元素     | 描述                                                                |
|-------------|----------------------------------------------------------------------------|
| `contents`  | 每个构建阶段都有自己的 `contents` 部分。包括仅在构建期间需要的软件包，如 `bash`。 |
| `pipeline`  | 包含运行 shell 命令的命名步骤。始终使用 `set -eux -o pipefail` 启动脚本。 |
| `outputs`   | 将结果从构建阶段复制到最终镜像。设置 `diff: true` 仅复制更改的文件，保持镜像最小化。 |
| `accounts`  | Nginx 使用专用的 `nginx` 用户（UID 65532）而不是 `nonroot`。还创建了 `www-data` 组（GID 82）以实现 Web 服务器兼容性。 |
| `musl-utils` | 对于基于 Alpine 的 Nginx 镜像，主软件包和构建软件包中都需要。 |

## 使用 OCI 工件作为软件包源

您可以从 DHI 软件包工件中拉取预构建的二进制文件，而不是从 Alpine 或 Debian 仓库安装软件包。这就是目录构建 Python 和 Node.js 等镜像的方式 - 运行时是单独编译的，并作为 OCI 工件发布，然后在镜像定义中通过摘要引用。

在 `contents` 下添加 `artifacts` 字段：

```yaml
contents:
  repositories:
    - https://dl-cdn.alpinelinux.org/alpine/v3.23/main
    - https://dl-cdn.alpinelinux.org/alpine/v3.23/community
  packages:
    - alpine-baselayout-data
    - bzip2
    - ca-certificates-bundle
    - expat
    - gdbm
    - libffi
    - mpdecimal
    - musl
    - ncurses
    - openssl
    - readline
    - sqlite-libs
    - tzdata
    - zlib
  artifacts:
    - name: dhi.io/pkg-python:3.13.12-alpine3.23@sha256:052b3b915055006a27c42470eed5c65d7ee92d2c3de47ecaedcc6bbd36077b95
      includes:
        - opt/**
      uid: 0
      gid: 0
```

| 字段      | 描述                                                                  |
|------------|------------------------------------------------------------------------------|
| `name`     | 带有摘要固定的完整 OCI 引用。为了可重现性，始终使用 `@sha256:`。 |
| `includes` | 从工件中提取的文件的 Glob 模式。路径从文件系统根解析；`opt/**` 包括 `/opt` 路径下的所有内容。 |
| `excludes` | 要跳过的文件的 Glob 模式。用于删除头文件、文档或未使用的二进制文件。 |
| `uid`, `gid` | 提取文件的所有权。                                             |

可用的 DHI 软件包在目录仓库的 [`package/`](https://github.com/docker-hardened-images/catalog/tree/main/package) 目录中。

## 创建 dev 变体

镜像的 dev 变体添加了 shell、包管理器和开发工具。这对于调试和用作多阶段工作流程中的构建阶段很有用。

要创建 dev 变体，请更改 `variant` 字段并启用 root 访问：

```yaml
# syntax=dhi.io/build:2-alpine3.23

name: Alpine 3.23 Base (dev)
image: my-registry/my-base
variant: dev
tags:
  - "1.0-dev"
platforms:
  - linux/amd64
  - linux/arm64

contents:
  repositories:
    - https://dl-cdn.alpinelinux.org/alpine/v3.23/main
    - https://dl-cdn.alpinelinux.org/alpine/v3.23/community
  packages:
    - alpine-baselayout-data
    - apk-tools
    - busybox
    - ca-certificates-bundle

accounts:
  root: true
  run-as: root
  users:
    - name: nonroot
      uid: 65532
      gid: 65532
  groups:
    - name: nonroot
      gid: 65532
      members:
        - nonroot

os-release:
  name: Docker Hardened Images (Alpine)
  id: alpine
  version-id: "3.23"
  pretty-name: Docker Hardened Images/Alpine Linux v3.23
  home-url: https://docker.com/products/hardened-images/
  bug-report-url: https://docker.com/support/

environment:
  SSL_CERT_FILE: /etc/ssl/certs/ca-certificates.crt

annotations:
  org.opencontainers.image.description: A minimal Alpine base image

cmd:
  - /bin/sh
```

与 runtime 变体的主要区别：

- `variant: dev` 而不是 `variant: runtime`。
- `accounts.root: true` 启用 root 账户。
- `run-as: root` 将 root 设置为默认用户。
- `apk-tools` 被添加到软件包中，为镜像提供包管理器。
- `nonroot` 用户仍然被定义，以便应用程序可以在运行时切换到非特权用户。

对于基于 Debian 的 dev 变体，添加 `apt` 而不是 `apk-tools`，并包含 `DEBIAN_FRONTEND: noninteractive` 环境变量。

## 创建兼容性变体

兼容性变体包括常见的 shell 工具，用于期望标准 Linux 用户区的脚本和自动化工具。兼容性镜像使用 `flavor` 字段：

```yaml
variant: runtime
flavor: compat
```

兼容性变体在应用程序软件包旁边添加了诸如 `bash`、`coreutils`、`findutils`、`grep`、`hostname`、`openssl`、`procps` 和 `sed` 等软件包。兼容性-dev 变体结合了兼容性软件包和 dev 工具：

```yaml
variant: dev
flavor: compat
```

请参阅目录中的 Redis 兼容性镜像，了解兼容性模式的完整示例。

## 设置端口和卷

使用 `ports` 字段声明容器暴露的端口。当容器以非 root 用户身份运行时，始终使用非特权端口（高于 1024）。

```yaml
ports:
  - 8080/tcp
```

使用 `volumes` 字段声明卷挂载点：

```yaml
volumes:
  - /data
```

## 设置注释

OCI 注释向镜像添加机器可读的元数据。使用 `annotations` 字段：

```yaml
annotations:
  org.opencontainers.image.description: A minimal hardened application image
  org.opencontainers.image.licenses: Apache-2.0
```

这些注释出现在 Docker Scout 报告和容器注册表界面中。

## 构建和验证

### 构建镜像

为本地测试构建单平台镜像：

```console
$ docker buildx build . -f my-image.yaml \
    --sbom=generator=dhi.io/scout-sbom-indexer:1 \
    --provenance=1 \
    --tag my-image:latest \
    --load
```

### 检查 SBOM

查看生成的软件物料清单：

```console
$ docker scout sbom my-image:latest
```

### 扫描漏洞

根据已知的 CVE 数据库检查镜像：

```console
$ docker scout cves my-image:latest
```

### 与非强化镜像比较

衡量与等效非强化镜像的安全改进：

```console
$ docker scout compare my-image:latest \
    --to <non-hardened-equivalent>:<tag> \
    --platform linux/amd64
```

将 `<non-hardened-equivalent>` 替换为您要比较的 Docker 官方镜像或社区镜像。

### 使用 Docker Debug 检查

验证 os-release 和入口点配置：

```console
$ docker debug my-image:latest
```

输出显示从您的 `os-release` 配置检测到的发行版名称并运行入口点检查。

## 推送到注册表

标记并将镜像推送到您的容器注册表：

```console
$ docker tag my-image:latest <your-namespace>/my-image:latest
```

```console
$ docker push <your-namespace>/my-image:latest
```

将 `<your-namespace>` 替换为您的 Docker Hub 用户名或组织命名空间。

## 为目录做出贡献

Docker 强化镜像是一个开源项目。您可以通过向 [目录仓库](https://github.com/docker-hardened-images/catalog) 提交拉取请求来贡献新的镜像定义或改进现有定义。

要贡献新镜像：

1. Fork 目录仓库。
2. 在 `image/` 下创建一个目录，遵循命名约定：`image/<image-name>/<distribution>/`。
3. 添加您的 YAML 定义文件（每个变体一个）。
4. 添加带有显示名称、描述和类别的 `info.yaml`。
5. 添加描述镜像的 `overview.md`。
6. 为镜像图标添加 `logo.svg`。
7. 添加带有使用文档的 `guides.md`。
8. 针对 `main` 分支打开拉取请求。

有关更多详细信息，请阅读目录仓库中的[贡献指南](https://github.com/docker-hardened-images/catalog/blob/main/CONTRIBUTING.md)。
