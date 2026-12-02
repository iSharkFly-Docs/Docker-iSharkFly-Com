---
title: 清理未使用的 Docker 对象
description: 使用 prune 命令删除未使用的资源来释放磁盘空间
---

# 清理未使用的 Docker 对象

Docker 在清理未使用的对象（通常称为"垃圾回收"）时采取保守的方法，
例如镜像、容器、卷、网络和构建缓存。除非你明确要求 Docker 这样做，
否则这些对象通常不会被删除。这可能导致 Docker 使用额外的磁盘空间。
对于每种类型的对象，Docker 都提供了 `prune` 命令。此外，你可以
使用 `docker system prune` 一次清理多种类型的对象
（包括未使用的构建缓存）。本主题展示如何使用这些 `prune`
命令。

## 清理镜像

`docker image prune` 命令允许你清理未使用的镜像。默认情况下，
`docker image prune` 仅清理_悬空_镜像。悬空镜像
是未标记且未被任何容器引用的镜像。要删除
悬空镜像：

```console
$ docker image prune

WARNING! This will remove all dangling images.
Are you sure you want to continue? [y/N] y
```

要删除现有容器未使用的所有镜像，请使用 `-a`
标志：

```console
$ docker image prune -a

WARNING! This will remove all images without at least one container associated to them.
Are you sure you want to continue? [y/N] y
```

默认情况下，会提示你继续。要绕过提示，请使用 `-f` 或
`--force` 标志。

你可以使用 `--filter` 标志的过滤表达式来限制要清理的镜像。
例如，仅考虑 24 小时前创建的镜像：

```console
$ docker image prune -a --filter "until=24h"
```

还有其他过滤表达式可用。请参阅
[`docker image prune` 参考](/reference/cli/docker/image/prune)
获取更多示例。

## 清理容器

当你停止容器时，除非使用 `--rm` 标志启动它，
否则它不会自动删除。要查看 Docker 主机上的所有容器，包括
已停止的容器，请使用 `docker ps -a`。你可能会惊讶于存在多少容器，
尤其是在开发系统上！已停止容器的可写层
仍然占用磁盘空间。要清理这些，你可以使用 `docker container
prune` 命令。

```console
$ docker container prune

WARNING! This will remove all stopped containers.
Are you sure you want to continue? [y/N] y
```

默认情况下，会提示你继续。要绕过提示，请使用 `-f` 或
`--force` 标志。

默认情况下，所有已停止的容器都会被删除。你可以使用
`--filter` 标志限制范围。例如，以下命令仅删除
超过 24 小时的已停止容器：

```console
$ docker container prune --filter "until=24h"
```

还有其他过滤表达式可用。请参阅
[`docker container prune` 参考](/reference/cli/docker/container/prune)
获取更多示例。

## 清理卷

卷可以被一个或多个容器使用，并占用 Docker
主机上的空间。卷永远不会自动删除，因为这样做可能会破坏
数据。

```console
$ docker volume prune

WARNING! This will remove anonymous local volumes not used by at least one container.
Are you sure you want to continue? [y/N] y
```

默认情况下，会提示你继续。要绕过提示，请使用 `-f` 或
`--force` 标志。

默认情况下，仅删除**匿名**未使用的卷。未附加到容器的命名卷
将被保留，除非你传递 `--all` / `-a`。
你还可以使用 `--filter` 标志限制范围。例如，
以下命令仅删除未标记有 `keep`
标签的卷：

```console
$ docker volume prune --filter "label!=keep"
```

还有其他过滤表达式可用。请参阅
[`docker volume prune` 参考](/reference/cli/docker/volume/prune)
获取更多示例。

## 清理网络

Docker 网络不占用太多磁盘空间，但它们会创建 `iptables`
规则、桥接网络设备和路由表条目。要清理这些内容，
你可以使用 `docker network prune` 来清理任何容器未使用的
网络。

```console
$ docker network prune

WARNING! This will remove all networks not used by at least one container.
Are you sure you want to continue? [y/N] y
```

默认情况下，会提示你继续。要绕过提示，请使用 `-f` 或
`--force` 标志。

默认情况下，所有未使用的网络都会被删除。你可以使用
`--filter` 标志限制范围。例如，以下命令仅删除
超过 24 小时的网络：

```console
$ docker network prune --filter "until=24h"
```

还有其他过滤表达式可用。请参阅
[`docker network prune` 参考](/reference/cli/docker/network/prune)
获取更多示例。

## 清理构建缓存

`docker buildx prune` 删除当前选定构建器的构建缓存。
如果你使用多个构建器，每个构建器都维护自己的缓存——
使用 `--builder` 标志来针对特定的构建器实例。

```console
$ docker buildx prune

WARNING! This will remove all dangling build cache.
Are you sure you want to continue? [y/N] y
```

默认情况下，会提示你继续。要绕过提示，请使用 `-f` 或
`--force` 标志。

请参阅 [`docker buildx prune` 参考](/reference/cli/docker/buildx/prune)
了解所有选项，包括使用 `--all` 来同时删除内部和前端镜像。

## 清理所有内容

`docker system prune` 命令是一个快捷方式，可以清理镜像、容器、
网络和未使用的构建缓存（包括 BuildKit 缓存挂载）。默认情况下
不会清理卷。添加 `--volumes` 来同时删除未使用的**匿名**
卷。未使用的命名卷将被保留；如果你打算删除这些卷，
请使用 `docker volume prune --all`。

```console
$ docker system prune

WARNING! This will remove:
        - all stopped containers
        - all networks not used by at least one container
        - all dangling images
        - unused build cache

Are you sure you want to continue? [y/N] y
```

要同时清理未使用的匿名卷，请添加 `--volumes` 标志：

```console
$ docker system prune --volumes

WARNING! This will remove:
        - all stopped containers
        - all networks not used by at least one container
        - all anonymous volumes not used by at least one container
        - all dangling images
        - unused build cache

Are you sure you want to continue? [y/N] y
```

默认情况下，会提示你继续。要绕过提示，请使用 `-f` 或
`--force` 标志。

默认情况下，会删除未使用的容器和网络，以及悬空
镜像。除非你还传递 `-a` / `--all`，否则会保留未使用的标记镜像。
你可以使用 `--filter` 标志进一步限制范围。例如，
以下命令删除超过 24 小时的项目：

```console
$ docker system prune --filter "until=24h"
```

还有其他过滤表达式可用。请参阅
[`docker system prune` 参考](/reference/cli/docker/system/prune)
获取更多示例。
