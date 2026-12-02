---
title: docker network prune
description: 移除所有未使用的网络
---

# docker network prune

**描述：** 移除所有未使用的网络

**用法：** `docker network prune [OPTIONS]`

## 描述

移除所有未使用的网络。未使用的网络是指没有被任何容器引用的网络。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--filter` |  | 提供过滤值（例如 `until=<timestamp>`） |
| `-f`, `--force` |  | 不提示确认 |

## 示例

```console
$ docker network prune

WARNING! This will remove all custom networks not used by at least one container.
Are you sure you want to continue? [y/N] y
Deleted Networks:
n1
n2
```

### 过滤 (--filter) {#filter}

过滤标志（`--filter`）格式为 "key=value"。如果有多个过滤器，则传递多个标志（例如 `--filter "foo=bar" --filter "bif=baz"`）。

当提供多个过滤器时，它们按以下方式组合：

- 具有**不同键**的多个过滤器使用 AND 逻辑组合。
  网络必须满足所有过滤条件才会被清理。
- 具有**相同键**的多个过滤器使用 OR 逻辑组合。
  如果网络匹配该键的任何值，则会被清理。

例如，`--filter "label=foo" --filter "until=24h"` 清理具有 `foo` 标签**且**创建时间超过 24 小时的网络。
相反，`--filter "label=foo" --filter "label=bar"` 清理具有 `foo` **或** `bar` 标签的网络。

当前支持的过滤器：

* until（`<timestamp>`）- 仅移除在给定时间戳之前创建的网络
* label（`label=<key>`、`label=<key>=<value>`、`label!=<key>` 或 `label!=<key>=<value>`）- 仅移除具有（或不具有，使用 `label!=...` 时）指定标签的网络。

`until` 过滤器可以是 Unix 时间戳、日期格式化的时间戳，或 [ParseDuration](https://pkg.go.dev/time#ParseDuration) 支持的 Go 持续时间字符串（例如 `10m`、`1h30m`），相对于守护进程机器的时间计算。日期格式化时间戳支持的格式包括 RFC3339Nano、RFC3339、`2006-01-02T15:04:05`、`2006-01-02T15:04:05.999999999`、`2006-01-02T07:00` 和 `2006-01-02`。如果您没有在时间戳末尾提供 `Z` 或 `+-00:00` 时区偏移量，则将使用守护进程上的本地时区。当提供 Unix 时间戳时，请输入秒[.纳秒]，其中秒是自 1970 年 1 月 1 日（午夜 UTC/GMT）以来经过的秒数，不计闰秒（又称 Unix 纪元或 Unix 时间），可选的 .纳秒字段是不超过九位数的秒的分数。

`label` 过滤器接受两种格式。一种是 `label=...`（`label=<key>` 或 `label=<key>=<value>`），移除具有指定标签的网络。另一种格式是 `label!=...`（`label!=<key>` 或 `label!=<key>=<value>`），移除不具有指定标签的网络。

以下移除创建时间超过 5 分钟的网络。请注意，`bridge`、`host` 和 `none` 等系统网络永远不会被清理：

```console
$ docker network ls

NETWORK ID          NAME                DRIVER              SCOPE
7430df902d7a        bridge              bridge              local
ea92373fd499        foo-1-day-ago       bridge              local
ab53663ed3c7        foo-1-min-ago       bridge              local
97b91972bc3b        host                host                local
f949d337b1f5        none                null                local

$ docker network prune --force --filter until=5m

Deleted Networks:
foo-1-day-ago

$ docker network ls

NETWORK ID          NAME                DRIVER              SCOPE
7430df902d7a        bridge              bridge              local
ab53663ed3c7        foo-1-min-ago       bridge              local
97b91972bc3b        host                host                local
f949d337b1f5        none                null                local
```
