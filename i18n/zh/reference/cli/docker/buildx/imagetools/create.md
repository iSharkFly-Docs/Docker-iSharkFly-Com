---
title: docker buildx imagetools create
description: 基于源镜像创建新镜像
---

# docker buildx imagetools create

**描述：** 基于源镜像创建新镜像

**用法：** `docker buildx imagetools create [OPTIONS] [SOURCE...]`

## 描述

基于源清单创建新的清单列表。源清单可以是清单列表或单平台分发清单，并且必须已经存在于创建新清单的注册表中。

如果仅指定一个源且该源是清单列表或镜像索引，create 会执行完全复制。如果指定一个源且该源*不是*列表或索引，输出将是清单列表，但您可以使用 `--prefer-index=false` 禁用此行为，它会尝试在输出中保留源清单格式。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--annotation` |  | 向镜像添加注释 |
| `--append` |  | 追加到现有清单 |
| `--dry-run` |  | 显示最终镜像而不推送 |
| `-f`, `--file` |  | 从文件读取源描述符 |
| `--metadata-file` |  | 将创建结果元数据写入文件 |
| `-p`, `--platform` |  | 过滤目标镜像的指定平台 |
| `--prefer-index` | `true` | 当仅指定单个源时，优先输出镜像索引或清单列表，而不是执行完全复制 |
| `--progress` | `auto` | 设置进度输出的类型（`auto`、`none`、`plain`、`rawjson`、`tty`）。使用 plain 显示容器输出 |
| `-t`, `--tag` |  | 为新镜像设置引用 |

## 示例

### 向镜像添加注释 (--annotation) {#annotation}

`--annotation` 标志允许您在创建新镜像时向镜像索引和清单描述符添加注释。不带类型前缀的注释会添加到镜像索引。

以下命令创建一个 `foo/bar:latest` 镜像，并在镜像索引上添加 `org.opencontainers.image.authors` 注释。

```console
$ docker buildx imagetools create \
  --annotation "index:org.opencontainers.image.authors=dvdksn" \
  --tag foo/bar:latest \
  foo/bar:alpha foo/bar:beta foo/bar:gamma
```

> [!NOTE]
> `imagetools create` 命令支持使用以下类型前缀向镜像索引和描述符添加注释：
>
> - `index:`
> - `manifest-descriptor:`
>
> 它不支持注释清单或 OCI 布局。注释还要求输出使用 OCI 镜像索引媒体类型；当源生成 Docker 清单列表时不支持注释。BuildKit v0.31 及更高版本默认使用 OCI 媒体类型。早期版本在导出证明时使用 OCI 媒体类型，否则使用 Docker 媒体类型。使用 `oci-mediatypes=true` 输出选项显式生成 OCI 媒体类型。

有关注释的更多信息，请参阅[注释](https://docs.docker.com/build/building/annotations/)。

### 将新源追加到现有清单列表 (--append) {#append}

使用 `--append` 标志将新源追加到目标中的现有清单列表。

### 覆盖配置的构建器实例 (--builder) {#builder}

与 [`buildx --builder`](/reference/cli/docker/buildx/#builder) 相同。

### 显示最终镜像而不推送 (--dry-run) {#dry-run}

使用 `--dry-run` 标志不推送镜像，只显示它。

### 从文件读取源描述符 (-f, --file) {#file}

```text
-f FILE 或 --file FILE
```

从文件读取源。源可以是清单摘要、清单引用或 OCI 描述符对象的 JSON。

为了定义注释或其他平台属性，如 `os.version` 和 `os.features`，您需要在 JSON 编码的 OCI 描述符对象中添加它们。

```console
$ docker buildx imagetools inspect --raw alpine | jq '.manifests[0] | .platform."os.version"="10.1"' > descr.json
$ docker buildx imagetools create -f descr.json myuser/image
```

文件中的描述符与注册表中的现有描述符合并（如果存在）。

描述符支持的字段在 [OCI 规范](https://github.com/opencontainers/image-spec/blob/master/descriptor.md#properties)中定义。

### 将创建结果元数据写入文件 (--metadata-file) {#metadata-file}

要输出元数据（如镜像摘要），请传递 `--metadata-file` 标志。元数据将作为 JSON 对象写入指定的文件。指定文件的目录必须已存在且可写。

```console
$ docker buildx imagetools create -t user/app:latest -f image1 -f image2 --metadata-file metadata.json
$ cat metadata.json
```

```json
{
  "containerimage.descriptor": {
    "mediaType": "application/vnd.oci.image.index.v1+json",
    "digest": "sha256:19ffeab6f8bc9293ac2c3fdf94ebe28396254c993aea0b5a542cfb02e0883fa3",
    "size": 4654
  },
  "image.name": "docker.io/user/app"
}
```

### 为新镜像设置引用  (-t, --tag) {#tag}

```text
-t IMAGE 或 --tag IMAGE
```

使用 `-t` 或 `--tag` 标志设置要创建的镜像的名称。

```console
$ docker buildx imagetools create --dry-run alpine@sha256:5c40b3c27b9f13c873fefb2139765c56ce97fd50230f1f2d5c91e55dec171907 sha256:c4ba6347b0e4258ce6a6de2401619316f982b7bcc529f73d2a410d0097730204
$ docker buildx imagetools create -t tonistiigi/myapp -f image1 -f image2
```
