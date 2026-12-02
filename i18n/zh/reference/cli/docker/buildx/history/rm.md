---
title: docker buildx history rm
description: 删除构建记录
---

# docker buildx history rm

**描述：** 删除构建记录

**用法：** `docker buildx history rm [OPTIONS] [REF...]`

## 描述

从当前构建器的历史记录中删除一个或多个构建记录。您可以通过 ID 或偏移量删除特定构建，或使用 `--all` 标志一次性删除所有记录。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--all` |  | 删除所有构建记录 |

## 示例

### 删除特定构建

```console
# 使用构建 ID
docker buildx history rm qu2gsuo8ejqrwdfii23xkkckt

# 或使用相对偏移量
docker buildx history rm ^1
```

### 删除多个构建

```console
# 使用构建 ID
docker buildx history rm qu2gsuo8ejqrwdfii23xkkckt qsiifiuf1ad9pa9qvppc0z1l3

# 或使用相对偏移量
docker buildx history rm ^1 ^2
```

### 删除当前构建器的所有构建记录 (--all) {#all}

```console
docker buildx history rm --all
```
