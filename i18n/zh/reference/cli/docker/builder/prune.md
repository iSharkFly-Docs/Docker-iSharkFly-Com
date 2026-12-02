---
title: docker builder prune
description: 删除构建缓存
---

# docker builder prune

**描述：** 删除构建缓存

**用法：** `docker builder prune`

## 描述

删除构建缓存

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `-a`, `--all` |  | 删除所有未使用的构建缓存，不仅是悬空的缓存 |
| `--filter` |  | 提供过滤值（例如 `until=24h`） |
| `-f`, `--force` |  | 不提示确认 |
| `--keep-storage` |  | 为缓存保留的磁盘空间量 |
