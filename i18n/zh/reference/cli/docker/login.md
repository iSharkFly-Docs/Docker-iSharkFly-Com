---
title: docker login
description: 向仓库进行身份验证
---

# docker login

**描述：** 向仓库进行身份验证

**用法：** `docker login [OPTIONS] [SERVER]`

## 描述

向仓库进行身份验证。

您可以向任何具有凭据的公共或私有仓库进行身份验证。拉取和推送镜像可能需要身份验证。其他命令，如 `docker scout` 和 `docker build`，也可能需要身份验证才能访问仅限订阅的功能或与您的 Docker 组织相关的数据。

身份验证凭据存储在配置的[凭据存储](#credential-stores)中。如果您使用 Docker Desktop，凭据会自动保存到操作系统的原生密钥链中。如果您不使用 Docker Desktop，您可以在 Docker 配置文件中配置凭据存储，该文件位于 Linux 上的 `$HOME/.docker/config.json` 或 Windows 上的 `%USERPROFILE%/.docker/config.json`。如果您不配置凭据存储，Docker 会以 base64 编码的格式将凭据存储在 `config.json` 文件中。这种方法不如配置和使用凭据存储安全。

`docker login` 还支持[凭据助手](#credential-helpers)来帮助您处理特定仓库的凭据。

### 身份验证方法

您可以使用用户名和访问令牌或密码向仓库进行身份验证。Docker Hub 还支持基于 Web 的登录流程，它可以在不输入密码的情况下登录到您的 Docker 帐户。对于 Docker Hub，`docker login` 命令默认使用设备代码流，除非指定了 `--username` 标志。设备代码流是一种安全的登录方式。请参阅[使用设备代码向 Docker Hub 进行身份验证](#authenticate-to-docker-hub-with-web-based-login)。

### 凭据存储

Docker 引擎可以在外部凭据存储中保存用户凭据，例如操作系统的原生密钥链。使用外部存储比将凭据存储在 Docker 配置文件中更安全。

要使用凭据存储，您需要一个外部助手程序来与特定的密钥链或外部存储进行交互。Docker 要求助手程序位于客户端主机的 `$PATH` 中。

您可以从 `docker-credential-helpers` [发布页面](https://github.com/docker/docker-credential-helpers/releases)下载助手程序。助手程序可用于以下凭据存储：

- D-Bus Secret Service
- Apple macOS keychain
- Microsoft Windows Credential Manager
- [pass](https://www.passwordstore.org/)

使用 Docker Desktop，凭据存储已为您安装和配置。除非您想更改 Docker Desktop 使用的凭据存储，否则可以跳过以下步骤。

#### 配置凭据存储

您需要在 `$HOME/.docker/config.json` 中指定凭据存储，以告诉 Docker 引擎使用它。配置属性的值应该是要使用的程序的后缀（即 `docker-credential-` 之后的所有内容）。例如，要使用 `docker-credential-osxkeychain`：

```json
{
  "credsStore": "osxkeychain"
}
```

如果您当前已登录，请运行 `docker logout` 从文件中删除凭据，然后再次运行 `docker login`。

#### 默认行为

默认情况下，Docker 在每个平台上查找原生二进制文件，即 macOS 上的 `osxkeychain`、Windows 上的 `wincred` 和 Linux 上的 `pass`。特殊情况是在 Linux 上，如果找不到 `pass` 二进制文件，Docker 将回退到 `secretservice` 二进制文件。如果这些二进制文件都不存在，它会将 base64 编码的凭据存储在 CLI 配置文件的 `auths` 属性中。

#### 凭据助手协议

凭据助手可以是实现凭据助手协议的任何程序或脚本。此协议受 Git 启发，但在共享的信息方面有所不同。

助手始终使用命令中的第一个参数来标识操作。该参数只有三个可能的值：`store`、`get` 和 `erase`。

`store` 命令从标准输入获取 JSON 有效负载。该有效负载携带服务器地址（用于标识凭据）、用户名以及密码或身份令牌。

```json
{
  "ServerURL": "https://index.docker.io/v1",
  "Username": "david",
  "Secret": "passw0rd1"
}
```

如果存储的密钥是身份令牌，则用户名应设置为 `<token>`。

`store` 命令可以将错误消息写入 `STDOUT`，如果出现问题，Docker 引擎将显示这些消息。

`get` 命令从标准输入获取字符串有效负载。该有效负载携带 Docker 引擎需要凭据的服务器地址。这是该有效负载的示例：`https://index.docker.io/v1`。

`get` 命令将 JSON 有效负载写入 `STDOUT`。Docker 从此有效负载中读取用户名和密码：

```json
{
  "Username": "david",
  "Secret": "passw0rd1"
}
```

`erase` 命令从 `STDIN` 获取字符串有效负载。该有效负载携带 Docker 引擎要删除凭据的服务器地址。这是该有效负载的示例：`https://index.docker.io/v1`。

`erase` 命令可以将错误消息写入 `STDOUT`，如果出现问题，Docker 引擎将显示这些消息。

### 凭据助手

凭据助手类似于[凭据存储](#credential-stores)，但充当指定程序来处理特定仓库的凭据。默认凭据存储不会用于与指定仓库的凭据相关的操作。

#### 配置凭据助手

如果您当前已登录，请运行 `docker logout` 从默认存储中删除凭据。

凭据助手的指定方式类似于 `credsStore`，但允许一次配置多个助手。键指定仓库域，值指定要使用的程序的后缀（即 `docker-credential-` 之后的所有内容）。例如：

```json
{
  "credHelpers": {
    "myregistry.example.com": "secretservice",
    "docker.internal.example": "pass",
  }
}
```

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `-p`, `--password` |  | 密码或个人访问令牌 (PAT)，或 `-` 从 stdin 读取 |
| `--password-stdin` |  | 从 stdin 获取密码或个人访问令牌 (PAT) |
| `-u`, `--username` |  | 用户名 |

## 示例

### 使用基于 Web 的登录向 Docker Hub 进行身份验证

默认情况下，`docker login` 命令使用设备代码流向 Docker Hub 进行身份验证。此流程允许您在不输入密码的情况下向 Docker Hub 进行身份验证。相反，您在 Web 浏览器中访问一个 URL，输入一个代码并进行身份验证。

```console
$ docker login

USING WEB-BASED LOGIN
To sign in with credentials on the command line, use 'docker login -u <username>'

Your one-time device confirmation code is: LNFR-PGCJ
Press ENTER to open your browser or submit your device code here: https://login.docker.com/activate

Waiting for authentication in the browser…
```

在浏览器中输入代码后，您将使用当前在 Docker Hub 网站或 Docker Desktop 中登录的帐户向 Docker Hub 进行身份验证。如果您未登录，系统将在您输入设备代码后提示您登录。

### 向自托管仓库进行身份验证

如果您想向自托管仓库进行身份验证，可以通过添加服务器名称来指定。

```console
$ docker login registry.example.com
```

默认情况下，`docker login` 命令假定仓库在端口 443 或 80 上侦听。如果仓库在不同的端口上侦听，您可以通过将端口号添加到服务器名称来指定它。

```console
$ docker login registry.example.com:1337
```

> [!NOTE]
> 仓库地址不应包含 URL 路径组件，只包含主机名和（可选）端口。带有 URL 路径组件的仓库地址可能会导致错误。例如，`docker login registry.example.com/foo/` 是不正确的，而 `docker login registry.example.com` 是正确的。
>
> 此规则的例外是 Docker Hub 仓库，出于历史原因，它可以在地址中使用 `/v1/` 路径组件。

### 使用用户名和密码向仓库进行身份验证 {#username}

要使用用户名和密码向仓库进行身份验证，您可以使用 `--username` 或 `-u` 标志。以下示例使用用户名 `moby` 向 Docker Hub 进行身份验证。密码以交互方式输入。

```console
$ docker login -u moby
```

### 使用 STDIN 提供密码（--password-stdin） {#password-stdin}

要以非交互方式运行 `docker login` 命令，您可以设置 `--password-stdin` 标志以通过 `STDIN` 提供密码。使用 `STDIN` 可防止密码出现在 shell 的历史记录或日志文件中。

以下示例从文件读取密码，并使用 `STDIN` 将其传递给 `docker login` 命令：

```console
$ cat ~/my_password.txt | docker login --username foo --password-stdin
```

您还可以将 `-` 作为 `--password` 或 `-p` 的值传递，以从 `STDIN` 读取密码。

```console
$ cat ~/my_password.txt | docker login --username foo --password -
```
