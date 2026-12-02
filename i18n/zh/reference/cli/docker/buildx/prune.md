---
title: docker buildx prune
description: 删除构建缓存
---

# docker buildx prune

**描述：** 删除构建缓存

**用法：** `docker buildx prune`

## 描述

清除所选构建器的构建缓存。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `-a`, `--all` |  | 包括内部/前端镜像 |
| `--filter` |  | 提供过滤器值 |
| `-f`, `--force` |  | 不提示确认 |
| `--max-used-space` |  | 允许为缓存保留的最大磁盘空间量 |
| `--min-free-space` |  | 修剪后的目标可用磁盘空间量 |
| `--reserved-space` |  | 始终允许为缓存保留的磁盘空间量 |
| `--timeout` | `20s` | 覆盖加载构建器状态的默认超时时间 |
| `--verbose` |  | 提供更详细的输出 |

## 示例

### 包括内部/前端镜像 (--all) {#all}

`--all` 标志用于允许清除内部辅助镜像和使用 `#syntax=` 指令或 `BUILDKIT_SYNTAX` 构建参数设置的前端镜像。

### 提供过滤器值 (--filter) {#filter}

您可以使用 `--filter` 标志精细控制要删除的缓存记录。

过滤器格式为 `<key><op><value>` 的形式,称为选择器。所有选择器都必须匹配目标对象,过滤器才为真。我们定义了用于相等的 `=` 操作符,用于不等的 `!=` 操作符,以及用于正则表达式的 `~=` 操作符。

有效的过滤器键包括:
- `until` 标志用于保留在最近持续时间内使用过的记录。值是持续时间字符串,例如 `24h` 或 `2h30m`,允许的单位为 `(h)小时`、`(m)分钟` 和 `(s)秒`。
- `id` 标志用于针对特定的镜像 ID。
- `parents` 标志用于针对指定镜像 ID 的父记录。多个父 ID 用分号 (`;`) 分隔。
- `description` 标志用于针对描述为指定子字符串的记录。
- `inuse` 标志用于针对正在活跃使用且因此无法回收的记录。
- `mutable` 标志用于针对可变的记录。
- `immutable` 标志用于针对不可变的记录。
- `shared` 标志用于针对与其他资源(通常是镜像)共享的记录。
- `private` 标志用于针对未共享的记录。
- `type` 标志用于按类型针对记录。有效类型包括:
  - `internal`
  - `frontend`
  - `source.local`
  - `source.git.checkout`
  - `exec.cachemount`
  - `regular`

示例:

```console
docker buildx prune --filter "until=24h"
docker buildx prune --filter "description~=golang"
docker buildx prune --filter "parents=dpetmoi6n0yqanxjqrbnofz9n;kgoj0q6g57i35gdyrv546alz7"
docker buildx prune --filter "type=source.local"
docker buildx prune --filter "type!=exec.cachemount"
```

> [!NOTE]
> 多个 `--filter` 标志之间进行 AND 运算。

### 允许为缓存保留的最大磁盘空间量 (--max-used-space) {#max-used-space}

`--max-used-space` 标志允许设置构建缓存可以使用的最大磁盘空间量。如果缓存使用的磁盘空间超过此值,最近最少使用的缓存记录将被删除,直到总使用空间小于或等于指定值。

该值以字节为单位指定。您可以使用易读的内存字符串,例如 `128mb`、`2gb` 等。单位不区分大小写。

### 修剪后的目标可用磁盘空间量 (--min-free-space) {#min-free-space}

`--min-free-space` 标志允许设置修剪后应该可用的目标磁盘空间量。如果可用磁盘空间小于此值,最近最少使用的缓存记录将被删除,直到可用空间大于或等于指定值。

该值以字节为单位指定。您可以使用易读的内存字符串,例如 `128mb`、`2gb` 等。单位不区分大小写。

### 始终允许为缓存保留的磁盘空间量 (--reserved-space) {#reserved-space}

`--reserved-space` 标志允许设置应始终为构建缓存保留的磁盘空间量。如果可用磁盘空间小于此值,最近最少使用的缓存记录将被删除,直到可用空间大于或等于指定值。

该值以字节为单位指定。您可以使用易读的内存字符串,例如 `128mb`、`2gb` 等。单位不区分大小写。

### 覆盖配置的构建器实例 (--builder) {#builder}

与 [`buildx --builder`](/reference/cli/docker/buildx/#builder) 相同。
