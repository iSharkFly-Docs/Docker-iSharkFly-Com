---
title: docker
description: Docker CLI 的基础命令。
---

# docker

**描述：** Docker CLI 的基础命令。

## 描述

根据您的 Docker 系统配置，您可能需要在每个 `docker` 命令前加上 `sudo`。为了避免使用 `sudo` 执行 `docker` 命令，系统管理员可以创建一个名为 `docker` 的 Unix 组并将用户添加到该组中。

有关安装 Docker 或 `sudo` 配置的更多信息，请参阅您的操作系统的[安装说明](https://docs.docker.com/install/)。

### 显示帮助文本

要列出任何命令的帮助信息，只需执行该命令，后面跟上 `--help` 选项。

```console
$ docker run --help

Usage: docker run [OPTIONS] IMAGE [COMMAND] [ARG...]

Create and run a new container from an image

Options:
      --add-host value             Add a custom host-to-IP mapping (host:ip) (default [])
  -a, --attach value               Attach to STDIN, STDOUT or STDERR (default [])
<...>
```

### 环境变量

以下环境变量控制 `docker` 命令行客户端的行为：

| 变量                          | 描述                                                                                                                                                                                                                                                       |
| :---------------------------- |:-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `DOCKER_API_VERSION`          | 覆盖协商的 API 版本用于调试（例如 `1.19`）                                                                                                                                                                                            |
| `DOCKER_CERT_PATH`            | 认证密钥的位置。此变量被 `docker` CLI 和 [`dockerd` 守护进程](/reference/cli/dockerd)同时使用                                                                                                   |
| `DOCKER_CONFIG`               | 客户端配置文件的位置。                                                                                                                                                                                                                                  |
| `DOCKER_CONTEXT`              | 要使用的 `docker context` 名称（覆盖 `DOCKER_HOST` 环境变量和使用 `docker context use` 设置的默认上下文）                                                                                                                                           |
| `DOCKER_CUSTOM_HEADERS`       | （实验性）配置客户端发送的[自定义 HTTP 头](#custom-http-headers)。头必须以逗号分隔的 `name=value` 对列表提供。这相当于配置文件中的 `HttpHeaders` 字段。             |
| `DOCKER_DEFAULT_PLATFORM`     | 接受 `--platform` 标志的命令的默认平台。                                                                                                                                                                                                    |
| `DOCKER_HIDE_LEGACY_COMMANDS` | 设置后，Docker 在 `docker help` 输出中隐藏 "传统" 顶级命令（如 `docker rm` 和 `docker pull`），只打印每个对象类型的 `Management commands`（例如 `docker container`）。这可能在未来的版本中成为默认设置。      |
| `DOCKER_HOST`                 | 要连接的守护进程套接字。                                                                                                                                                                                                                                      |
| `DOCKER_TLS`                  | 为 `docker` CLI 建立的连接启用 TLS（相当于 `--tls` 命令行选项）。设置为非空值以启用 TLS。请注意，如果设置了任何其他 TLS 选项，TLS 会自动启用。                                      |
| `DOCKER_TLS_VERIFY`           | 设置后，Docker 使用 TLS 并验证远程。此变量被 `docker` CLI 和 [`dockerd` 守护进程](/reference/cli/dockerd)同时使用                                                                                       |
| `BUILDKIT_PROGRESS`           | 使用 [BuildKit 后端](/build/buildkit/)进行[构建](/reference/cli/docker/image/build)时设置进度输出类型（`auto`、`plain`、`tty`、`rawjson`）。使用 plain 显示容器输出（默认 `auto`）。 |
| `NO_COLOR`                    | 根据 https://no-color.org/ 禁用输出中的任何 ANSI 转义码
                                                                                                             |

由于 Docker 是使用 Go 开发的，您还可以使用 Go 运行时使用的任何环境变量。特别是，您可能会发现以下这些很有用：

| 变量      | 描述                                                                    |
|:--------------|:-------------------------------------------------------------------------------|
| `HTTP_PROXY`  | HTTP 请求的代理 URL，除非被 NoProxy 覆盖。                      |
| `HTTPS_PROXY` | HTTPS 请求的代理 URL，除非被 NoProxy 覆盖。                     |
| `NO_PROXY`    | 逗号分隔的值，指定应从代理中排除的主机。 |

有关这些变量的详细信息，请参阅 [Go 规范](https://pkg.go.dev/golang.org/x/net/http/httpproxy#Config)。

### 选项类型

单字符命令行选项可以组合，因此您可以写 `docker run -it --name test busybox sh`，而不是输入 `docker run -i -t --name test busybox sh`。

#### 布尔值

布尔选项采用 `-d=false` 的形式。您在帮助文本中看到的值是默认值，如果您**不**指定该标志，该值将被设置。如果您指定一个没有值的布尔标志，这将把标志设置为 `true`，无论默认值是什么。

例如，运行 `docker run -d` 将把值设置为 `true`，因此您的容器**将**在"分离"模式下在后台运行。

默认为 `true` 的选项（例如 `docker build --rm=true`）只能通过显式设置为 `false` 来设置为非默认值：

```console
$ docker build --rm=false .
```

#### 多值

您可以在单个命令行中多次指定 `-a=[]` 之类的选项，例如在这些命令中：

```console
$ docker run -a stdin -a stdout -i -t ubuntu /bin/bash

$ docker run -a stdin -a stdout -a stderr ubuntu /bin/ls
```

有时，多个选项可能需要更复杂的值字符串，如 `-v`：

```console
$ docker run -v /host:/container example/mysql
```

> [!NOTE]
> 由于 `pty` 实现的限制，不要同时使用 `-t` 和 `-a stderr` 选项。在 `pty` 模式下，所有 `stderr` 都简单地转到 `stdout`。

#### 字符串和整数

像 `--name=""` 这样的选项期望一个字符串，它们只能指定一次。像 `-c=0` 这样的选项期望一个整数，它们也只能指定一次。

### 配置文件

默认情况下，Docker 命令行将其配置文件存储在 `$HOME` 目录内名为 `.docker` 的目录中。

Docker 管理配置目录中的大多数文件，您不应修改它们。但是，您可以修改 `config.json` 文件来控制 `docker` 命令行为的某些方面。

您可以使用环境变量或命令行选项修改 `docker` 命令的行为。您还可以在 `config.json` 中使用选项来修改某些相同的行为。如果设置了环境变量和 `--config` 标志，则标志优先于环境变量。命令行选项覆盖环境变量，环境变量覆盖您在 `config.json` 文件中指定的属性。

#### 更改 `.docker` 目录

要指定不同的目录，请使用 `DOCKER_CONFIG` 环境变量或 `--config` 命令行选项。如果两者都指定，则 `--config` 选项覆盖 `DOCKER_CONFIG` 环境变量。下面的示例使用位于 `~/testconfigs/` 目录中的 `config.json` 文件覆盖 `docker ps` 命令。

```console
$ docker --config ~/testconfigs/ ps
```

此标志仅适用于正在运行的任何命令。对于持久配置，您可以在 shell 中设置 `DOCKER_CONFIG` 环境变量（例如 `~/.profile` 或 `~/.bashrc`）。下面的示例将新目录设置为 `HOME/newdir/.docker`。

```console
$ echo export DOCKER_CONFIG=$HOME/newdir/.docker > ~/.profile
```

### Docker CLI 配置文件（`config.json`）属性

<a name="configjson-properties"><!-- included for deep-links to old section --></a>

使用 Docker CLI 配置自定义 `docker` CLI 的设置。配置文件使用 JSON 格式和属性：

默认情况下，配置文件存储在 `~/.docker/config.json` 中。请参阅[更改 `.docker` 目录](#change-the-docker-directory)部分以使用不同的位置。

> [!WARNING]
> 配置文件和 `~/.docker` 配置目录中的其他文件可能包含敏感信息，例如代理的身份验证信息或镜像仓库的凭据（取决于您的凭据存储）。在与他人共享之前，请查看配置文件的内容，并防止将文件提交到版本控制。

#### 自定义命令的默认输出格式

这些字段允许您自定义某些命令的默认输出格式（如果未提供 `--format` 标志）。

| 属性               | 描述                                                                                                                                                                                                    |
| :--------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `configFormat`         | `docker config ls` 输出的自定义默认格式。有关支持的格式化指令列表，请参阅 [`docker config ls`](/reference/cli/docker/config/ls#format)。                   |
| `imagesFormat`         | `docker images` / `docker image ls` 输出的自定义默认格式。有关支持的格式化指令列表，请参阅 [`docker images`](/reference/cli/docker/image/ls#format)。      |
| `networksFormat`       | `docker network ls` 输出的自定义默认格式。有关支持的格式化指令列表，请参阅 [`docker network ls`](/reference/cli/docker/network/ls#format)。                |
| `nodesFormat`          | `docker node ls` 输出的自定义默认格式。有关支持的格式化指令列表，请参阅 [`docker node ls`](/reference/cli/docker/node/ls#format)。                         |
| `pluginsFormat`        | `docker plugin ls` 输出的自定义默认格式。有关支持的格式化指令列表，请参阅 [`docker plugin ls`](/reference/cli/docker/plugin/ls#format)。                   |
| `psFormat`             | `docker ps` / `docker container ps` 输出的自定义默认格式。有关支持的格式化指令列表，请参阅 [`docker ps`](/reference/cli/docker/container/ls#format)。      |
| `secretFormat`         | `docker secret ls` 输出的自定义默认格式。有关支持的格式化指令列表，请参阅 [`docker secret ls`](/reference/cli/docker/secret/ls#format)。                   |
| `serviceInspectFormat` | `docker service inspect` 输出的自定义默认格式。有关支持的格式化指令列表，请参阅 [`docker service inspect`](/reference/cli/docker/service/inspect#format)。 |
| `servicesFormat`       | `docker service ls` 输出的自定义默认格式。有关支持的格式化指令列表，请参阅 [`docker service ls`](/reference/cli/docker/service/ls#format)。                |
| `statsFormat`          | `docker stats` 输出的自定义默认格式。有关支持的格式化指令列表，请参阅 [`docker stats`](/reference/cli/docker/container/stats#format)。                     |
| `tasksFormat`          | `docker stack ps` 输出的自定义默认格式。有关支持的格式化指令列表，请参阅 [`docker stack ps`](/reference/cli/docker/stack/ps#format)。                      |
| `volumesFormat`        | `docker volume ls` 输出的自定义默认格式。有关支持的格式化指令列表，请参阅 [`docker volume ls`](/reference/cli/docker/volume/ls#format)。                   |

#### 自定义 HTTP 头

`HttpHeaders` 属性指定要包含在从 Docker 客户端发送到守护进程的所有消息中的一组头。Docker 不会尝试解释或理解这些头；它只是将它们放入消息中。Docker 不允许这些头更改它为自身设置的任何头。

或者，使用 `DOCKER_CUSTOM_HEADERS` [环境变量](#environment-variables)，该变量在 v27.1 及更高版本中可用。此环境变量是实验性的，其确切行为可能会改变。

#### 凭据存储选项

`credsStore` 属性指定一个外部二进制文件作为默认凭据存储。设置此属性后，`docker login` 将尝试将凭据存储在由 `docker-credential-<value>` 指定的二进制文件中，该文件在 `$PATH` 上可见。如果未设置此属性，凭据将存储在 CLI 配置文件的 `auths` 属性中。有关更多信息，请参阅 [`docker login` 文档中的**凭据存储**部分](/reference/cli/docker/login#credential-stores)

`credHelpers` 属性指定一组凭据助手，在存储和检索特定仓库的凭据时优先使用而不是 `credsStore` 或 `auths`。如果设置了此属性，在存储或检索特定仓库的凭据时将使用二进制文件 `docker-credential-<value>`。有关更多信息，请参阅 [`docker login` 文档中的**凭据助手**部分](/reference/cli/docker/login#credential-helpers)

#### 容器的自动代理配置

`proxies` 属性指定要在容器上自动设置的代理环境变量，并在 `docker build` 期间用作 `--build-arg` 设置在容器上。可以配置一组 `"default"` 代理，它将用于客户端连接的任何 Docker 守护进程，或者为每个主机（Docker 守护进程）配置，例如 `https://docker-daemon1.example.com`。可以为每个环境设置以下属性：

| 属性       | 描述                                                                                             |
|:---------------|:--------------------------------------------------------------------------------------------------------|
| `httpProxy`    | 容器的 `HTTP_PROXY` 和 `http_proxy` 的默认值，以及 `docker build` 上的 `--build-arg`   |
| `httpsProxy`   | 容器的 `HTTPS_PROXY` 和 `https_proxy` 的默认值，以及 `docker build` 上的 `--build-arg` |
| `ftpProxy`     | 容器的 `FTP_PROXY` 和 `ftp_proxy` 的默认值，以及 `docker build` 上的 `--build-arg`     |
| `noProxy`      | 容器的 `NO_PROXY` 和 `no_proxy` 的默认值，以及 `docker build` 上的 `--build-arg`       |
| `allProxy`     | 容器的 `ALL_PROXY` 和 `all_proxy` 的默认值，以及 `docker build` 上的 `--build-arg`     |

这些设置仅用于配置容器的代理设置，不用作 `docker` CLI 或 `dockerd` 守护进程的代理设置。有关为 CLI 和守护进程配置代理设置，请参阅[环境变量](#environment-variables)部分和[守护进程代理配置](/engine/daemon/proxy)指南。

> [!WARNING]
> 代理设置可能包含敏感信息（例如，如果代理需要身份验证）。环境变量以纯文本形式存储在容器的配置中，因此可以通过远程 API 检查，或在使用 `docker commit` 时提交到镜像。
{ .warning }

#### 从容器分离的默认键序列

一旦连接到容器，用户可以使用 `CTRL-p CTRL-q` 键序列从容器分离并保持其运行。此分离键序列可使用 `detachKeys` 属性进行自定义。为该属性指定一个 `<sequence>` 值。`<sequence>` 的格式是逗号分隔的字母 [a-Z] 列表，或 `ctrl-` 与以下任一项的组合：

* `a-z`（单个小写字母字符）
* `@`（at 符号）
* `[`（左方括号）
* `\\`（两个反斜杠）
* `_`（下划线）
* `^`（插入符号）

您的自定义适用于使用 Docker 客户端启动的所有容器。用户可以在每个容器的基础上覆盖您的自定义或默认键序列。为此，用户在 `docker attach`、`docker exec`、`docker run` 或 `docker start` 命令中指定 `--detach-keys` 标志。

#### CLI 插件选项

`plugins` 属性包含特定于 CLI 插件的设置。键是插件名称，值是选项的进一步映射，这些选项特定于该插件。

#### 示例配置文件

以下是一个示例 `config.json` 文件，说明了各种字段使用的格式：

```json
{
  "HttpHeaders": {
    "MyHeader": "MyValue"
  },
  "psFormat": "table {{.ID}}\\t{{.Image}}\\t{{.Command}}\\t{{.Labels}}",
  "imagesFormat": "table {{.ID}}\\t{{.Repository}}\\t{{.Tag}}\\t{{.CreatedAt}}",
  "pluginsFormat": "table {{.ID}}\t{{.Name}}\t{{.Enabled}}",
  "statsFormat": "table {{.Container}}\t{{.CPUPerc}}\t{{.MemUsage}}",
  "servicesFormat": "table {{.ID}}\t{{.Name}}\t{{.Mode}}",
  "secretFormat": "table {{.ID}}\t{{.Name}}\t{{.CreatedAt}}\t{{.UpdatedAt}}",
  "configFormat": "table {{.ID}}\t{{.Name}}\t{{.CreatedAt}}\t{{.UpdatedAt}}",
  "serviceInspectFormat": "pretty",
  "nodesFormat": "table {{.ID}}\t{{.Hostname}}\t{{.Availability}}",
  "detachKeys": "ctrl-e,e",
  "credsStore": "secretservice",
  "credHelpers": {
    "awesomereg.example.org": "hip-star",
    "unicorn.example.com": "vcbait"
  },
  "plugins": {
    "plugin1": {
      "option": "value"
    },
    "plugin2": {
      "anotheroption": "anothervalue",
      "athirdoption": "athirdvalue"
    }
  },
  "proxies": {
    "default": {
      "httpProxy":  "http://user:pass@example.com:3128",
      "httpsProxy": "https://my-proxy.example.com:3129",
      "noProxy":    "intra.mycorp.example.com",
      "ftpProxy":   "http://user:pass@example.com:3128",
      "allProxy":   "socks://example.com:1234"
    },
    "https://manager1.mycorp.example.com:2377": {
      "httpProxy":  "http://user:pass@example.com:3128",
      "httpsProxy": "https://my-proxy.example.com:3129"
    }
  }
}
```

#### 实验性功能

实验性功能提供对未来产品功能的早期访问。这些功能旨在用于测试和反馈，它们可能在不同版本之间发生变化而不发出警告，或者可能在未来版本中完全删除。

从 Docker 20.10 开始，实验性 CLI 功能默认启用，无需配置即可启用它们。

#### Notary

如果使用自己的 notary 服务器和自签名证书或内部证书颁发机构，您需要将证书放置在 Docker 配置目录中的 `tls/<registry_url>/ca.crt`。

或者，您可以通过将证书添加到系统的根证书颁发机构列表来全局信任该证书。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--config` | `/root/.docker` | 客户端配置文件的位置 |
| `-c`, `--context` |  | 用于连接到守护进程的上下文名称（覆盖 DOCKER_HOST 环境变量和使用 `docker context use` 设置的默认上下文） |
| `-D`, `--debug` |  | 启用调试模式 |
| `-H`, `--host` |  | 要连接的守护进程套接字 |
| `-l`, `--log-level` | `info` | 设置日志级别（`debug`、`info`、`warn`、`error`、`fatal`） |
| `--tls` |  | 使用 TLS；由 --tlsverify 隐含 |
| `--tlscacert` | `/root/.docker/ca.pem` | 仅信任由此 CA 签名的证书 |
| `--tlscert` | `/root/.docker/cert.pem` | TLS 证书文件的路径 |
| `--tlskey` | `/root/.docker/key.pem` | TLS 密钥文件的路径 |
| `--tlsverify` |  | 使用 TLS 并验证远程 |

## 示例

### 指定守护进程主机（-H, --host） {#host}

您可以使用 `-H`、`--host` 标志在调用 `docker` 命令时指定要使用的套接字。您可以使用以下协议：

| 方案                                 | 描述               | 示例                          |
|----------------------------------------|---------------------------|----------------------------------|
| `unix://[<path>]`                      | Unix 套接字               | `unix:///var/run/docker.sock`    |
| `tcp://[<IP or host>[:port]]`          | TCP 连接            | `tcp://174.17.0.1:2376`          |
| `ssh://[username@]<IP or host>[:port]` | SSH 连接            | `ssh://user@192.168.64.5`        |
| `npipe://[<name>]`                     | 命名管道（仅限 Windows） | `npipe:////./pipe/docker_engine` |

如果您不指定 `-H` 标志，并且您没有使用自定义[上下文](https://docs.docker.com/engine/context/working-with-contexts)，命令使用以下默认套接字：

- macOS 和 Linux 上的 `unix:///var/run/docker.sock`
- Windows 上的 `npipe:////./pipe/docker_engine`

要实现类似的效果而无需为每个命令指定 `-H` 标志，您还可以[创建一个上下文](/reference/cli/docker/context/create)，或者使用 [`DOCKER_HOST` 环境变量](#environment-variables)。

有关 `-H` 标志的更多信息，请参阅[守护进程套接字选项](/reference/cli/dockerd#daemon-socket-option)。

#### 使用 TCP 套接字

以下示例显示如何通过 TCP 调用 `docker ps`，连接到 IP 地址为 `174.17.0.1`、侦听端口 `2376` 的远程守护进程：

```console
$ docker -H tcp://174.17.0.1:2376 ps
```

> [!NOTE]
> 按照惯例，Docker 守护进程使用端口 `2376` 进行安全的 TLS 连接，使用端口 `2375` 进行不安全的非 TLS 连接。

#### 使用 SSH 套接字

当您使用 SSH 在远程守护进程上调用命令时，请求将转发到 SSH 主机上的 `/var/run/docker.sock` Unix 套接字。

```console
$ docker -H ssh://user@192.168.64.5 ps
```

您可以通过在 SSH 地址的末尾附加路径组件来选择性地指定套接字的位置。

```console
$ docker -H ssh://user@192.168.64.5/var/run/docker.sock ps
```

## 子命令

| 命令 | 描述 |
|---------|-------------|
| [`docker builder`](/reference/cli/docker/builder/) | 管理构建 |
| [`docker buildx`](/reference/cli/docker/buildx/) | Docker Buildx |
| [`docker checkpoint`](/reference/cli/docker/checkpoint/) | 管理检查点 |
| [`docker compose`](/reference/cli/docker/compose/) | Docker Compose |
| [`docker config`](/reference/cli/docker/config/) | 管理 Swarm 配置 |
| [`docker container`](/reference/cli/docker/container/) | 管理容器 |
| [`docker context`](/reference/cli/docker/context/) | 管理上下文 |
| [`docker debug`](/reference/cli/docker/debug) | 获取任何容器或镜像的 shell。调试 `docker exec` 的替代方案。 |
| [`docker desktop`](/reference/cli/docker/desktop/) | Docker Desktop |
| [`docker dhi`](/reference/cli/docker/dhi/) | 用于管理 Docker Hardened Images 的 CLI |
| [`docker image`](/reference/cli/docker/image/) | 管理镜像 |
| [`docker init`](/reference/cli/docker/init) | 为您的项目创建 Docker 相关的启动文件 |
| [`docker inspect`](/reference/cli/docker/inspect) | 返回 Docker 对象的低级信息 |
| [`docker login`](/reference/cli/docker/login) | 向仓库进行身份验证 |
| [`docker logout`](/reference/cli/docker/logout) | 从仓库注销 |
| [`docker manifest`](/reference/cli/docker/manifest/) | 管理 Docker 镜像清单和清单列表 |
| [`docker mcp`](/reference/cli/docker/mcp/) | 管理 MCP 服务器和客户端 |
| [`docker model`](/reference/cli/docker/model/) | Docker Model Runner |
| [`docker network`](/reference/cli/docker/network/) | 管理网络 |
| [`docker node`](/reference/cli/docker/node/) | 管理 Swarm 节点 |
| [`docker offload`](/reference/cli/docker/offload/) | 从 CLI 控制 Docker Offload |
| [`docker pass`](/reference/cli/docker/pass/) | 管理本地操作系统密钥链密钥。 |
| [`docker plugin`](/reference/cli/docker/plugin/) | 管理插件 |
| [`docker scout`](/reference/cli/docker/scout/) | Docker Scout 的命令行工具 |
| [`docker search`](/reference/cli/docker/search) | 在 Docker Hub 中搜索镜像 |
| [`docker secret`](/reference/cli/docker/secret/) | 管理 Swarm 密钥 |
| [`docker service`](/reference/cli/docker/service/) | 管理 Swarm 服务 |
| [`docker stack`](/reference/cli/docker/stack/) | 管理 Swarm 堆栈 |
| [`docker swarm`](/reference/cli/docker/swarm/) | 管理 Swarm |
| [`docker system`](/reference/cli/docker/system/) | 管理 Docker |
| [`docker trust`](/reference/cli/docker/trust/) | 管理 Docker 镜像的信任 |
| [`docker version`](/reference/cli/docker/version) | 显示 Docker 版本信息 |
| [`docker volume`](/reference/cli/docker/volume/) | 管理卷 |
