---
title: docker compose watch
description: 监视服务的构建上下文，当文件更新时重建/刷新容器
---

# docker compose watch

**描述：** 监视服务的构建上下文，当文件更新时重建/刷新容器


**用法：** `docker compose watch [SERVICE...]`

## 描述

监视服务的构建上下文，当文件更新时重建/刷新容器


## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--no-up` |  | 在监视之前不构建和启动服务 |
| `--prune` | `true` | 在重建时清理悬空镜像 |
| `--quiet` |  | 隐藏构建输出 |
