---
title: Docker 对象标签
description: 了解标签，一种管理 Docker 对象元数据的工具。
---

# Docker 对象标签

标签是一种将元数据应用于 Docker 对象的机制，包括：

- 镜像
- 容器
- 本地守护进程
- 卷
- 网络
- Swarm 节点
- Swarm 服务

你可以使用标签来组织镜像、记录许可信息、注释
容器、卷和网络之间的关系，或以任何对你的业务或应用程序有意义的方式使用。

## 标签键和值

标签是一个键值对，存储为字符串。你可以为一个对象指定多个标签，
但每个键在对象内必须是唯一的。如果同一个键被赋予多个值，
最近写入的值会覆盖所有先前的值。

### 键格式建议

标签键是键值对的左侧。键是字母数字字符串，
可以包含句点（`.`）、下划线（`_`）、斜杠（`/`）和连字符（`-`）。大多数 Docker 用户使用
其他组织创建的镜像，以下指南有助于
防止对象之间无意中重复标签，特别是如果你计划
将标签用作自动化机制。

- 第三方工具的作者应该在每个标签键前加上
  他们拥有的域名的反向 DNS 表示法，例如 `com.example.some-label`。

- 未经域所有者许可，不要在标签键中使用域名。

- `com.docker.*`、`io.docker.*` 和 `org.dockerproject.*` 命名空间
  由 Docker 保留供内部使用。

- 标签键应以小写字母开头和结尾，并且应仅
  包含小写字母数字字符、句点字符（`.`）和
  连字符字符（`-`）。不允许连续的句点或连字符。

- 句点字符（`.`）分隔命名空间"字段"。没有
  命名空间的标签键保留给 CLI 使用，允许 CLI 用户以交互方式
  使用更短的易于输入的字符串为 Docker 对象添加标签。

这些指南目前没有强制执行，并且可能适用于特定用例的附加指南。

### 值指南

标签值可以包含任何可以表示为字符串的数据类型，
包括（但不限于）JSON、XML、CSV 或 YAML。唯一的要求是
必须首先将值序列化为字符串，使用特定于结构类型的机制。
例如，要将 JSON 序列化为字符串，你可以使用 `JSON.stringify()` JavaScript 方法。

由于 Docker 不会反序列化该值，因此除非你在第三方工具中构建此功能，
否则在按标签值查询或过滤时，你不能将 JSON 或 XML
文档视为嵌套结构。

## 管理对象上的标签

每种支持标签的对象类型都有添加和
管理标签的机制，以及在与该类型对象相关时使用它们的机制。

镜像、容器、本地守护进程、卷和网络上的标签在对象的生命周期内是静态的。
要更改这些标签，你必须重新创建对象。Swarm 节点和服务上的标签可以动态更新。

### 镜像

在 Dockerfile 中使用 [`LABEL` 指令](/reference/dockerfile#label) 向镜像添加标签：

```dockerfile
LABEL com.example.version="1.0"
LABEL com.example.description="Web application"
```

你还可以在构建时使用 `--label` 标志设置标签，而不需要
在 Dockerfile 中使用 `LABEL` 指令：

```console
$ docker build --label "com.example.version=1.0" -t myapp .
```

使用 `docker inspect` 检查镜像上的标签：

```console
$ docker inspect --format='{{json .Config.Labels}}' myapp
```

使用 [`docker image ls --filter`](/reference/cli/docker/image/ls#filter) 按标签过滤镜像：

```console
$ docker image ls --filter "label=com.example.version"
```

### 容器

在启动容器时使用
[`docker run --label`](/reference/cli/docker/container/run#label) 覆盖或添加标签：

```console
$ docker run --label "com.example.env=prod" myapp
```

检查容器上的标签：

```console
$ docker inspect --format='{{json .Config.Labels}}' mycontainer
```

使用 [`docker container ls --filter`](/reference/cli/docker/container/ls#filter) 按标签过滤容器：

```console
$ docker container ls --filter "label=com.example.env=prod"
```

### 本地 Docker 守护进程

通过在启动 `dockerd` 时传递 `--label` 标志，
或在[守护进程配置文件](/reference/cli/dockerd#daemon-configuration-file)中设置 `"labels"` 来向 Docker 守护进程添加标签：

```json
{
  "labels": ["com.example.environment=production"]
}
```

使用 `docker system info` 查看守护进程标签。

### 卷

在[创建卷](/reference/cli/docker/volume/create)时添加标签：

```console
$ docker volume create --label "com.example.purpose=database" myvolume
```

检查卷标签：

```console
$ docker volume inspect myvolume --format='{{json .Labels}}'
```

使用 [`docker volume ls --filter`](/reference/cli/docker/volume/ls#filter) 按标签过滤卷：

```console
$ docker volume ls --filter "label=com.example.purpose"
```

### 网络

在[创建网络](/reference/cli/docker/network/create)时添加标签：

```console
$ docker network create --label "com.example.purpose=frontend" mynetwork
```

检查网络标签：

```console
$ docker network inspect mynetwork --format='{{json .Labels}}'
```

使用 [`docker network ls --filter`](/reference/cli/docker/network/ls#filter) 按标签过滤网络：

```console
$ docker network ls --filter "label=com.example.purpose"
```

### Swarm 节点

- [添加或更新 Swarm 节点的标签](/reference/cli/docker/node/update#label-add)
- [按标签过滤 Swarm 节点](/reference/cli/docker/node/ls#filter)

### Swarm 服务

- [创建 Swarm 服务时添加标签](/reference/cli/docker/service/create#label)
- [更新 Swarm 服务的标签](/reference/cli/docker/service/update)
- [按标签过滤 Swarm 服务](/reference/cli/docker/service/ls#filter)
