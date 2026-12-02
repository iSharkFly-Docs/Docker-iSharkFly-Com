---
title: docker offload start
description: 启动 Docker Offload v1 会话
---

# docker offload start

**描述：** 启动 Docker Offload v1 会话

**用法：** `docker offload start`

## 描述

启动 Docker Offload v1 会话。

此命令属于 Docker Offload v1，当 Docker Desktop 设置中的 **Enable Docker Offload** 开启时可用。如果该设置关闭或未显示，您的 Docker 命令将使用当前版本的 Docker Offload，它使用 `docker offload create` 代替。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `-a`, `--account` |  | 要使用的 Docker 账户 |
| `--timeout` | `10s` | 等待引擎准备就绪的时间 |
