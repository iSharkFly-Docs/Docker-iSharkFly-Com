---
title: docker volume prune
description: 删除未使用的本地卷
---

# docker volume prune

**描述：** 删除未使用的本地卷

**用法：** `docker volume prune [OPTIONS]`

## 描述

删除所有未使用的本地卷。未使用的本地卷是指未被任何容器引用的卷。默认情况下，它仅删除匿名卷。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `-a`, `--all` |  | API 1.42+ 删除所有未使用的卷，不仅仅是匿名卷 |
| `--filter` |  | 提供过滤值（例如 `label=<label>`） |
| `-f`, `--force` |  | 不提示确认 |

## 示例

```console
$ docker volume prune

WARNING! This will remove anonymous local volumes not used by at least one container.
Are you sure you want to continue? [y/N] y
Deleted Volumes:
07c7bdf3e34ab76d921894c2b834f073721fccfbbcba792aa7648e3a7a664c2e

Total reclaimed space: 36 B
```

### 过滤 (--all, -a) {#all}

使用 `--all` 标志清理未使用的匿名卷和命名卷。

### 过滤 (--filter) {#filter}

过滤标志（`--filter`）格式为 "key=value"。如果有多个过滤器，则传递多个标志（例如，`--filter "foo=bar" --filter "bif=baz"`）。

当提供多个过滤器时，它们按以下方式组合：

- 具有**不同键**的多个过滤器使用 AND 逻辑组合。
  卷必须满足所有过滤条件才能被清理。
- 具有**相同键**的多个过滤器使用 OR 逻辑组合。
  如果卷与该键的任何值匹配，则会被清理。

例如，`--filter "label=foo" --filter "label=bar"` 会清理具有 `foo` **或** `bar` 标签的卷，而 `--filter "label=foo" --filter "label!=bar"` 会清理具有 `foo` 标签**且**没有 `bar` 标签的卷。

当前支持的过滤器有：

* label（`label=<key>`、`label=<key>=<value>`、`label!=<key>` 或 `label!=<key>=<value>`）- 仅删除具有（或不具有，如果使用 `label!=...`）指定标签的卷。

`label` 过滤器接受两种格式。一种是 `label=...`（`label=<key>` 或 `label=<key>=<value>`），它删除具有指定标签的卷。另一种格式是 `label!=...`（`label!=<key>` 或 `label!=<key>=<value>`），它删除不具有指定标签的卷。
