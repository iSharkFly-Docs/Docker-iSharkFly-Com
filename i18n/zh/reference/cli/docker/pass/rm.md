---
title: docker pass rm
description: 从本地密钥链中删除密钥。
---

# docker pass rm

**描述：** 从本地密钥链中删除密钥。

**用法：** `docker pass rm name1 name2 ... [flags]`

## 描述

从本地操作系统密钥链中删除一个或多个指定名称的密钥。使用 `--all` 可一次性删除所有存储的密钥。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--all` |  | 删除所有密钥 |

## 示例

### 删除特定密钥

```console
$ docker pass rm GH_TOKEN
```

### 删除多个密钥

```console
$ docker pass rm GH_TOKEN NPM_TOKEN
```

### 删除所有密钥

```console
$ docker pass rm --all
```
