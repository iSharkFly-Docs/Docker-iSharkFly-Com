---
title: docker model stop-runner
description: 停止 Docker Model Runner（仅限 Docker Engine）
---

# docker model stop-runner

**描述：** 停止 Docker Model Runner（仅限 Docker Engine）

**用法：** `docker model stop-runner`

## 描述

此命令通过移除正在运行的容器来停止 Docker Model Runner，但在磁盘上保留容器镜像。当您想暂时停止运行器但计划稍后重新启动时，请使用此命令。

要完全移除运行器包括镜像，请改用 `docker model uninstall-runner --images`。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--models` |  | 移除模型存储卷 |
