---
title: docker container prune
description: "删除所有已停止的容器"
---

# docker container prune

**描述：** 删除所有已停止的容器

**用法：** `docker container prune [OPTIONS]`

## 描述

删除所有已停止的容器。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--filter` |  | 提供过滤值（例如 `until=<timestamp>`） |
| `-f`, `--force` |  | 不提示确认 |

## 示例

### 清理容器

```console
$ docker container prune
WARNING! This will remove all stopped containers.
Are you sure you want to continue? [y/N] y
Deleted Containers:
4a7f7eebae0f63178aff7eb0aa39cd3f0627a203ab2df258c1a00b456cf20063
f98f9c2aa1eaf727e4ec9c0283bc7d4aa4762fbdba7f26191f26c97f64090360

Total reclaimed space: 212 B
```

### 过滤 (--filter) {#filter}

过滤标志（`--filter`）的格式为 "key=value"。如果有多个过滤器，则传递多个标志（例如，`--filter "foo=bar" --filter "bif=baz"`）。

当提供多个过滤器时，它们按以下方式组合：

- 具有**不同键**的多个过滤器使用 AND 逻辑组合。容器必须满足所有过滤条件才能被清理。
- 具有**相同键**的多个过滤器使用 OR 逻辑组合。如果容器匹配该键的任何值，则会被清理。

例如，`--filter "label=foo" --filter "until=24h"` 清理具有 `foo` 标签**且**创建超过 24 小时的容器。
相反，`--filter "label=foo" --filter "label=bar"` 清理具有 `foo` **或** `bar` 标签的容器。

当前支持的过滤器有：

* until (`<timestamp>`) - 仅删除在给定时间戳之前创建的容器
* label (`label=<key>`、`label=<key>=<value>`、`label!=<key>` 或 `label!=<key>=<value>`) - 仅删除具有（或不具有，在使用 `label!=...` 的情况下）指定标签的容器。

`until` 过滤器可以是 Unix 时间戳、日期格式的时间戳，或由 [ParseDuration](https://pkg.go.dev/time#ParseDuration) 支持的 Go 持续时间字符串（例如 `10m`、`1h30m`），相对于守护进程机器的时间计算。支持的日期格式时间戳包括 RFC3339Nano、RFC3339、`2006-01-02T15:04:05`、`2006-01-02T15:04:05.999999999`、`2006-01-02T07:00` 和 `2006-01-02`。如果您在时间戳末尾未提供 `Z` 或 `+-00:00` 时区偏移量，将使用守护进程上的本地时区。当提供 Unix 时间戳时，请输入秒数[.纳秒]，其中秒数是自 1970 年 1 月 1 日（午夜 UTC/GMT）以来经过的秒数，不计算闰秒（又称 Unix 纪元或 Unix 时间），可选的 .纳秒字段是不超过九位数的秒的小数部分。

`label` 过滤器接受两种格式。一种是 `label=...`（`label=<key>` 或 `label=<key>=<value>`），删除具有指定标签的容器。另一种格式是 `label!=...`（`label!=<key>` 或 `label!=<key>=<value>`），删除不具有指定标签的容器。

以下示例删除 5 分钟前创建的容器：

```console
$ docker ps -a --format 'table {{.ID}}\t{{.Image}}\t{{.Command}}\t{{.CreatedAt}}\t{{.Status}}'

CONTAINER ID        IMAGE               COMMAND             CREATED AT                      STATUS
61b9efa71024        busybox             "sh"                2017-01-04 13:23:33 -0800 PST   Exited (0) 41 seconds ago
53a9bc23a516        busybox             "sh"                2017-01-04 13:11:59 -0800 PST   Exited (0) 12 minutes ago

$ docker container prune --force --filter "until=5m"

Deleted Containers:
53a9bc23a5168b6caa2bfbefddf1b30f93c7ad57f3dec271fd32707497cb9369

Total reclaimed space: 25 B

$ docker ps -a --format 'table {{.ID}}\t{{.Image}}\t{{.Command}}\t{{.CreatedAt}}\t{{.Status}}'

CONTAINER ID        IMAGE               COMMAND             CREATED AT                      STATUS
61b9efa71024        busybox             "sh"                2017-01-04 13:23:33 -0800 PST   Exited (0) 44 seconds ago
```

以下示例删除在 `2017-01-04T13:10:00` 之前创建的容器：

```console
$ docker ps -a --format 'table {{.ID}}\t{{.Image}}\t{{.Command}}\t{{.CreatedAt}}\t{{.Status}}'

CONTAINER ID        IMAGE               COMMAND             CREATED AT                      STATUS
53a9bc23a516        busybox             "sh"                2017-01-04 13:11:59 -0800 PST   Exited (0) 7 minutes ago
4a75091a6d61        busybox             "sh"                2017-01-04 13:09:53 -0800 PST   Exited (0) 9 minutes ago

$ docker container prune --force --filter "until=2017-01-04T13:10:00"

Deleted Containers:
4a75091a6d618526fcd8b33ccd6e5928ca2a64415466f768a6180004b0c72c6c

Total reclaimed space: 27 B

$ docker ps -a --format 'table {{.ID}}\t{{.Image}}\t{{.Command}}\t{{.CreatedAt}}\t{{.Status}}'

CONTAINER ID        IMAGE               COMMAND             CREATED AT                      STATUS
53a9bc23a516        busybox             "sh"                2017-01-04 13:11:59 -0800 PST   Exited (0) 9 minutes ago
```
