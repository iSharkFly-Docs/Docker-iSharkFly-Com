---
title: docker container rm
description: "删除一个或多个容器"
---

# docker container rm

**描述：** 删除一个或多个容器

**用法：** `docker container rm [OPTIONS] CONTAINER [CONTAINER...]`

**别名：** `docker container remove`、`docker rm`

## 描述

删除一个或多个容器

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `-f`, `--force` |  | 强制删除运行中的容器（使用 SIGKILL） |
| `-l`, `--link` |  | 删除指定的链接 |
| `-v`, `--volumes` |  | 删除与容器关联的匿名卷 |

## 示例

### 删除容器

这将删除链接 `/redis` 下引用的容器。

```console
$ docker rm /redis

/redis
```

### 删除在默认桥接网络上使用 `--link` 指定的链接 (--link) {#link}

这将删除默认桥接网络上 `/webapp` 和 `/redis` 容器之间的底层链接，移除两个容器之间的所有网络通信。当 `--link` 与用户指定的网络一起使用时，此选项不适用。

```console
$ docker rm --link /webapp/redis

/webapp/redis
```

### 强制删除运行中的容器 (--force) {#force}

此命令强制删除运行中的容器。

```console
$ docker rm --force redis

redis
```

链接 `redis` 下引用的容器内的主进程将收到 `SIGKILL`，然后容器将被删除。

### 删除所有已停止的容器

使用 [`docker container prune`](/reference/cli/docker/container/prune) 命令删除所有已停止的容器，或参阅 [`docker system prune`](/reference/cli/docker/system/prune) 命令除了删除未使用的容器外，还可以删除其他 Docker 资源，如（未使用的）镜像和网络。

另外，您可以使用 `docker ps` 配合 `-q` / `--quiet` 选项生成要删除的容器 ID 列表，并将该列表作为 `docker rm` 命令的参数。

组合命令可以更灵活，但可移植性较差，因为它依赖于 shell 提供的功能，确切的语法可能因使用的 shell 而异。要在 Windows 上使用此方法，请考虑使用 PowerShell 或 Bash。

以下示例使用 `docker ps -q` 打印所有已退出容器（`--filter status=exited`）的 ID，并使用 `docker rm` 命令删除这些容器：

```console
$ docker rm $(docker ps --filter status=exited -q)
```

或者，使用 `xargs` Linux 实用程序：

```console
$ docker ps --filter status=exited -q | xargs docker rm
```

### 删除容器及其卷 (-v, --volumes) {#volumes}

```console
$ docker rm --volumes redis
redis
```

此命令删除容器及其关联的所有卷。请注意，如果卷是用名称指定的，则不会被删除。

### 删除容器并选择性删除卷

```console
$ docker create -v awesome:/foo -v /bar --name hello redis
hello

$ docker rm -v hello
```

在此示例中，`/foo` 的卷保持不变，但 `/bar` 的卷被删除。使用 `--volumes-from` 继承的卷也遵循相同的行为。
