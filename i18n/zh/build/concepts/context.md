---
title: 构建上下文
description: 了解如何使用构建上下文从 Dockerfile 访问文件
---

# 构建上下文

`docker build` 和 `docker buildx build` 命令从 [Dockerfile](/reference/dockerfile) 和上下文构建 Docker 镜像。

## 什么是构建上下文?

构建上下文是您的构建可以访问的文件集合。传递给构建命令的位置参数指定您要用于构建的上下文:

```console
$ docker build [OPTIONS] PATH | URL | -
                         ^^^^^^^^^^^^^^
```

您可以将以下任何输入作为构建的上下文传递:

- 本地目录的相对或绝对路径
- Git 仓库、tarball 或纯文本文件的远程 URL
- 通过标准输入传送到 `docker build` 命令的纯文本文件或 tarball

### 文件系统上下文

当您的构建上下文是本地目录、远程 Git 仓库或 tar 文件时,那么它就成为构建器可以在构建期间访问的文件集合。诸如 `COPY` 和 `ADD` 之类的构建指令可以引用上下文中的任何文件和目录。

文件系统构建上下文是递归处理的:

- 当您指定本地目录或 tarball 时,所有子目录都包含在内
- 当您指定远程 Git 仓库时,仓库和所有子模块都包含在内

有关可以与构建一起使用的不同类型文件系统上下文的更多信息,请参阅:

- [本地文件](#local-context)
- [Git 仓库](#git-repositories)
- [远程 tarball](#remote-tarballs)

### 文本文件上下文

当您的构建上下文是纯文本文件时,构建器将该文件解释为 Dockerfile。使用这种方法,构建不使用文件系统上下文。

有关更多信息,请参阅[空构建上下文](#empty-context)。

## 本地上下文

要使用本地构建上下文,您可以为 `docker build` 命令指定相对或绝对文件路径。以下示例显示了使用当前目录 (`.`) 作为构建上下文的构建命令:

```console
$ docker build .
...
#16 [internal] load build context
#16 sha256:23ca2f94460dcbaf5b3c3edbaaa933281a4e0ea3d92fe295193e4df44dc68f85
#16 transferring context: 13.16MB 2.2s done
...
```

这使当前工作目录中的文件和目录对构建器可用。构建器在需要时从构建上下文加载它需要的文件。

您还可以通过将 tarball 内容传送到 `docker build` 命令来使用本地 tarball 作为构建上下文。请参阅 [Tarball](#local-tarballs)。

### 本地目录

考虑以下目录结构:

```text
.
├── index.ts
├── src/
├── Dockerfile
├── package.json
└── package-lock.json
```

如果您将此目录作为上下文传递,Dockerfile 指令可以在构建中引用和包含这些文件。

```dockerfile
# syntax=docker/dockerfile:1
FROM node:latest
WORKDIR /src
COPY package.json package-lock.json .
RUN npm ci
COPY index.ts src .
```

```console
$ docker build .
```

### 使用 stdin 中的 Dockerfile 的本地上下文

使用以下语法使用本地文件系统上的文件构建镜像,同时使用 stdin 中的 Dockerfile。

```console
$ docker build -f- <PATH>
```

该语法使用 -f(或 --file)选项来指定要使用的 Dockerfile,并使用连字符 (-) 作为文件名来指示 Docker 从 stdin 读取 Dockerfile。

以下示例使用当前目录 (.) 作为构建上下文,并使用通过 stdin 传递的 Dockerfile 使用 here-document 构建镜像。

```bash
# create a directory to work in
mkdir example
cd example

# create an example file
touch somefile.txt

# build an image using the current directory as context
# and a Dockerfile passed through stdin
docker build -t myimage:latest -f- . <<EOF
FROM busybox
COPY somefile.txt ./
RUN cat /somefile.txt
EOF
```

### 本地 tarball

当您将 tarball 传送到构建命令时,构建使用 tarball 的内容作为文件系统上下文。

例如,给定以下项目目录:

```text
.
├── Dockerfile
├── Makefile
├── README.md
├── main.c
├── scripts
├── src
└── test.Dockerfile
```

您可以创建目录的 tarball 并将其传送到构建以用作上下文:

```console
$ tar czf foo.tar.gz *
$ docker build - < foo.tar.gz
```

构建从 tarball 上下文解析 Dockerfile。您可以使用 `--file` 标志指定相对于 tarball 根目录的 Dockerfile 名称和位置。以下命令使用 tarball 中的 `test.Dockerfile` 进行构建:

```console
$ docker build --file test.Dockerfile - < foo.tar.gz
```

## 远程上下文

您可以将远程 Git 仓库、tarball 或纯文本文件的地址指定为构建上下文。

- 对于 Git 仓库,构建器会自动克隆仓库。请参阅 [Git 仓库](#git-repositories)。
- 对于 tarball,构建器会下载并提取 tarball 的内容。请参阅 [Tarball](#remote-tarballs)。

如果远程 tarball 是文本文件,构建器不会收到[文件系统上下文](#filesystem-contexts),而是假定远程文件是 Dockerfile。请参阅[空构建上下文](#empty-context)。

### Git 仓库

当您将指向 Git 仓库位置的 URL 作为参数传递给 `docker build` 时,构建器将仓库用作构建上下文。

构建器执行仓库的浅克隆,仅下载 HEAD 提交,而不是整个历史记录。

构建器递归克隆仓库及其包含的任何子模块。

```console
$ docker build https://github.com/user/myrepo.git
```

默认情况下,构建器克隆您指定的仓库的默认分支上的最新提交。

#### URL 片段

您可以在 Git 仓库地址后附加 URL 片段,以使构建器克隆仓库的特定分支、标签和子目录。

URL 片段的格式是 `#ref:dir`,其中:

- `ref` 是分支、标签或提交哈希的名称
- `dir` 是仓库内的子目录

例如,以下命令使用 `container` 分支以及该分支中的 `docker` 子目录作为构建上下文:

```console
$ docker build https://github.com/user/myrepo.git#container:docker
```

下表表示所有有效后缀及其构建上下文:

| 构建语法后缀 | 使用的提交 | 使用的构建上下文 |
| ------------------------------ | ----------------------------- | ------------------ |
| `myrepo.git`                   | `refs/heads/<default branch>` | `/`                |
| `myrepo.git#mytag`             | `refs/tags/mytag`             | `/`                |
| `myrepo.git#mybranch`          | `refs/heads/mybranch`         | `/`                |
| `myrepo.git#pull/42/head`      | `refs/pull/42/head`           | `/`                |
| `myrepo.git#:myfolder`         | `refs/heads/<default branch>` | `/myfolder`        |
| `myrepo.git#master:myfolder`   | `refs/heads/master`           | `/myfolder`        |
| `myrepo.git#mytag:myfolder`    | `refs/tags/mytag`             | `/myfolder`        |
| `myrepo.git#mybranch:myfolder` | `refs/heads/mybranch`         | `/myfolder`        |

当您在 URL 片段中使用提交哈希作为 `ref` 时,请使用完整的 40 字符 SHA-1 哈希。不支持短哈希,例如截断为 7 个字符的哈希。

```bash
# ✅ 以下有效:
docker build github.com/docker/buildx#d4f088e689b41353d74f1a0bfcd6d7c0b213aed2
# ❌ 以下无效,因为提交哈希被截断:
docker build github.com/docker/buildx#d4f088e
```

#### URL 查询

> **需要:** Docker Buildx [0.28.0](https://github.com/docker/buildx/releases/tag/v0.28.0) 及更高版本、Dockerfile [1.18.0](https://github.com/moby/buildkit/releases/tag/dockerfile%2F1.18.0) 及更高版本,以及 Docker Desktop [4.46.0](/desktop/release-notes#4460) 及更高版本

相比 [URL 片段](#url-fragments),URL 查询更加结构化且推荐使用:

```console
$ docker buildx build 'https://github.com/user/myrepo.git?branch=container&subdir=docker'
```

| 构建语法后缀 | 使用的提交 | 使用的构建上下文 |
| -------------------------------------------- | ----------------------------- | ------------------ |
| `myrepo.git`                                 | `refs/heads/<default branch>` | `/`                |
| `myrepo.git?tag=mytag`                       | `refs/tags/mytag`             | `/`                |
| `myrepo.git?branch=mybranch`                 | `refs/heads/mybranch`         | `/`                |
| `myrepo.git?ref=pull/42/head`                | `refs/pull/42/head`           | `/`                |
| `myrepo.git?subdir=myfolder`                 | `refs/heads/<default branch>` | `/myfolder`        |
| `myrepo.git?branch=master&subdir=myfolder`   | `refs/heads/master`           | `/myfolder`        |
| `myrepo.git?tag=mytag&subdir=myfolder`       | `refs/tags/mytag`             | `/myfolder`        |
| `myrepo.git?branch=mybranch&subdir=myfolder` | `refs/heads/mybranch`         | `/myfolder`        |

提交哈希可以指定为 `checksum`(别名 `commit`)查询,与 `tag`、`branch` 或 `ref` 查询一起使用以验证引用是否解析为预期的提交:

```console
$ docker buildx build 'https://github.com/moby/buildkit.git?tag=v0.21.1&checksum=66735c67'
```

如果不匹配,构建失败:

```console
$ docker buildx build 'https://github.com/user/myrepo.git?tag=v0.1.0&commit=deadbeef'
...
#3 [internal] load git source https://github.com/user/myrepo.git?tag=v0.1.0-rc1&commit=deadbeef
#3 0.484 bb41e835b6c3523c7c45b248cf4b45e7f862bc42       refs/tags/v0.1.0
#3 ERROR: expected checksum to match deadbeef, got bb41e835b6c3523c7c45b248cf4b45e7f862bc42
```

> [!NOTE]
>
> `checksum`(别名 `commit`)查询支持短提交哈希,但对于 `ref`,仅支持完整的提交哈希。

如果您的 BuildKit 守护进程或 Dockerfile 前端不支持 URL 查询,请设置 `BUILDX_SEND_GIT_QUERY_AS_INPUT=1` 让 Buildx 解析它们。这会改变上下文的来源表示;请参阅[兼容性设置](/build/building/variables#buildx_send_git_query_as_input)。

#### 保留 `.git` 目录

默认情况下,在使用 Git 上下文时,BuildKit 不保留 `.git` 目录。您可以通过设置 [`BUILDKIT_CONTEXT_KEEP_GIT_DIR` 构建参数](/reference/dockerfile#buildkit-built-in-build-args)来配置 BuildKit 保留该目录。如果您想在构建期间检索 Git 信息,这可能很有用:

```dockerfile
# syntax=docker/dockerfile:1
FROM alpine
WORKDIR /src
RUN --mount=target=. \
  make REVISION=$(git rev-parse HEAD) build
```

```console
$ docker build \
  --build-arg BUILDKIT_CONTEXT_KEEP_GIT_DIR=1
  https://github.com/user/myrepo.git#main
```

#### 私有仓库

当您指定的 Git 上下文也是私有仓库时,构建器需要您提供必要的认证凭据。您可以使用 SSH 或基于令牌的认证。

如果您指定的 Git 上下文是 SSH 或 Git 地址,Buildx 会自动检测并使用 SSH 凭据。默认情况下,这使用 `$SSH_AUTH_SOCK`。您可以使用 [`--ssh` 标志](/reference/cli/docker/buildx/build#ssh)配置要使用的 SSH 凭据。

```console
$ docker buildx build --ssh default git@github.com:user/private.git
```

如果您想使用基于令牌的认证,可以使用 [`--secret` 标志](/reference/cli/docker/buildx/build#secret)传递令牌。

```console
$ GIT_AUTH_TOKEN=<token> docker buildx build \
  --secret id=GIT_AUTH_TOKEN \
  https://github.com/user/private.git
```

> [!NOTE]
>
> 不要使用 `--build-arg` 传递密钥。

### 使用 stdin 中的 Dockerfile 的远程上下文

使用以下语法使用远程 URL 中的文件构建镜像,同时使用 stdin 中的 Dockerfile。

```console
$ docker build -f- <URL>
```

该语法使用 -f(或 --file)选项来指定要使用的 Dockerfile,并使用连字符 (-) 作为文件名来指示 Docker 从 stdin 读取 Dockerfile。

这在您想要从不包含 Dockerfile 的仓库构建镜像的情况下很有用。或者,如果您想使用自定义 Dockerfile 进行构建,而不维护您自己的仓库分支。

以下示例使用 stdin 中的 Dockerfile 构建镜像,并从 GitHub 上的 [hello-world](https://github.com/docker-library/hello-world) 仓库添加 `hello.c` 文件。

```bash
docker build -t myimage:latest -f- https://github.com/docker-library/hello-world.git <<EOF
FROM busybox
COPY hello.c ./
EOF
```

### 远程 tarball

如果您传递远程 tarball 的 URL,该 URL 本身将被发送到构建器。

```console
$ docker build http://server/context.tar.gz
#1 [internal] load remote build context
#1 DONE 0.2s

#2 copy /context /
#2 DONE 0.1s
...
```

下载操作将在运行 BuildKit 守护进程的主机上执行。请注意,如果您使用的是远程 Docker 上下文或远程构建器,那不一定是您发出构建命令的同一台机器。BuildKit 获取 `context.tar.gz` 并将其用作构建上下文。Tarball 上下文必须是符合标准 `tar` Unix 格式的 tar 归档,并且可以使用 `xz`、`bzip2`、`gzip` 或 `identity`(无压缩)格式中的任何一种进行压缩。

## 空上下文

当您使用文本文件作为构建上下文时,构建器将该文件解释为 Dockerfile。使用文本文件作为上下文意味着构建没有文件系统上下文。

当您的 Dockerfile 不依赖任何本地文件时,您可以使用空构建上下文进行构建。

### 如何在没有上下文的情况下构建

您可以使用标准输入流传递文本文件,或通过指向远程文本文件的 URL 传递。

<Tabs :tabs="[{label:'Unix pipe',value:'Unix pipe'},{label:'PowerShell',value:'PowerShell'},{label:'Heredocs',value:'Heredocs'},{label:'Remote file',value:'Remote file'}]">

<TabItem value="Unix pipe">

```console
$ docker build - < Dockerfile
```

</TabItem>

<TabItem value="PowerShell">

```powershell
Get-Content Dockerfile | docker build -
```

</TabItem>

<TabItem value="Heredocs">

```bash
docker build -t myimage:latest - <<EOF
FROM busybox
RUN echo "hello world"
EOF
```

</TabItem>

<TabItem value="Remote file">

```console
$ docker build https://raw.githubusercontent.com/dvdksn/clockbox/main/Dockerfile
```

</TabItem>

</Tabs>

当您在没有文件系统上下文的情况下构建时,诸如 `COPY` 之类的 Dockerfile 指令无法引用本地文件:

```console
$ ls
main.c
$ docker build -<<< $'FROM scratch\nCOPY main.c .'
[+] Building 0.0s (4/4) FINISHED
 => [internal] load build definition from Dockerfile       0.0s
 => => transferring dockerfile: 64B                        0.0s
 => [internal] load .dockerignore                          0.0s
 => => transferring context: 2B                            0.0s
 => [internal] load build context                          0.0s
 => => transferring context: 2B                            0.0s
 => ERROR [1/1] COPY main.c .                              0.0s
------
 > [1/1] COPY main.c .:
------
Dockerfile:2
--------------------
   1 |     FROM scratch
   2 | >>> COPY main.c .
   3 |
--------------------
ERROR: failed to solve: failed to compute cache key: failed to calculate checksum of ref 7ab2bb61-0c28-432e-abf5-a4c3440bc6b6::4lgfpdf54n5uqxnv9v6ymg7ih: "/main.c": not found
```

## .dockerignore 文件

您可以使用 `.dockerignore` 文件从构建上下文中排除文件或目录。

```text
# .dockerignore
node_modules
bar
```

这有助于避免向构建器发送不需要的文件和目录,从而提高构建速度,尤其是在使用远程构建器时。

### 文件名和位置

当您运行构建命令时,构建客户端会在上下文的根目录中查找名为 `.dockerignore` 的文件。如果此文件存在,则在将构建上下文发送到构建器之前,会从构建上下文中删除与文件中模式匹配的文件和目录。

如果您使用多个 Dockerfile,则可以为每个 Dockerfile 使用不同的忽略文件。您可以使用忽略文件的特殊命名约定来执行此操作。将忽略文件放在与 Dockerfile 相同的目录中,并在忽略文件前面加上 Dockerfile 的名称,如以下示例所示。

```text
.
├── index.ts
├── src/
├── docker
│   ├── build.Dockerfile
│   ├── build.Dockerfile.dockerignore
│   ├── lint.Dockerfile
│   ├── lint.Dockerfile.dockerignore
│   ├── test.Dockerfile
│   └── test.Dockerfile.dockerignore
├── package.json
└── package-lock.json
```

如果两者都存在,特定于 Dockerfile 的忽略文件优先于构建上下文根目录中的 `.dockerignore` 文件。

### 语法

`.dockerignore` 文件是一个以换行符分隔的模式列表,类似于 Unix shell 的文件 glob。忽略模式中的前导和尾随斜杠被忽略。以下模式都排除构建上下文根目录下的 `foo` 子目录中名为 `bar` 的文件或目录:

- `/foo/bar/`
- `/foo/bar`
- `foo/bar/`
- `foo/bar`

如果 `.dockerignore` 文件中的一行以第 1 列中的 `#` 开头,则该行被视为注释,在 CLI 解释之前被忽略。

```gitignore
#/this/is/a/comment
```

如果您有兴趣了解 `.dockerignore` 模式匹配逻辑的精确细节,请查看 GitHub 上的 [moby/patternmatcher 仓库](https://github.com/moby/patternmatcher/tree/main/ignorefile),其中包含源代码。

#### 匹配

以下代码片段显示了一个示例 `.dockerignore` 文件。

```text
# comment
*/temp*
*/*/temp*
temp?
```

<!-- vale off -->

此文件导致以下构建行为:

| 规则 | 行为 |
| :---------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `# comment` | 被忽略。 |
| `*/temp*`   | 排除根目录的任何直接子目录中名称以 `temp` 开头的文件和目录。例如,排除纯文件 `/somedir/temporary.txt`,以及目录 `/somedir/temp`。 |
| `*/*/temp*` | 排除从根目录下两级的任何子目录中以 `temp` 开头的文件和目录。例如,排除 `/somedir/subdir/temporary.txt`。 |
| `temp?`     | 排除根目录中名称为 `temp` 的一字符扩展的文件和目录。例如,排除 `/tempa` 和 `/tempb`。 |

<!-- vale on -->

匹配是使用 Go 的 [`filepath.Match` 函数](https://golang.org/pkg/path/filepath#Match)规则完成的。预处理步骤使用 Go 的 [`filepath.Clean` 函数](https://golang.org/pkg/path/filepath/#Clean)来修剪空格并删除 `.` 和 `..`。预处理后为空的行将被忽略。

> [!NOTE]
>
> 由于历史原因,模式 `.` 被忽略。

除了 Go 的 `filepath.Match` 规则之外,Docker 还支持特殊的通配符字符串 `**`,它可以匹配任意数量的目录(包括零个)。例如,`**/*.go` 排除在构建上下文中任何位置找到的所有以 `.go` 结尾的文件。

您可以使用 `.dockerignore` 文件排除 `Dockerfile` 和 `.dockerignore` 文件。这些文件仍然发送到构建器,因为运行构建需要它们。但是您不能使用 `ADD`、`COPY` 或绑定挂载将文件复制到镜像中。

#### 否定匹配

您可以在行前加上 `!`(感叹号)来对排除项进行例外处理。以下是使用此机制的示例 `.dockerignore` 文件:

```text
*.md
!README.md
```

上下文目录下的所有 markdown 文件都从上下文中排除,_除了_ `README.md`。请注意,子目录下的 markdown 文件仍然包含在内。

`!` 例外规则的放置会影响行为:`.dockerignore` 中匹配特定文件的最后一行决定它是包含还是排除。考虑以下示例:

```text
*.md
!README*.md
README-secret.md
```

除了 `README-secret.md` 之外的 README 文件,不包含任何 markdown 文件到上下文中。

现在考虑这个示例:

```text
*.md
README-secret.md
!README*.md
```

包含所有 README 文件。中间行没有效果,因为 `!README*.md` 匹配 `README-secret.md` 并且排在最后。

## 命名上下文

除了默认构建上下文(`docker build` 命令的位置参数)之外,您还可以将其他命名上下文传递给构建。

命名上下文使用 `--build-context` 标志指定,后跟名称-值对。这使您可以在构建期间包含来自多个源的文件和目录,同时保持它们在逻辑上分开。

```console
$ docker build --build-context docs=./docs .
```

在此示例中:

- 命名的 `docs` 上下文指向 `./docs` 目录。
- 默认上下文 (`.`) 指向当前工作目录。

### 在 Dockerfile 中使用命名上下文

Dockerfile 指令可以引用命名上下文,就像它们是多阶段构建中的阶段一样。

例如,以下 Dockerfile:

1. 使用 `COPY` 指令将默认上下文中的文件复制到当前构建阶段。
2. 绑定挂载命名上下文中的文件,以在构建过程中处理文件。

```dockerfile
# syntax=docker/dockerfile:1
FROM buildbase
WORKDIR /app

# Copy all files from the default context into /app/src in the build container
COPY . /app/src
RUN make bin

# Mount the files from the named "docs" context to build the documentation
RUN --mount=from=docs,target=/app/docs \
    make manpages
```

### 命名上下文的使用案例

使用命名上下文可以在构建 Docker 镜像时提供更大的灵活性和效率。以下是一些使用命名上下文可能有用的场景:

#### 示例: 组合本地和远程源

您可以为不同类型的源定义单独的命名上下文。例如,考虑一个应用程序源代码是本地的,但部署脚本存储在 Git 仓库中的项目:

```console
$ docker build --build-context scripts=https://github.com/user/deployment-scripts.git .
```

在 Dockerfile 中,您可以独立使用这些上下文:

```dockerfile
# syntax=docker/dockerfile:1
FROM alpine:latest

# Copy application code from the main context
COPY . /opt/app

# Run deployment scripts using the remote "scripts" context
RUN --mount=from=scripts,target=/scripts /scripts/main.sh
```

#### 示例: 使用自定义依赖项进行动态构建

在某些场景中,您可能需要从外部源动态注入配置文件或依赖项到构建中。命名上下文使这变得简单,允许您挂载不同的配置而无需修改默认构建上下文。

```console
$ docker build --build-context config=./configs/prod .
```

示例 Dockerfile:

```dockerfile
# syntax=docker/dockerfile:1
FROM nginx:alpine

# Use the "config" context for environment-specific configurations
COPY --from=config nginx.conf /etc/nginx/nginx.conf
```

#### 示例: 固定或覆盖镜像

您可以像引用镜像一样在 Dockerfile 中引用命名上下文。这意味着您可以通过使用命名上下文覆盖 Dockerfile 中的镜像引用来更改它。例如,给定以下 Dockerfile:

```dockerfile
FROM alpine:3.23
```

如果您想强制镜像引用解析为不同版本,而不更改 Dockerfile,您可以将具有相同名称的上下文传递给构建。例如:

```console
docker buildx build --build-context alpine:3.23=docker-image://alpine:edge .
```

`docker-image://` 前缀将上下文标记为镜像引用。引用可以是本地镜像或注册表中的镜像。

### 使用 Bake 的命名上下文

[Bake](/build/bake/) 是内置于 `docker build` 中的工具,允许您使用配置文件管理构建配置。Bake 完全支持命名上下文。

要在 Bake 文件中定义命名上下文:

```hcl [docker-bake.hcl]
target "app" {
  contexts = {
    docs = "./docs"
  }
}
```

这等效于以下 CLI 调用:

```console
$ docker build --build-context docs=./docs .
```

#### 使用命名上下文链接目标

除了使复杂的构建更易于管理之外,Bake 还提供了您可以在 CLI 上使用 `docker build` 所无法做到的附加功能。您可以使用命名上下文创建构建管道,其中一个目标依赖于另一个目标并在其上构建。例如,考虑一个具有两个 Dockerfile 的 Docker 构建设置:

- `base.Dockerfile`: 用于构建基础镜像
- `app.Dockerfile`: 用于构建应用程序镜像

`app.Dockerfile` 使用 `base.Dockerfile` 生成的镜像作为其基础镜像:

```dockerfile [app.Dockerfile]
FROM mybaseimage
```

通常情况下,您必须先构建基础镜像,然后将其加载到 Docker Engine 的本地镜像存储或将其推送到注册表。使用 Bake,您可以直接引用其他目标,在 `app` 目标和 `base` 目标之间创建依赖关系。

```hcl [docker-bake.hcl]
target "base" {
  dockerfile = "base.Dockerfile"
}

target "app" {
  dockerfile = "app.Dockerfile"
  contexts = {
    # the target: prefix indicates that 'base' is a Bake target
    mybaseimage = "target:base"
  }
}
```

使用此配置,`app.Dockerfile` 中对 `mybaseimage` 的引用使用构建 `base` 目标的结果。构建 `app` 目标还将在必要时触发 `mybaseimage` 的重新构建:

```console
$ docker buildx bake app
```

### 进一步阅读

有关使用命名上下文的更多信息,请参阅:

- [`--build-context` CLI 参考](/reference/cli/docker/buildx/build#build-context)
- [使用 Bake 与附加上下文](/build/bake/contexts)
