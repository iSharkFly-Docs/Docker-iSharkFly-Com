---
title: docker context use
description: "设置默认 docker 上下文"
---

# docker context use

**描述：** 设置默认 docker 上下文

**用法：** `docker context use CONTEXT`

## 描述

`docker context use` 命令设置 Docker CLI 的默认上下文。

`docker context use` 命令通过更新您的 CLI 配置（`~/.docker/config.json`）来设置 Docker CLI 的默认上下文。此更改是持久的，会影响共享该配置的所有 shell 和会话，而不仅仅是当前终端。

对于一次性命令或每个 shell 的使用，请改用 `--context` 或 `DOCKER_CONTEXT` 环境变量。

## 示例

### 设置默认（粘性）上下文

这将更新 CLI 配置并应用于新的终端会话：

```bash
$ docker context use my-context
my-context

$ docker context show
my-context
```

### 对单个命令使用上下文

使用全局 `--context` 标志以避免更改默认值：

```bash
$ docker --context my-context ps
```

### 对当前 shell 会话使用上下文

设置 `DOCKER_CONTEXT` 以在当前 shell 中覆盖配置的默认值：

```bash
$ export DOCKER_CONTEXT=my-context
$ docker context show
my-context
```

要停止覆盖：

```bash
$ unset DOCKER_CONTEXT
```

### 切换回默认上下文

```bash
$ docker context use default
default
```
