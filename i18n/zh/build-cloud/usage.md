---
title: 使用 Docker Build Cloud 构建
description: 使用 Buildx CLI 客户端调用您的云构建
---

# 使用 Docker Build Cloud 构建

要使用 Docker Build Cloud 进行构建，请调用构建命令并使用 `--builder` 标志指定构建器的名称。

```console
$ docker buildx build --builder cloud-<ORG>-<BUILDER_NAME> --tag <IMAGE> .
```

## 默认使用

如果您希望使用 Docker Build Cloud 而不必每次都指定 `--builder` 标志，可以将其设置为默认构建器。

<Tabs :tabs="[{label:'CLI',value:'CLI'},{label:'Docker Desktop',value:'Docker Desktop'}]" group-id="ui">

<TabItem value="CLI">

运行以下命令：

```console
$ docker buildx use cloud-<ORG>-<BUILDER_NAME> --global
```

</TabItem>

<TabItem value="Docker Desktop">

1. 打开 Docker Desktop 设置并导航到 **构建器** 选项卡。
2. 在 **可用构建器** 下找到云构建器。
3. 打开下拉菜单并选择 **使用**。

</TabItem>

</Tabs>

使用 `docker buildx use` 更改默认构建器仅更改 `docker buildx build` 命令的默认构建器。`docker build` 命令仍使用 `default` 构建器，除非您明确指定 `--builder` 标志。

如果您使用构建脚本（例如 `make`）来使用 `docker build` 命令，请将构建命令更新为 `docker buildx build`。或者，您可以设置 [`BUILDX_BUILDER` 环境变量](/build/building/variables#buildx_builder) 来指定 `docker build` 应该使用哪个构建器。

## 与 Docker Compose 一起使用

要使用 `docker compose build` 通过 Docker Build Cloud 进行构建，首先将云构建器设置为所选构建器，然后运行构建。

> [!NOTE]
>
> 确保已安装 Buildx 版本 0.37.0 或更高版本。请参阅
> [前提条件](/build-cloud/setup#prerequisites)。

```console
$ docker buildx use cloud-<ORG>-<BUILDER_NAME>
$ docker compose build
```

除了 `docker buildx use` 之外，您还可以使用 `docker compose build --builder` 标志或 [`BUILDX_BUILDER` 环境变量](/build/building/variables#buildx_builder) 来选择云构建器。

## 加载构建结果

当您不指定输出时，Buildx 会在云构建缓存中留下一个未标记的构建结果，并且不会将其加载到 Docker Engine 中。如果您使用 `--tag`，当构建针对单个平台并在一个云节点上运行时，Buildx 会自动加载镜像。使用 `--load` 明确请求加载。

目标 Docker 上下文决定哪个 Docker Engine 镜像存储接收结果。有关加载行为和其他输出配置的详细信息，请参阅 [从 Docker Build Cloud 加载结果](/build/exporters/#load-results-from-docker-build-cloud)。

要将多平台镜像推送到仓库而不是加载它：

```console
$ docker buildx build --builder cloud-<ORG>-<BUILDER_NAME> \
  --platform linux/amd64,linux/arm64 \
  --tag <IMAGE> \
  --push .
```

要将标记的结果保留在构建缓存中而不是加载到 Docker Engine 中，请使用 `cacheonly` 导出器：

```console
$ docker buildx build --builder cloud-<ORG>-<BUILDER_NAME> \
  --platform linux/amd64,linux/arm64 \
  --tag <IMAGE> \
  --output type=cacheonly .
```

## 多平台构建

要运行多平台构建，您必须使用 `--platform` 标志指定要构建的所有平台。

```console
$ docker buildx build --builder cloud-<ORG>-<BUILDER_NAME> \
  --platform linux/amd64,linux/arm64 \
  --tag <IMAGE> \
  --push .
```

如果您不指定平台，云构建器会自动为与您的本地环境匹配的架构进行构建。

要了解有关为多个平台构建的更多信息，请参阅 [多平台构建](/build/building/multi-platform)。

## Docker Desktop 中的云构建

Docker Desktop [构建视图](/desktop/use-desktop/builds) 开箱即用地与 Docker Build Cloud 配合使用。此视图不仅可以显示有关您自己的构建的信息，还可以显示使用相同构建器的团队成员启动的构建的信息。

使用共享构建器的团队可以访问以下信息：

- 正在进行和已完成的构建
- 构建配置、统计信息、依赖项和结果
- 构建源（Dockerfile）
- 构建日志和错误

这使您和您的团队可以协作进行故障排除和提高构建速度，而无需相互发送构建日志和基准测试。

## 在 Docker Build Cloud 中使用密钥

要在 Docker Build Cloud 中使用构建密钥，例如身份验证凭据或令牌，请为 `docker buildx` 命令使用 `--secret` 和 `--ssh` CLI 标志。流量是加密的，密钥永远不会存储在构建缓存中。

> [!WARNING]
>
> 如果您滥用构建参数来传递凭据、身份验证令牌或其他密钥，您应该重构构建以使用 [密钥挂载](/reference/cli/docker/buildx/build#secret) 传递密钥。
> 构建参数存储在缓存中，它们的值通过证明公开。
> 密钥挂载不会在构建之外泄露，并且永远不会包含在证明中。

有关更多信息，请参阅：

- [`docker buildx build --secret`](/reference/cli/docker/buildx/build#secret)
- [`docker buildx build --ssh`](/reference/cli/docker/buildx/build#ssh)

## 管理构建缓存

您无需手动管理 Docker Build Cloud 缓存。系统通过 [垃圾收集](/build/cache/garbage-collection) 为您管理它。

如果您达到存储限制，旧缓存会自动删除。您可以使用 [`docker buildx du` 命令](/reference/cli/docker/buildx/du) 检查当前缓存状态。

要手动清除构建器的缓存，请使用 [`docker buildx prune` 命令](/reference/cli/docker/buildx/prune)。这与清除任何其他构建器的缓存一样工作。

> [!WARNING]
>
> 清除云构建器的缓存也会删除使用相同构建器的其他团队成员的缓存。

## 取消将 Docker Build Cloud 设置为默认构建器

如果您已将云构建器设置为默认构建器并想要恢复到默认的 `docker` 构建器，请运行以下命令：

```console
$ docker context use default
```

这不会从系统中删除构建器。它只会更改自动选择用于运行构建的构建器。

## 内部网络上的仓库

可以将 Docker Build Cloud 与内部网络上的 [私有仓库](/build-cloud/builder-settings#private-resource-access) 或仓库镜像一起使用。
