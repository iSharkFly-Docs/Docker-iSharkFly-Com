---
title: 在 GitHub Actions 中使用密钥
description: 在 GitHub Actions 中使用密钥挂载的示例
---

# 在 GitHub Actions 中使用密钥

构建密钥是敏感信息，例如密码或 API 令牌，在构建过程中使用。Docker Build 支持两种形式的密钥：

- [密钥挂载](#secret-mounts)将密钥作为文件添加到构建容器中（默认情况下在 `/run/secrets` 下）。
- [SSH 挂载](#ssh-mounts)将 SSH 代理套接字或密钥添加到构建容器中。

本页介绍如何在 GitHub Actions 中使用密钥。有关密钥的一般介绍，请参阅[构建密钥](/build/building/secrets)。

## 密钥挂载

以下示例使用并公开工作流中 GitHub 提供的 [`GITHUB_TOKEN` 密钥](https://docs.github.com/en/actions/security-guides/automatic-token-authentication#about-the-github_token-secret)。

首先，创建一个使用密钥的 `Dockerfile`：

```dockerfile
# syntax=docker/dockerfile:1
FROM alpine
RUN --mount=type=secret,id=github_token,env=GITHUB_TOKEN ...
```

### 使用 GitHub Builder 传递密钥值 {#pass-secret-values-with-builder}

使用 `build-secrets` 工作流密钥将密钥值传递给 [Docker GitHub Builder](/build/ci/github-actions/build-workflow)。其值是从密钥 ID 到值的 YAML 映射，而不是操作的 `id=value` 列表：

```yaml
name: ci

on:
  push:

jobs:
  build:
    uses: docker/github-builder/.github/workflows/build.yml@v1
    permissions:
      contents: read
      id-token: write
    with:
      output: image
      platforms: linux/amd64,linux/arm64
      meta-images: user/app
    secrets:
      build-secrets: |
        github_token: ${{ toJSON(secrets.GITHUB_TOKEN) }}
```

Dockerfile 以相同的方式使用任一工作流的 `github_token` 密钥。`toJSON` 为 YAML 映射引用值。对于由早期步骤准备的文件、环境变量或 SSH 代理，请使用下面的单独操作示例。可重用构建在单独的作业中运行，不共享调用者的文件系统或 SSH 代理。

### 使用单独的操作传递密钥值

在此示例中，密钥名称为 `github_token`。以下工作流使用 `secrets` 输入公开此密钥：

```yaml
name: ci

on:
  push:

jobs:
  docker:
    runs-on: ubuntu-latest
    steps:
      - name: Set up QEMU
        uses: docker/setup-qemu-action@v4

      - name: Set up Docker Buildx
        uses: docker/setup-buildx-action@v4

      - name: Build
        uses: docker/build-push-action@v7
        with:
          platforms: linux/amd64,linux/arm64
          tags: user/app:latest
          secrets: |
            "github_token=${{ secrets.GITHUB_TOKEN }}"
```

> [!NOTE]
> 密钥作为文件挂载在构建容器中。默认情况下，它们在 `/run/secrets/<id>` 可用。您还可以使用 `env` 选项将密钥加载到环境变量中，或使用 `target` 选项自定义挂载路径。有关密钥挂载的详细信息，请参阅[构建密钥](/build/building/secrets)。

### 密钥源

`docker/build-push-action` 的密钥挂载输入定义密钥值来自何处。Dockerfile `RUN --mount=type=secret` 选项定义构建步骤如何使用密钥。

| 操作输入                               | 源                                 | 等效的 Buildx 选项                       |
| -------------------------------------- | ---------------------------------- | ---------------------------------------- |
| `secrets: MY_SECRET=value`             | 工作流中的内联值                   | `--secret id=MY_SECRET,src=<temp-file>`  |
| `secret-envs: MY_SECRET=MY_ENV_VAR`    | 运行器上的环境变量                 | `--secret id=MY_SECRET,env=MY_ENV_VAR`   |
| `secret-files: MY_SECRET=./secret.txt` | 运行器上的文件                     | `--secret id=MY_SECRET,src=./secret.txt` |

例如，`RUN --mount=type=secret,id=MY_SECRET` 将密钥作为文件挂载在 `/run/secrets/MY_SECRET`。要将相同的密钥作为环境变量公开给 `RUN` 指令，请在 Dockerfile 中使用 `env` 选项：`RUN --mount=type=secret,id=MY_SECRET,env=MY_SECRET`。

### 使用环境变量作为密钥源

`secret-envs` 输入从 GitHub Actions 运行器上的环境变量读取密钥。当前面的工作流步骤设置了环境变量时，或者当您想将运行器环境变量映射到不同的密钥 ID 以进行构建时，请使用它。

```yaml
name: ci

on:
  push:

jobs:
  docker:
    runs-on: ubuntu-latest
    steps:
      - name: Checkout
        uses: actions/checkout@v6

      - name: Set up Docker Buildx
        uses: docker/setup-buildx-action@v4

      - name: Build
        uses: docker/build-push-action@v7
        env:
          SENTRY_AUTH_TOKEN: ${{ secrets.SENTRY_AUTH_TOKEN }}
        with:
          context: .
          secret-envs: |
            sentry_token=SENTRY_AUTH_TOKEN
          tags: user/app:latest
```

在您的 Dockerfile 中，挂载密钥并将其作为环境变量公开给需要它的命令：

```dockerfile
# syntax=docker/dockerfile:1
FROM node:20-alpine

WORKDIR /app

COPY package*.json ./
RUN npm ci

COPY . .

RUN --mount=type=secret,id=sentry_token,env=SENTRY_AUTH_TOKEN \
    npm run build
```

### 使用密钥文件

`secret-files` 输入允许您在构建中将现有文件挂载为密钥。当您需要使用在工作流期间生成的凭据文件，或者当您需要挂载已经是预期格式的配置文件（如 `.npmrc` 或 `.pypirc`）时，这很有用。

`secrets`、`secret-envs` 和 `secret-files` 之间的关键区别：

- `secrets`：从工作流中以字符串形式传递密钥值。
- `secret-envs`：从运行器上的环境变量读取密钥值。
- `secret-files`：挂载运行器文件系统中的现有文件。

#### 示例：使用 .npmrc 进行私有 npm 包

如果您的构建需要从私有 npm 镜像仓库安装包，您可以创建 `.npmrc` 文件并将其挂载为密钥：

```yaml
name: ci

on:
  push:

jobs:
  docker:
    runs-on: ubuntu-latest
    steps:
      - name: Checkout
        uses: actions/checkout@v6

      - name: Set up Docker Buildx
        uses: docker/setup-buildx-action@v4

      - name: Create .npmrc file
        run: |
          echo "//registry.npmjs.org/:_authToken=${{ secrets.NPM_TOKEN }}" > .npmrc

      - name: Build
        uses: docker/build-push-action@v7
        with:
          context: .
          secret-files: |
            npmrc=./.npmrc
          tags: user/app:latest
```

在您的 Dockerfile 中，将密钥文件挂载到预期位置：

```dockerfile
# syntax=docker/dockerfile:1
FROM node:20-alpine

WORKDIR /app

COPY package*.json ./

RUN --mount=type=secret,id=npmrc,target=/root/.npmrc \
    npm ci

COPY . .

RUN npm run build
```

如果 `RUN` 指令使用非 root 用户，请在密钥挂载上设置 `uid`、`gid` 或 `mode`，以便用户可以读取挂载的文件：

```dockerfile
RUN --mount=type=secret,id=npmrc,target=/home/node/.npmrc,uid=1000,gid=1000 \
    npm ci
```

#### 示例：使用动态生成的凭据

您可以从多个密钥生成凭据文件并挂载它们：

```yaml
name: ci

on:
  push:

jobs:
  docker:
    runs-on: ubuntu-latest
    steps:
      - name: Checkout
        uses: actions/checkout@v6

      - name: Set up Docker Buildx
        uses: docker/setup-buildx-action@v4

      - name: Create credentials file
        run: |
          cat <<EOF > aws-credentials
          [default]
          aws_access_key_id = ${{ secrets.AWS_ACCESS_KEY_ID }}
          aws_secret_access_key = ${{ secrets.AWS_SECRET_ACCESS_KEY }}
          EOF

      - name: Build
        uses: docker/build-push-action@v7
        with:
          context: .
          secret-files: |
            aws=./aws-credentials
          tags: user/app:latest
```

在您的 Dockerfile 中：

```dockerfile
# syntax=docker/dockerfile:1
FROM alpine

RUN apk add --no-cache aws-cli

RUN --mount=type=secret,id=aws,target=/root/.aws/credentials \
    aws s3 cp s3://my-private-bucket/data.tar.gz /tmp/
```

### 多行密钥

如果您在单独的操作中使用 [GitHub 密钥](https://docs.github.com/en/actions/security-guides/encrypted-secrets)，请将多行键值对放在引号之间：

```yaml
secrets: |
  "MYSECRET=${{ secrets.GPG_KEY }}"
  GIT_AUTH_TOKEN=abcdefghi,jklmno=0123456789
  "MYSECRET=aaaaaaaa
  bbbbbbb
  ccccccccc"
  FOO=bar
  "EMPTYLINE=aaaa

  bbbb
  ccc"
  "JSON_SECRET={""key1"":""value1"",""key2"":""value2""}"
```

| 键               | 值                                  |
| ---------------- | ----------------------------------- |
| `MYSECRET`       | `***********************`           |
| `GIT_AUTH_TOKEN` | `abcdefghi,jklmno=0123456789`       |
| `MYSECRET`       | `aaaaaaaa\nbbbbbbb\nccccccccc`      |
| `FOO`            | `bar`                               |
| `EMPTYLINE`      | `aaaa\n\nbbbb\nccc`                 |
| `JSON_SECRET`    | `{"key1":"value1","key2":"value2"}` |

> [!NOTE]
>
> 引号需要双重转义。

## SSH 挂载

SSH 挂载允许您使用 SSH 服务器进行身份验证。例如执行 `git clone`，或从私有仓库获取应用程序包。

以下 Dockerfile 示例使用 SSH 挂载从私有 GitHub 仓库获取 Go 模块。

```dockerfile
# syntax=docker/dockerfile:1

ARG GO_VERSION="1.26"

FROM golang:${GO_VERSION}-alpine AS base
ENV CGO_ENABLED=0
ENV GOPRIVATE="github.com/foo/*"
RUN apk add --no-cache file git rsync openssh-client
RUN mkdir -p -m 0700 ~/.ssh && ssh-keyscan github.com >> ~/.ssh/known_hosts
WORKDIR /src

FROM base AS vendor
# 此步骤配置 git 并检查 ssh 密钥是否已加载
RUN --mount=type=ssh <<EOT
  set -e
  echo "Setting Git SSH protocol"
  git config --global url."git@github.com:".insteadOf "https://github.com/"
  (
    set +e
    ssh -T git@github.com
    if [ ! "$?" = "1" ]; then
      echo "No GitHub SSH key loaded exiting..."
      exit 1
    fi
  )
EOT
# 此步骤下载 go 模块
RUN --mount=type=bind,target=. \
    --mount=type=cache,target=/go/pkg/mod \
    --mount=type=ssh \
    go mod download -x

FROM vendor AS build
RUN --mount=type=bind,target=. \
    --mount=type=cache,target=/go/pkg/mod \
    --mount=type=cache,target=/root/.cache \
    go build ...
```

要构建此 Dockerfile，您必须指定构建器可以在带有 `--mount=type=ssh` 的步骤中使用的 SSH 挂载。

以下 GitHub Action 工作流使用 `MrSquaare/ssh-setup-action` 第三方操作在 GitHub 运行器上引导 SSH 设置。该操作创建由 GitHub Action 密钥 `SSH_GITHUB_PPK` 定义的私钥，并将其添加到 `SSH_AUTH_SOCK` 的 SSH 代理套接字文件。构建步骤中的 SSH 挂载默认假定 `SSH_AUTH_SOCK`，因此无需显式指定 SSH 代理套接字的 ID 或路径。

<Tabs :tabs="[{label:'`docker/build-push-action`',value:'`docker/build-push-action`'},{label:'`docker/bake-action`',value:'`docker/bake-action`'}]">

<TabItem value="`docker/build-push-action`">

```yaml
name: ci

on:
  push:

jobs:
  docker:
    runs-on: ubuntu-latest
    steps:
      - name: Set up SSH
        uses: MrSquaare/ssh-setup-action@2d028b70b5e397cf8314c6eaea229a6c3e34977a # v3.1.0
        with:
          host: github.com
          private-key: ${{ secrets.SSH_GITHUB_PPK }}
          private-key-name: github-ppk

      - name: Build and push
        uses: docker/build-push-action@v7
        with:
          ssh: default
          push: true
          tags: user/app:latest
```

</TabItem>

<TabItem value="`docker/bake-action`">

```yaml
name: ci

on:
  push:

jobs:
  docker:
    runs-on: ubuntu-latest
    steps:
      - name: Set up SSH
        uses: MrSquaare/ssh-setup-action@2d028b70b5e397cf8314c6eaea229a6c3e34977a # v3.1.0
        with:
          host: github.com
          private-key: ${{ secrets.SSH_GITHUB_PPK }}
          private-key-name: github-ppk

      - name: Build
        uses: docker/bake-action@v7
        with:
          set: |
            *.ssh=default
```

</TabItem>

</Tabs>
