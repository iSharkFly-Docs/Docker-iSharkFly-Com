---
title: docker scout cache prune
description: 删除临时或缓存数据
---

# docker scout cache prune

**描述：** 删除临时或缓存数据

**用法：** `docker scout cache prune`

## 描述

`docker scout cache prune` 命令删除临时数据和 SBOM 缓存。

默认情况下，`docker scout cache prune` 仅删除临时数据。
要删除临时数据并清除 SBOM 缓存，请使用 `--sboms` 标志。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `-f`, `--force` |  | 不提示确认 |
| `--sboms` |  | 清理缓存的 SBOM |

## 示例

### 删除临时数据

```console
$ docker scout cache prune
? Are you sure to delete all temporary data? Yes
    ✓ temporary data deleted
```

### 删除临时和缓存数据

```console
$ docker scout cache prune --sboms
? Are you sure to delete all temporary data and all cached SBOMs? Yes
    ✓ temporary data deleted
    ✓ cached SBOMs deleted
```
