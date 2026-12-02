---
title: docker image tag
description: 创建引用 SOURCE_IMAGE 的标签 TARGET_IMAGE
---

# docker image tag

**描述：** 创建引用 SOURCE_IMAGE 的标签 TARGET_IMAGE

**用法：** `docker image tag SOURCE_IMAGE[:TAG] TARGET_IMAGE[:TAG]`

**别名：** `docker tag`

## 描述

Docker 镜像引用由几个描述镜像存储位置及其身份的组件组成。这些组件是：

```text
[HOST[:PORT]/]NAMESPACE/REPOSITORY[:TAG]
```

`HOST`
: 指定镜像所在的仓库位置。如果省略，Docker 默认为 Docker Hub（`docker.io`）。

`PORT`
: 仓库的可选端口号（如果需要）（例如，`:5000`）。

`NAMESPACE/REPOSITORY`
: 命名空间（可选）通常表示用户或组织。仓库是必需的，标识特定镜像。如果省略命名空间，Docker 默认为 `library`，即为 Docker 官方镜像保留的命名空间。

`TAG`
: 用于指定镜像的特定版本或变体的可选标识符。如果未提供标签，Docker 默认为 `latest`。

### 示例镜像引用

`example.com:5000/team/my-app:2.0`

- 主机：`example.com`
- 端口：`5000`
- 命名空间：`team`
- 仓库：`my-app`
- 标签：`2.0`

`alpine`

- 主机：`docker.io`（默认）
- 命名空间：`library`（默认）
- 仓库：`alpine`
- 标签：`latest`（默认）

有关镜像命名的结构和规则的更多信息，请参阅[分发引用](https://pkg.go.dev/github.com/distribution/reference#pkg-overview)作为格式的规范定义。

## 示例

### 标记通过 ID 引用的镜像

要使用标签 `version1.0` 将 ID 为 `0e5574283393` 的本地镜像标记为 `fedora/httpd`：

```console
$ docker tag 0e5574283393 fedora/httpd:version1.0
```

### 标记通过名称引用的镜像

要使用标签 `version1.0` 将本地镜像 `httpd` 标记为 `fedora/httpd`：

```console
$ docker tag httpd fedora/httpd:version1.0
```

请注意，由于未指定标签名称，因此为现有本地版本 `httpd:latest` 创建了别名。

### 标记通过名称和标签引用的镜像

要使用标签 `version1.0.test` 将名称为 `httpd` 且标签为 `test` 的本地镜像标记为 `fedora/httpd`：

```console
$ docker tag httpd:test fedora/httpd:version1.0.test
```

### 为私有仓库标记镜像

要将镜像推送到私有仓库而不是公共 Docker 仓库，您必须包含仓库主机名和端口（如果需要）。

```console
$ docker tag 0e5574283393 myregistryhost:5000/fedora/httpd:version1.0
```
