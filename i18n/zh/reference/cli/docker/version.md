---
title: docker version
description: 显示 Docker 版本信息
---

# docker version

**描述：** 显示 Docker 版本信息

**用法：** `docker version [OPTIONS]`

## 描述

version 命令打印所有独立版本控制的 Docker 组件的当前版本号。使用 [`--format`](#format) 选项自定义输出。

version 命令（`docker version`）输出 Docker 组件的版本号，而 `--version` 标志（`docker --version`）输出您正在使用的 Docker CLI 的版本号。

### 默认输出

默认输出将所有版本信息分为两个部分；`Client` 部分包含有关 Docker CLI 和客户端组件的信息，`Server` 部分包含有关 Docker Engine 以及 Docker Engine 使用的组件（例如 containerd 和 runc OCI Runtimes）的信息。

显示的信息可能因您安装 Docker 的方式和使用的组件而异。以下示例显示了在运行 Docker Desktop 的 macOS 机器上的输出：

```console
$ docker version

Client: Docker Engine - Community
 Version:           28.5.1
 API version:       1.51
 Go version:        go1.24.8
 Git commit:        e180ab8
 Built:             Wed Oct  8 12:16:17 2025
 OS/Arch:           darwin/arm64
 Context:           remote-test-server

Server: Docker Desktop 4.19.0 (12345)
 Engine:
  Version:          27.5.1
  API version:      1.47 (minimum version 1.24)
  Go version:       go1.22.11
  Git commit:       4c9b3b0
  Built:            Wed Jan 22 13:41:24 2025
  OS/Arch:          linux/amd64
  Experimental:     true
 containerd:
  Version:          v1.7.25
  GitCommit:        bcc810d6b9066471b0b6fa75f557a15a1cbf31bb
 runc:
  Version:          1.2.4
  GitCommit:        v1.2.4-0-g6c52b3f
 docker-init:
  Version:          0.19.0
  GitCommit:        de40ad0
```

### 客户端和服务器版本

Docker 使用客户端/服务器架构，这允许您在本地机器上使用 Docker CLI 来控制在远程机器上运行的 Docker Engine，该远程机器可以是（例如）在云中运行的机器或虚拟机内的机器。

以下示例将 Docker CLI 切换为使用名为 `remote-test-server` 的[上下文](/reference/cli/docker/context/)，该上下文在 Linux 服务器上运行较旧版本的 Docker Engine：

```console
$ docker context use remote-test-server
remote-test-server

$ docker version

Client: Docker Engine - Community
 Version:           28.5.1
 API version:       1.51
 Go version:        go1.24.8
 Git commit:        e180ab8
 Built:             Wed Oct  8 12:16:17 2025
 OS/Arch:           darwin/arm64
 Context:           remote-test-server

Server: Docker Engine - Community
 Engine:
  Version:          27.5.1
  API version:      1.47 (minimum version 1.24)
  Go version:       go1.22.11
  Git commit:       4c9b3b0
  Built:            Wed Jan 22 13:41:24 2025
  OS/Arch:          linux/amd64
  Experimental:     true
 containerd:
  Version:          v1.7.25
  GitCommit:        bcc810d6b9066471b0b6fa75f557a15a1cbf31bb
 runc:
  Version:          1.2.4
  GitCommit:        v1.2.4-0-g6c52b3f
 docker-init:
  Version:          0.19.0
  GitCommit:        de40ad0
```

### API 版本和版本协商

客户端使用的 API 版本取决于 Docker CLI 连接的 Docker Engine。连接 Docker Engine 时，Docker CLI 和 Docker Engine 执行 API 版本协商，并选择 Docker CLI 和 Docker Engine 都支持的最高 API 版本。

例如，如果 CLI 连接到 Docker Engine 版本 27.5，它会降级到 API 版本 1.47（请参阅 [API 版本矩阵](/reference/api/engine/#api-version-matrix)以了解 Docker Engine 支持的 API 版本）：

```console
$ docker version --format '{{.Client.APIVersion}}'

1.47
```

请注意，API 版本也可以使用 `DOCKER_API_VERSION` 环境变量覆盖，这对于调试目的很有用，并且会禁用 API 版本协商。以下示例说明了设置 `DOCKER_API_VERSION` 环境变量的环境。取消设置环境变量会删除覆盖，并重新启用 API 版本协商：

```console
$ env | grep DOCKER_API_VERSION
DOCKER_API_VERSION=1.50

$ docker version --format '{{.Client.APIVersion}}'
1.50

$ unset DOCKER_API_VERSION
$ docker version --format '{{.Client.APIVersion}}'
1.51
```

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `-f`, `--format` |  | 使用自定义模板格式化输出：<br>'json':             以 JSON 格式打印<br>'TEMPLATE':         使用给定的 Go 模板打印输出。<br>有关使用模板格式化输出的更多信息，请参阅 https://docs.docker.com/go/formatting/ |

## 示例

### 格式化输出 (--format) {#format}

格式化选项（`--format`）使用 Go 模板美化打印输出，这允许您自定义输出格式，或从输出中获取特定信息。有关格式的详细信息，请参阅[格式化命令和日志输出](https://docs.docker.com/config/formatting/)页面。

### 获取服务器版本

```console
$ docker version --format '{{.Server.Version}}'

28.5.1
```

### 获取客户端 API 版本

以下示例打印客户端使用的 API 版本：

```console
$ docker version --format '{{.Client.APIVersion}}'

1.51
```

显示的版本是客户端和 Docker Engine 之间协商的 API 版本。有关更多信息，请参阅上面的 [API 版本和版本协商](#api-version-and-version-negotiation)。

### 转储原始 JSON 数据

```console
$ docker version --format '{{json .}}'

{"Client":"Version":"28.5.1","ApiVersion":"1.51", ...}
```
