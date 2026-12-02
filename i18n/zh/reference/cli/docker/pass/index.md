---
title: docker pass
description: 管理本地操作系统密钥链密钥。
---

# docker pass

**描述：** 管理本地操作系统密钥链密钥。

**用法：** `docker pass set|get|ls|rm|run`

## 描述

Docker Pass 是一个辅助工具，用于从多种后端安全检索密钥，例如本地操作系统密钥链、密码管理器或远程密钥库，并在需要时将它们注入到容器和主机命令中。每个后端都作为插件实现。

### 安装

在 Docker Desktop 上，Secrets Engine 和 `docker pass` 默认已集成。对于 Docker CE，请从 Docker 官方存储库单独安装软件包。这需要 Docker Engine (`dockerd`) 29.2.0 或更高版本。如果您没有从该存储库安装 Docker Engine，请使用官方便捷脚本添加它：

```shell
curl -fsSL https://get.docker.com | sh -s -- --setup-repo
```

apt (Debian/Ubuntu)：

```shell
sudo apt-get update
sudo apt-get install docker-secrets-engine docker-secrets-engine-plugins
```

dnf (Fedora)：

```shell
sudo dnf install docker-secrets-engine docker-secrets-engine-plugins
```

然后为您的用户启用服务：

```shell
systemctl --user daemon-reload
systemctl --user enable --now docker-secrets-engine.service
```

有关完整说明，请参阅 [Secrets Engine README](https://github.com/docker/secrets-engine/blob/main/README.md)。

### 密钥引用

密钥引用使用 `se://` URI 方案编写，可以标识特定密钥，也可以通过领域结构模式匹配多个密钥。例如：

- `se://docker/auth/hub/alice` — 解析为特定密钥，Alice 的 Docker Hub 凭据。
- `se://docker/auth/hub/*` — 匹配直接存储在 Docker Hub 下的每个凭据。
- `se://docker/auth/**` — 匹配所有注册表中的每个 Docker 认证密钥。

解析会扇出到其模式与引用匹配的每个插件，因此即使是特定 ID，如果多个插件在该 ID 下存储了密钥，也可以返回多个值。相同的引用可以在不同环境和存储后端中重复使用，无需重写 Compose 文件或应用程序配置。例如，它可能在开发中解析为本地操作系统密钥链，在 CI 或服务器上解析为生产密钥库。

引擎在两个上下文中解析这些引用：

#### 容器

在 Docker 接受环境变量值的任何地方，编写 `se://<id|pattern>`，引擎会在容器启动之前解析它。

使用 `docker run -e`：

```sh
docker run --rm -e OPENAI_API_KEY=se://openai/api-key busybox sh -c 'echo "$OPENAI_API_KEY"'
```

在 Compose 文件的 `environment:` 下：

```yaml
services:
  app:
    image: your/image
    environment:
      DB_PASSWORD: se://postgres/prod/app-user
```

注意：`docker compose build` 尚不支持。

#### 主机命令

`docker pass run` 包装任何主机进程，并在执行之前解析其环境中的 `se://` 引用。任何值形式为 `se://<id|pattern>` 的环境变量都会被替换为解析后的密钥；其他所有内容都会原封不动地传递。

```sh
GH_TOKEN=se://gh-token docker pass run -- gh repo list
```

#### 标识符

密钥 ID 是分层的、类似路径的字符串。组件由 `/` 分隔；每个组件可以包含 `A-Z`、`a-z`、`0-9`、`.`、`-`、`_` 或 `:`。不允许前导、尾随或空组件。匹配区分大小写。可预测的领域/命名空间结构（例如 `docker/auth/<registry>`、`docker/db/<env>/password`）使自动化和访问控制更容易。

#### 模式

模式遵循与标识符相同的规则，并增加两个额外的标记：

- `*` — 恰好匹配一个组件。
- `**` — 匹配零个或多个组件。

通配符必须占据整个组件（例如 `auth/*/token` 有效；`auth/foo*` 无效），并且单个组件最多可以包含 `*` 或 `**` 中的一个。

模式示例：

- `docker/auth/**` — 任何子领域中的每个 Docker 认证密钥。
- `myrealm/*/password` — `myrealm` 下深度为一级的密码条目。
- `**` — 全部匹配。

#### 路由

当容器引用 `se://<id|pattern>` 时，引擎会将查找扇出到其声明模式与 `<id|pattern>` 匹配的每个插件，并合并它们的响应。如果没有插件匹配，查找失败，容器不会启动。

### 插件管理

使用 CLI 检查已加载和可用的插件：

```sh
docker pass plugins ls
```

标记为**可配置**的插件可以在运行时启用或禁用：

```sh
docker pass plugins enable <name>
docker pass plugins disable <name>
```

### 插件

#### 操作系统密钥链

- **插件名称：** `docker-pass`
- **存储后端：** 本地操作系统密钥链，通过特定于平台的 API 访问：
  - **Windows：** Windows Credential Manager API
  - **macOS：** Keychain Services API
  - **Linux：** `org.freedesktop.secrets` API（需要 DBus 和 Secret Service 提供者，如 `gnome-keyring` 或 `kdewallet`）
- **用途：** 保存您直接使用 `docker pass` 存储的密钥（以及其他插件使用的内部密钥，例如 1Password 服务账户令牌）。始终开启；不可配置。

#### 1Password（可配置）

每个项目在最多三个候选 ID 下匹配请求的模式：

1. **原始项目 ID** — 1Password 分配的不透明字母数字 ID（例如 `alphanumeric_26char`）。
2. **`<vault-id>/<title>`** — 密钥库 ID 与项目的规范化标题连接。
3. **`<vault-name>/<title>`** — 密钥库显示名称与项目的规范化标题连接。

规范化（应用于密钥库名称和标题）遵循 1Password 的 [secret-reference 语法](https://developer.1password.com/docs/cli/secret-reference-syntax/)：空格变为 `-`，`(` 和 `)` 被删除，`/` 和 `&` 变为 `_`，`[a-zA-Z0-9-._]` 之外的任何剩余字符都将被删除，结果小写。遵循 1Password 的匹配规则使插件不区分大小写，因此现有的 `op://` 引用可以按原样重用。不产生有效 ID 的候选项会被静默跳过，因此具有不寻常名称的项目仍然可以通过其他形式之一进行匹配。

##### CLI 版本

- **插件名称：** `1password-cli`
- **认证方式：** 委托给 [`op` CLI](https://developer.1password.com/docs/cli/)。您需要安装 `op` 并拥有活动的 1Password 会话。在 macOS 上，这通常意味着启用了生物识别解锁的 1Password 桌面应用程序；在其他平台上，使用 `op signin`。
- **设置：** 无需管理令牌。如果您的本地 `op` 已登录，插件即可解析密钥。
- **行为：** 当 Docker Desktop 启动时，插件执行所有项目的初始获取，这会触发 1Password 授权提示。然后定期刷新生成的缓存。
- **致命错误：** 插件将一些条件视为不可恢复并停止自身而不是重试：
  - 在 `PATH` 上找不到 `op` 二进制文件，
  - 用户关闭或让 1Password 授权提示超时。

  当发生这种情况时，插件在 `docker pass plugins ls` 中报告为崩溃。解决根本问题（安装 `op`，登录，接受提示）并使用 `docker pass plugins enable 1password-cli` 重新启用插件。
- **启用 / 禁用：**
  ```sh
  docker pass plugins enable 1password-cli
  docker pass plugins disable 1password-cli
  ```

##### 服务账户令牌版本

- **插件名称：** `1password-sdk`
- **认证方式：** 使用官方 1Password Go SDK 和 [服务账户令牌](https://developer.1password.com/docs/service-accounts/get-started/)，该令牌范围限定为您要公开的密钥库。
- **设置：** 在 stdin 上提供一次令牌。它存储在操作系统密钥链中，并在同一步骤中启用插件：
  ```sh
  echo "$OP_SERVICE_ACCOUNT_TOKEN" | docker pass plugins 1password setup
  ```
- **清理：** 删除令牌并禁用插件：
  ```sh
  docker pass plugins 1password purge
  ```

### 反馈和 SDK

使用 [github.com/docker/secrets-engine](https://github.com/docker/secrets-engine) 的 Go SDK 将密钥解析集成到您自己的代码中，构建自定义客户端或编写新插件。

有功能请求或遇到错误？请在 [github.com/docker/secrets-engine/issues](https://github.com/docker/secrets-engine/issues) 提交问题。

## 示例

### 在容器中使用密钥链密钥

创建密钥：

```console
$ docker pass set GH_TOKEN=123456789
```

从 STDIN 创建密钥：

```console
echo "my_val" | docker pass set GH_TOKEN
```

运行使用该密钥的容器：

```console
$ docker run -e GH_TOKEN= -dt --name demo busybox
```

从容器内部检查密钥：

```console
$ docker exec demo sh -c 'echo $GH_TOKEN'
123456789
```

显式将密钥分配给不同的环境变量：

```console
$ docker run -e GITHUB_TOKEN=se://GH_TOKEN -dt --name demo busybox
```

### 在 Compose 中使用密钥链密钥

存储密钥：

```console
$ docker pass set myapp/anthropic/api-key=sk-ant-...
$ docker pass set myapp/postgres/password=s3cr3t
```

```yaml
services:
  api:
    image: service1
    environment:
      - ANTHROPIC_API_KEY=se://myapp/anthropic/api-key
      - POSTGRES_PASSWORD=se://myapp/postgres/password

  worker:
    image: service2
    command: worker
    environment:
      - ANTHROPIC_API_KEY=se://myapp/anthropic/api-key

  db:
    image: postgres:17
    environment:
      - POSTGRES_PASSWORD=se://myapp/postgres/password
```

## 子命令

| 命令 | 描述 |
|---------|-------------|
| [`docker pass get`](/reference/cli/docker/pass/get) | 从密钥存储中获取密钥。 |
| [`docker pass ls`](/reference/cli/docker/pass/ls) | 列出本地密钥链中的所有密钥。 |
| [`docker pass plugins`](/reference/cli/docker/pass/plugins/) | 管理密钥引擎插件。 |
| [`docker pass rm`](/reference/cli/docker/pass/rm) | 从本地密钥链中删除密钥。 |
| [`docker pass run`](/reference/cli/docker/pass/run) | 运行命令并解析 `se://` 环境引用。 |
| [`docker pass set`](/reference/cli/docker/pass/set) | 设置密钥 |
