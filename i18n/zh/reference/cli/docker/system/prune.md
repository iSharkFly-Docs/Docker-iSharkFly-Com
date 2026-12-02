---
title: docker system prune
description: 删除未使用的数据
---

# docker system prune

**描述：** 删除未使用的数据

**用法：** `docker system prune [OPTIONS]`

## 描述

删除所有未使用的容器、网络、镜像（包括悬空镜像和未使用的镜像）、未使用的 [构建缓存](/build/cache/)，以及可选的卷。

构建缓存始终符合使用此命令进行清理的条件（包括使用 `RUN --mount=type=cache` 创建的 BuildKit 缓存挂载）。如果您只想回收构建缓存而不删除容器、网络或镜像，请使用 [`docker builder prune`](/reference/cli/docker/builder/prune)。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `-a`, `--all` |  | 删除所有未使用的镜像，不仅仅是悬空镜像 |
| `--filter` |  | API 1.28+ 提供过滤值（例如 `label=<key>=<value>`）|
| `-f`, `--force` |  | 不提示确认 |
| `--volumes` |  | 清理匿名卷 |

## 示例

```console
$ docker system prune

WARNING! This will remove:
        - all stopped containers
        - all networks not used by at least one container
        - all dangling images
        - unused build cache
Are you sure you want to continue? [y/N] y

Deleted Containers:
f44f9b81948b3919590d5f79a680d8378f1139b41952e219830a33027c80c867
792776e68ac9d75bce4092bc1b5cc17b779bc926ab04f4185aec9bf1c0d4641f

Deleted Networks:
network1
network2

Deleted Images:
untagged: hello-world@sha256:f3b3b28a45160805bb16542c9531888519430e9e6d6ffc09d72261b0d26ff74f
deleted: sha256:1815c82652c03bfd8644afda26fb184f2ed891d921b20a0703b46768f9755c57
deleted: sha256:45761469c965421a92a69cc50e92c01e0cfa94fe026cdd1233445ea00e96289a

Total reclaimed space: 1.84kB
```

默认情况下，不会删除卷，以防止在当前没有容器使用卷时删除重要数据。运行命令时使用 `--volumes` 标志也可以清理匿名卷：

```console
$ docker system prune -a --volumes

WARNING! This will remove:
        - all stopped containers
        - all networks not used by at least one container
        - all anonymous volumes not used by at least one container
        - all images without at least one container associated to them
        - all build cache
Are you sure you want to continue? [y/N] y

Deleted Containers:
0998aa37185a1a7036b0e12cf1ac1b6442dcfa30a5c9650a42ed5010046f195b
73958bfb884fa81fa4cc6baf61055667e940ea2357b4036acbbe25a60f442a4d

Deleted Networks:
my-network-a
my-network-b

Deleted Volumes:
1e31bcd425e913d9f65ec0c3841e9c4ebb543aead2a1cfe0d95a7c5e88bb5026
6a6ab3d6b8d740a1c1d4dbe36a9c5f043dd4bac5f78abfa7d1f2ae5789fe60b0

Deleted Images:
untagged: my-curl:latest
deleted: sha256:7d88582121f2a29031d92017754d62a0d1a215c97e8f0106c586546e7404447d
deleted: sha256:dd14a93d83593d4024152f85d7c63f76aaa4e73e228377ba1d130ef5149f4d8b
untagged: alpine:3.3
deleted: sha256:695f3d04125db3266d4ab7bbb3c6b23aa4293923e762aa2562c54f49a28f009f
untagged: alpine:latest
deleted: sha256:ee4603260daafe1a8c2f3b78fd760922918ab2441cbb2853ed5c439e59c52f96
deleted: sha256:9007f5987db353ec398a223bc5a135c5a9601798ba20a1abba537ea2f8ac765f
deleted: sha256:71fa90c8f04769c9721459d5aa0936db640b92c8c91c9b589b54abd412d120ab
deleted: sha256:bb1c3357b3c30ece26e6604aea7d2ec0ace4166ff34c3616701279c22444c0f3
untagged: my-jq:latest
deleted: sha256:6e66d724542af9bc4c4abf4a909791d7260b6d0110d8e220708b09e4ee1322e1
deleted: sha256:07b3fa89d4b17009eb3988dfc592c7d30ab3ba52d2007832dffcf6d40e3eda7f
deleted: sha256:3a88a5c81eb5c283e72db2dbc6d65cbfd8e80b6c89bb6e714cfaaa0eed99c548

Total reclaimed space: 13.5 MB
```

### 过滤（--filter）{#filter}

过滤标志（`--filter`）的格式为 "key=value"。如果有多个过滤器，则传递多个标志（例如，`--filter "foo=bar" --filter "bif=baz"`）。

当提供多个过滤器时，它们的组合方式如下：

- 具有**不同键**的多个过滤器使用 AND 逻辑组合。项目必须满足所有过滤条件才能被清理。
- 具有**相同键**的多个过滤器使用 OR 逻辑组合。如果项目与该键的任何值匹配，则被清理。

例如，`--filter "label=foo" --filter "until=24h"` 清理具有 `foo` 标签**并且**在 24 小时前创建的项目。相反，`--filter "label=foo" --filter "label=bar"` 清理具有 `foo` **或** `bar` 标签的项目。

当前支持的过滤器有：

* until (`<timestamp>`) - 仅删除在给定时间戳之前创建的容器、镜像和网络
* label (`label=<key>`、`label=<key>=<value>`、`label!=<key>` 或 `label!=<key>=<value>`) - 仅删除具有（或不具有，在使用 `label!=...` 的情况下）指定标签的容器、镜像、网络和卷。

`until` 过滤器可以是 Unix 时间戳、日期格式化的时间戳，或 [ParseDuration](https://pkg.go.dev/time#ParseDuration) 支持的 Go 持续时间字符串（例如 `10m`、`1h30m`），相对于守护进程机器的时间计算。日期格式化时间戳支持的格式包括 RFC3339Nano、RFC3339、`2006-01-02T15:04:05`、`2006-01-02T15:04:05.999999999`、`2006-01-02T07:00` 和 `2006-01-02`。如果您在时间戳末尾不提供 `Z` 或 `+-00:00` 时区偏移，将使用守护进程上的本地时区。在提供 Unix 时间戳时，输入 seconds[.nanoseconds]，其中 seconds 是自 1970 年 1 月 1 日（UTC/GMT 午夜）以来经过的秒数，不计闰秒（也称为 Unix epoch 或 Unix 时间），可选的 .nanoseconds 字段是不超过九位数的秒的小数部分。

`label` 过滤器接受两种格式。一种是 `label=...`（`label=<key>` 或 `label=<key>=<value>`），它删除具有指定标签的容器、镜像、网络和卷。另一种格式是 `label!=...`（`label!=<key>` 或 `label!=<key>=<value>`），它删除没有指定标签的容器、镜像、网络和卷。
