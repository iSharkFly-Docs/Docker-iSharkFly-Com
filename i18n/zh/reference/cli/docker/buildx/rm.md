---
title: docker buildx rm
description: 删除一个或多个构建器实例
---

# docker buildx rm

**描述：** 删除一个或多个构建器实例

**用法：** `docker buildx rm [OPTIONS] [NAME...]`

## 描述

删除指定的或当前的构建器。尝试删除默认构建器是无操作的。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--all-inactive` |  | 删除所有非活动构建器 |
| `-f`, `--force` |  | 不提示确认 |
| `--keep-daemon` |  | 保持 BuildKit 守护进程运行 |
| `--keep-state` |  | 保留 BuildKit 状态 |
| `--timeout` | `20s` | 覆盖加载构建器状态的默认超时时间 |

## 示例

### 删除所有非活动构建器 (--all-inactive) {#all-inactive}

删除未处于运行状态的构建器。

```console
$ docker buildx rm --all-inactive
WARNING! This will remove all builders that are not in running state. Are you sure you want to continue? [y/N] y
```

### 覆盖配置的构建器实例 (--builder) {#builder}

与 [`buildx --builder`](/reference/cli/docker/buildx/#builder) 相同。

### 不提示确认 (--force) {#force}

在删除非活动构建器之前不提示确认。

```console
$ docker buildx rm --all-inactive --force
```

### 保持 BuildKit 守护进程运行 (--keep-daemon) {#keep-daemon}

在删除 buildx 上下文后保持 BuildKit 守护进程运行。当您独立管理 BuildKit 守护进程和 buildx 上下文时,这很有用。仅由 [`docker-container`](https://docs.docker.com/build/drivers/docker-container/) 和 [`kubernetes`](https://docs.docker.com/build/drivers/kubernetes/) 驱动程序支持。

### 保留 BuildKit 状态 (--keep-state) {#keep-state}

保留 BuildKit 状态,以便具有相同名称的新构建器可以重用它。目前仅由 [`docker-container` 驱动程序](https://docs.docker.com/build/drivers/docker-container/)支持。
