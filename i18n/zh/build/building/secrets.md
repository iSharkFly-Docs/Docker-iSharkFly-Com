---
title: 构建密钥
description: 安全管理凭据和其他密钥
---

# 构建密钥

构建密钥是作为应用程序构建过程的一部分消费的任何敏感信息，例如密码或 API 令牌。

构建参数和环境变量不适合将密钥传递给构建，因为它们会保留在最终镜像中。相反，您应该使用密钥挂载或 SSH 挂载，它们可以安全地将密钥暴露给构建。

## 构建密钥的类型

- [密钥挂载](#secret-mounts)是用于将密钥传递到构建中的通用挂载。密钥挂载从构建客户端获取密钥，并在构建指令期间使其在构建容器内临时可用。如果您的构建需要与私有工件服务器或 API 通信，这很有用。
- [SSH 挂载](#ssh-mounts)是用于在构建内使 SSH 套接字或密钥可用的特殊用途挂载。当您需要在构建中获取私有 Git 仓库时，它们通常使用。
- [远程上下文的 Git 认证](#git-authentication-for-remote-contexts)是一组预定义的密钥，用于使用也是私有仓库的远程 Git 上下文构建时。这些密钥是"预检"密钥：它们不在构建指令中消费，但用于为构建器提供获取上下文所需的凭据。

## 使用构建密钥

对于密钥挂载和 SSH 挂载，使用构建密钥是一个两步过程。首先，您需要将密钥传递到 `docker build` 命令，然后您需要在 Dockerfile 中消费密钥。

要将密钥传递给构建，请使用 [`docker build --secret` 标志](/reference/cli/docker/buildx/build#secret)，或 [Bake](/build/bake/reference#targetsecret) 的等效选项。

<Tabs :tabs="[{label:'CLI',value:'CLI'},{label:'Bake',value:'Bake'}]">

<TabItem value="CLI">

```console
$ docker build --secret id=aws,src=$HOME/.aws/credentials .
```

</TabItem>

<TabItem value="Bake">

```hcl
variable "HOME" {
  default = null
}

target "default" {
  secret = [
    "id=aws,src=${HOME}/.aws/credentials"
  ]
}
```

</TabItem>

</Tabs>

要在构建中消费密钥并使其可用于 `RUN` 指令，请在 Dockerfile 中使用 [`--mount=type=secret`](/reference/dockerfile#run---mounttypesecret) 标志。

```dockerfile
RUN --mount=type=secret,id=aws \
    AWS_SHARED_CREDENTIALS_FILE=/run/secrets/aws \
    aws s3 cp ...
```

## 密钥挂载

密钥挂载将密钥作为文件或环境变量暴露给构建容器。您可以使用密钥挂载将敏感信息传递给构建，例如 API 令牌、密码或 SSH 密钥。

### 来源

密钥的来源可以是[文件](/reference/cli/docker/buildx/build#file)或[环境变量](/reference/cli/docker/buildx/build#typeenv)。当您使用 CLI 或 Bake 时，可以自动检测类型。您也可以使用 `type=file` 或 `type=env` 显式指定。

以下示例将环境变量 `KUBECONFIG` 挂载到密钥 ID `kube`，作为构建容器中 `/run/secrets/kube` 的文件。

```console
$ docker build --secret id=kube,env=KUBECONFIG .
```

当您使用来自环境变量的密钥时，可以省略 `env` 参数以将密钥绑定到与变量同名的文件。在以下示例中，`API_TOKEN` 变量的值挂载到构建容器中的 `/run/secrets/API_TOKEN`。

```console
$ docker build --secret id=API_TOKEN .
```

### 目标

在 Dockerfile 中消费密钥时，默认情况下密钥挂载到文件。构建容器内密钥的默认文件路径是 `/run/secrets/<id>`。您可以使用 Dockerfile 中 `RUN --mount` 标志的 `target` 和 `env` 选项自定义密钥在构建容器中的挂载方式。

以下示例获取密钥 id `aws` 并将其挂载到构建容器中 `/run/secrets/aws` 的文件。

```dockerfile
RUN --mount=type=secret,id=aws \
    AWS_SHARED_CREDENTIALS_FILE=/run/secrets/aws \
    aws s3 cp ...
```

要使用不同的名称将密钥挂载为文件，请在 `--mount` 标志中使用 `target` 选项。

```dockerfile
RUN --mount=type=secret,id=aws,target=/root/.aws/credentials \
    aws s3 cp ...
```

要将密钥挂载为环境变量而不是文件，请在 `--mount` 标志中使用 `env` 选项。

```dockerfile
RUN --mount=type=secret,id=aws-key-id,env=AWS_ACCESS_KEY_ID \
    --mount=type=secret,id=aws-secret-key,env=AWS_SECRET_ACCESS_KEY \
    --mount=type=secret,id=aws-session-token,env=AWS_SESSION_TOKEN \
    aws s3 cp ...
```

可以同时使用 `target` 和 `env` 选项将密钥同时挂载为文件和环境变量。

## SSH 挂载

如果您想在构建中使用的凭据是 SSH 代理套接字或密钥，可以使用 SSH 挂载而不是密钥挂载。克隆私有 Git 仓库是 SSH 挂载的常见用例。

以下示例使用 [Dockerfile SSH 挂载](/reference/dockerfile#run---mounttypessh)克隆私有 GitHub 仓库。

```dockerfile
# syntax=docker/dockerfile:1
FROM alpine
ADD git@github.com:me/myprivaterepo.git /src/
```

要将 SSH 套接字传递给构建，请使用 [`docker build --ssh` 标志](/reference/cli/docker/buildx/build#ssh)，或 [Bake](/build/bake/reference#targetssh) 的等效选项。

```console
$ docker buildx build --ssh default .
```

## 远程上下文的 Git 认证

BuildKit 支持两个预定义的构建密钥，`GIT_AUTH_TOKEN` 和 `GIT_AUTH_HEADER`。在使用远程私有 Git 仓库构建时使用它们来指定 HTTP 认证参数，包括：

- 使用私有 Git 仓库作为构建上下文进行构建
- 在构建中使用 `ADD` 获取私有 Git 仓库

例如，假设您在 `https://github.com/example/todo-app.git` 有一个私有 GitHub 仓库，并且您想使用该仓库作为构建上下文运行构建。未经认证的 `docker build` 命令会失败，因为构建器未被授权拉取仓库：

```console
$ docker build https://github.com/example/todo-app.git
[+] Building 0.4s (1/1) FINISHED
 => ERROR [internal] load git source https://github.com/example/todo-app.git
------
 > [internal] load git source https://github.com/example/todo-app.git:
0.313 fatal: could not read Username for 'https://github.com': terminal prompts disabled
------
```

要对 GitHub 进行构建器认证，请将 `GIT_AUTH_TOKEN` 环境变量设置为包含有效的 GitHub 访问令牌，并将其作为密钥传递给构建：

> [!NOTE]
>
> `GIT_AUTH_TOKEN` 和 `GIT_AUTH_HEADER` 与 GitLab 的 `CI_JOB_TOKEN` 不兼容。GitLab CI 作业令牌需要使用用户名 `gitlab-ci-token` 进行基本认证，但 BuildKit 总是使用 `x-access-token` 作为基本认证的用户名。请改用个人访问令牌。

```console
$ GIT_AUTH_TOKEN=$(gh auth token) docker build \
  --secret id=GIT_AUTH_TOKEN \
  https://github.com/example/todo-app.git
```

`GIT_AUTH_TOKEN` 也适用于 `ADD`，可以在构建中获取私有 Git 仓库：

```dockerfile
FROM alpine
ADD https://github.com/example/todo-app.git /src
```

### HTTP 认证方案

BuildKit 支持两种 Git 认证密钥：

- **`GIT_AUTH_TOKEN`**：使用固定用户名 `x-access-token` 进行基本认证（GitHub 样式默认）
- **`GIT_AUTH_HEADER`**：使用您提供的原始授权标头值（适用于任何 Git 提供商）

#### 使用 GIT_AUTH_TOKEN（例如，GitHub）

当您使用 `GIT_AUTH_TOKEN` 时，BuildKit 使用 `x-access-token` 作为用户构造基本认证标头：

```http
Authorization: Basic <base64("x-access-token:<GIT_AUTH_TOKEN>")>
```

此方法适用于接受 `x-access-token` 基本认证模式的提供商，例如 GitHub。示例用法：

```console
$ export GIT_AUTH_TOKEN=$(gh auth token)
$ docker build \
  --secret id=GIT_AUTH_TOKEN \
  https://github.com/example/todo-app.git
```

#### 使用 GIT_AUTH_HEADER（自定义授权标头）

当您使用 `GIT_AUTH_HEADER` 时，BuildKit 使用您提供的确切值作为 `Authorization` 标头：

```http
Authorization: <GIT_AUTH_HEADER>
```

使用 GitLab CI/CD 令牌的示例用法：

```console
$ export GIT_AUTH_HEADER="Basic $(echo -n "gitlab-ci-token:${CI_JOB_TOKEN}" | base64)"
$ docker build \
  --secret id=GIT_AUTH_HEADER \
  https://gitlab.com/example/todo-app.git
```

### 多个主机

您可以按主机设置 `GIT_AUTH_TOKEN` 和 `GIT_AUTH_HEADER` 密钥，这使您可以为不同的主机名使用不同的认证参数。要指定主机名，请将主机名作为后缀附加到密钥 ID：

```console
$ export GITHUB_TOKEN=$(gh auth token)
$ export GITLAB_AUTH_HEADER="Basic $(echo -n "gitlab-ci-token:${CI_JOB_TOKEN}" | base64)"
$ docker build \
  --secret id=GIT_AUTH_TOKEN.github.com,env=GITHUB_TOKEN \
  --secret id=GIT_AUTH_HEADER.gitlab.com,env=GITLAB_AUTH_HEADER \
  https://github.com/example/todo-app.git
```

## `COPY` 和 `ADD` 的 HTTP 认证

要在 `COPY` 或 `ADD` 命令中使用密钥，可以创建 `HTTP_AUTH_TOKEN_<host>` 或 `HTTP_AUTH_HEADER_<host>` 密钥，以便在访问指定主机时使用。例如，`HTTP_AUTH_TOKEN_127.0.0.1=token` 将使对 `127.0.0.1` 的请求添加标头 `Authorization: Bearer token`。

这些变量遵循与 [Git HTTP 认证方案](#http-authentication-scheme)处理相同的约定。
