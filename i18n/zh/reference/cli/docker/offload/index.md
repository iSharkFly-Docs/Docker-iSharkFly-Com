---
title: docker offload
description: 从 CLI 控制 Docker Offload
---

# docker offload

**描述：** 从 CLI 控制 Docker Offload

**用法：** `docker offload`

## 描述

从 CLI 控制 Docker Offload。

Docker Offload 有两个版本，某些命令仅属于其中一个版本。

| 命令 | Docker Offload | Docker Offload v1 |
| --- | --- | --- |
| `docker offload create` | 是 | 否 |
| `docker offload rm` | 是 | 否 |
| `docker offload start` | 否 | 是 |
| `docker offload stop` | 是 | 是 |
| `docker offload status` | 是 | 是 |
| `docker offload diagnose` | 否 | 是 |
| `docker offload version` | 是 | 是 |

运行属于另一个版本的命令会报告错误，告诉您需要更改哪个设置。有关更多信息，请参阅 [Docker Offload](/offload/) 和 [Docker Offload v1](/offload/v1/)。

## 子命令

| 命令 | 描述 |
|---------|-------------|
| [`docker offload create`](/reference/cli/docker/offload/create) | 创建 Docker Offload 云沙盒 |
| [`docker offload diagnose`](/reference/cli/docker/offload/diagnose) | 打印 Docker Offload 的诊断信息 |
| [`docker offload rm`](/reference/cli/docker/offload/rm) | 移除 Docker Offload 云沙盒 |
| [`docker offload start`](/reference/cli/docker/offload/start) | 启动 Docker Offload v1 会话 |
| [`docker offload status`](/reference/cli/docker/offload/status) | 显示 Docker Offload 连接的状态 |
| [`docker offload stop`](/reference/cli/docker/offload/stop) | 停止 Docker Offload 会话 |
| [`docker offload version`](/reference/cli/docker/offload/version) | 打印版本 |
