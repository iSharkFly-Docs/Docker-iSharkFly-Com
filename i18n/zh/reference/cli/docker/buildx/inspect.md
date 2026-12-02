---
title: docker buildx inspect
description: 检查当前构建器实例
---

# docker buildx inspect

**描述：** 检查当前构建器实例

**用法：** `docker buildx inspect [NAME]`

## 描述

显示有关当前或指定构建器的信息。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--bootstrap` |  | 确保在检查前构建器已启动 |
| `--timeout` | `20s` | 覆盖加载构建器状态的默认超时 |

## 示例

### 确保构建器在检查前正在运行 (--bootstrap) {#bootstrap}

使用 `--bootstrap` 选项确保构建器在检查前正在运行。如果驱动程序是 `docker-container`，则 `--bootstrap` 会启动 BuildKit 容器并等待其运行。引导在构建期间自动完成，因此不是必需的。在关联构建器节点的生命周期内使用同一个 BuildKit 容器（如 `buildx ls` 中显示）。

### 覆盖配置的构建器实例 (--builder) {#builder}

与 [`buildx --builder`](/reference/cli/docker/buildx/#builder) 相同。

### 获取构建器实例的信息

默认情况下，`inspect` 显示有关当前构建器的信息。指定要检查的构建器名称以获取有关该构建器的信息。以下示例显示有关名为 `elated_tesla` 的构建器实例的信息：

> [!NOTE]
> 节点构建平台旁边的星号 (`*`) 表示它们在 `buildx create` 期间手动设置。否则，平台是自动检测的。

```console
$ docker buildx inspect elated_tesla
Name:          elated_tesla
Driver:        docker-container
Last Activity: 2022-11-30 12:42:47 +0100 CET

Nodes:
Name:           elated_tesla0
Endpoint:       unix:///var/run/docker.sock
Driver Options: env.BUILDKIT_STEP_LOG_MAX_SPEED="10485760" env.JAEGER_TRACE="localhost:6831" image="moby/buildkit:latest" network="host" env.BUILDKIT_STEP_LOG_MAX_SIZE="10485760"
Status:         running
Flags:          --debug --allow-insecure-entitlement security.insecure --allow-insecure-entitlement network.host
BuildKit:       v0.10.6
Platforms:      linux/arm64*, linux/arm/v7, linux/arm/v6
Labels:
 org.mobyproject.buildkit.worker.executor:         oci
 org.mobyproject.buildkit.worker.hostname:         docker-desktop
 org.mobyproject.buildkit.worker.network:          host
 org.mobyproject.buildkit.worker.oci.process-mode: sandbox
 org.mobyproject.buildkit.worker.selinux.enabled:  false
 org.mobyproject.buildkit.worker.snapshotter:      overlayfs
GC Policy rule#0:
 All:           false
 Filters:       type==source.local,type==exec.cachemount,type==source.git.checkout
 Keep Duration: 48h0m0s
 Keep Bytes:    488.3MiB
GC Policy rule#1:
 All:           false
 Keep Duration: 1440h0m0s
 Keep Bytes:    24.21GiB
GC Policy rule#2:
 All:        false
 Keep Bytes: 24.21GiB
GC Policy rule#3:
 All:        true
 Keep Bytes: 24.21GiB
```

`debug` 标志也可用于获取有关构建器的更多信息：

```console
$ docker --debug buildx inspect elated_tesla
```
