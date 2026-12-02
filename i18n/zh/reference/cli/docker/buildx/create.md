---
title: docker buildx create
description: 创建新的构建器实例
---

# docker buildx create

**描述：** 创建新的构建器实例

**用法：** `docker buildx create [OPTIONS] [CONTEXT|ENDPOINT]`

## 描述

Create 创建一个指向 Docker 上下文或端点的新构建器实例，其中上下文是来自 `docker context ls` 的上下文名称，端点是 Docker 套接字的地址（例如 `DOCKER_HOST` 值）。

默认情况下，使用当前的 Docker 配置来确定上下文/端点值。

构建器实例是可以在其中调用构建的隔离环境。所有 Docker 上下文也获得默认的构建器实例。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--append` |  | 向构建器追加节点而不是更改它 |
| `--bootstrap` |  | 创建后引导构建器 |
| `--buildkitd-config` |  | BuildKit 守护进程配置文件 |
| `--buildkitd-flags` |  | BuildKit 守护进程标志 |
| `--driver` |  | 要使用的驱动（可用：`cloud`、`docker-container`、`kubernetes`、`remote`） |
| `--driver-opt` |  | 驱动的选项 |
| `--leave` |  | 从构建器中移除节点而不是更改它 |
| `--name` |  | 构建器实例名称 |
| `--node` |  | 使用给定名称创建/修改节点 |
| `--platform` |  | 当前节点的固定平台 |
| `--timeout` | `20s` | 覆盖加载构建器状态的默认超时时间 |
| `--use` |  | 设置当前构建器实例 |

## 示例

### 向现有构建器追加新节点（--append） {#append}

`--append` 标志将命令的操作更改为向由 `--name` 指定的现有构建器追加新节点。Buildx 将根据节点支持的平台为构建选择适当的节点。

```console
$ docker buildx create mycontext1
eager_beaver

$ docker buildx create --name eager_beaver --append mycontext2
eager_beaver
```

### 为 BuildKit 守护进程指定配置文件（--buildkitd-config） {#buildkitd-config}

```text
--buildkitd-config FILE
```

指定 BuildKit 守护进程要使用的配置文件。配置可以被 [`--buildkitd-flags`](#buildkitd-flags) 覆盖。
请参阅 [BuildKit 守护进程配置文件示例](https://github.com/moby/buildkit/blob/master/docs/buildkitd.toml.md)。

如果您不指定配置文件，Buildx 默认在以下位置查找：

* `$BUILDX_CONFIG/buildkitd.default.toml`
* `$DOCKER_CONFIG/buildx/buildkitd.default.toml`
* `~/.docker/buildx/buildkitd.default.toml`

请注意，如果您创建 `docker-container` 构建器并在 `buildkitd.toml` 配置中为注册表指定了证书，这些文件将被复制到容器中的 `/etc/buildkit/certs` 下，并且配置将更新以反映这一点。

### 为 BuildKit 守护进程指定选项（--buildkitd-flags） {#buildkitd-flags}

```text
--buildkitd-flags FLAGS
```

在启动 BuildKit 守护进程时添加标志。它们优先于由 [`--buildkitd-config`](#buildkitd-config) 指定的配置文件。有关可用标志，请参阅 `buildkitd --help`。

```text
--buildkitd-flags '--debug --debugaddr 0.0.0.0:6666'
```

#### BuildKit 守护进程网络模式

您可以使用由 [`--buildkitd-config`](#buildkitd-config) 指定的配置文件使用 `worker.oci.networkMode` 选项或此处的 `--oci-worker-net` 标志为 BuildKit 守护进程指定网络模式。默认值为 `auto`，可以是 `bridge`、`cni`、`host` 之一：

```text
--buildkitd-flags '--oci-worker-net bridge'
```

> [!NOTE]
> 自 BuildKit v0.13 起支持网络模式 "bridge"，并将在下一个 v0.14 中成为默认值。

### 设置要使用的构建器驱动（--driver） {#driver}

```text
--driver DRIVER
```

设置要使用的构建器驱动。驱动是 BuildKit 后端的配置。Buildx 支持以下驱动：

* `docker`（默认）
* `cloud`
* `docker-container`
* `kubernetes`
* `remote`

有关构建驱动的更多信息，请参阅[这里](/build/builders/drivers/)。

#### `docker` 驱动

使用内置于 Docker 守护进程中的构建器。使用此驱动，在 `buildx build` 上默认隐含 [`--load`](/reference/cli/docker/buildx/build#load) 标志。但是，当前不支持构建多平台镜像或导出缓存。

#### `cloud` 驱动

使用 Docker Build Cloud 构建器。有关 Docker Build Cloud 访问和设置，请参阅 [Docker Build Cloud 设置](/build-cloud/setup)。有关构建示例，请参阅[使用 Docker Build Cloud 构建](/build-cloud/usage)。

使用 `--driver cloud` 和构建器名称（格式为 `<account>/<builder>` 或 `cloud://<account>/<builder>`）将 Buildx 连接到现有的云构建器。您必须使用 `docker login` 登录并有权访问该构建器。

```console
$ docker buildx create --driver cloud --name cloud-builder --use org/builder
$ docker buildx create --driver cloud --name cloud-builder --use cloud://org/builder
```

当您不指定输出时，未标记的结果仍保留在云构建缓存中。如果使用 `--tag`，当构建针对单个平台并在一个云节点上运行时，Buildx 会自动加载镜像。有关加载行为、Docker 上下文和其他输出配置的详细信息，请参阅[从 Docker Build Cloud 加载结果](/build/exporters/)。

当 `buildx create` 解析 Build Cloud 构建器组时，每个服务实例成为一个 Buildx 节点。`--append` 要求已解析的实例名称在 Buildx 构建器中是唯一的。已解析的云节点是创建时快照；在 Build Cloud 成员或放置更改后重新创建 Buildx 构建器以刷新拓扑。

#### `docker-container` 驱动

使用将通过 Docker 生成的 BuildKit 容器。使用此驱动，支持构建多平台镜像和导出缓存。

与 `docker` 驱动不同，构建的镜像不会自动出现在 `docker images` 中，需要使用 [`build --load`](/reference/cli/docker/buildx/build#load) 来实现。

#### `kubernetes` 驱动

使用 Kubernetes pod。使用此驱动，您可以使用定义的 BuildKit 容器镜像启动 pod 来构建镜像。

无根模式（`--driver-opt rootless=true`）需要 Kubernetes v1.30 或更高版本，并支持 `securityContext.appArmorProfile`，该功能在 v1.31 中是稳定的。

与 `docker` 驱动不同，构建的镜像不会自动出现在 `docker images` 中，需要使用 [`build --load`](/reference/cli/docker/buildx/build#load) 来实现。

#### `remote` 驱动

通过任意连接使用 BuildKit 守护进程的远程实例。使用此驱动，您可以手动创建和管理 buildkit 的实例，并配置 buildx 指向它。

与 `docker` 驱动不同，构建的镜像不会自动出现在 `docker images` 中，需要使用 [`build --load`](/reference/cli/docker/buildx/build#load) 来实现。

### 设置额外的驱动特定选项（--driver-opt） {#driver-opt}

```text
--driver-opt OPTIONS
```

传递额外的驱动特定选项。
有关可用驱动选项的信息，请参阅特定驱动的详细文档：

* [`docker` 驱动](/build/builders/drivers/docker)
* [`docker-container` 驱动](/build/builders/drivers/docker-container)
* [`kubernetes` 驱动](/build/builders/drivers/kubernetes)
* [`remote` 驱动](/build/builders/drivers/remote)

使用 `BUILDX_DEFAULT_POLICY=1` 时，`docker-container` 驱动在创建构建器之前会验证已签名的 `moby/buildkit` 构建器镜像标签。要显式绕过此验证，请设置 `allow-untrusted-image=true`。例如：

```console
$ BUILDX_DEFAULT_POLICY=1 docker buildx create --driver docker-container \
    --driver-opt allow-untrusted-image=true
```

仅对您信任的镜像使用此选项。它会禁用新构建器节点的构建器镜像验证。

### 从构建器中移除节点（--leave） {#leave}

`--leave` 标志将命令的操作更改为从构建器中移除节点。需要使用 `--name` 指定构建器，并使用 `--node` 设置要移除的节点。

```console
$ docker buildx create --name mybuilder --node mybuilder0 --leave
```

### 指定构建器的名称（--name） {#name}

```text
--name NAME
```

`--name` 标志指定要创建或修改的构建器的名称。
如果未指定，将自动生成一个。

### 指定节点的名称（--node） {#node}

```text
--node NODE
```

`--node` 标志指定要创建或修改的节点的名称。如果您不指定名称，节点名称默认为它所属的构建器的名称，并带有索引号后缀。

### 设置节点支持的平台（--platform） {#platform}

```text
--platform PLATFORMS
```

`--platform` 标志设置节点支持的平台。它期望一个以逗号分隔的平台列表，格式为 OS/架构/变体。节点还会自动检测其支持的平台，但手动值优先于检测到的值，当多个节点支持为同一平台构建时可以使用。

```console
$ docker buildx create --platform linux/amd64
$ docker buildx create --platform linux/arm64,linux/arm/v7
```

### 自动切换到新创建的构建器（--use） {#use}

`--use` 标志自动将当前构建器切换到新创建的构建器。等同于运行 `docker buildx use $(docker buildx create ...)`。
