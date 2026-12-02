---
title: docker container update
description: "更新一个或多个容器的配置"
---

# docker container update

**描述：** 更新一个或多个容器的配置

**用法：** `docker container update [OPTIONS] CONTAINER [CONTAINER...]`

**别名：** `docker update`

## 描述

`docker update` 命令动态更新容器配置。您可以使用此命令防止容器消耗 Docker 主机上过多的资源。使用单个命令，您可以对单个容器或多个容器设置限制。要指定多个容器，请提供以空格分隔的容器名称或 ID 列表。

> [!WARNING]
> `docker update` 和 `docker container update` 命令不支持 Windows 容器。
{ .warning }

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--blkio-weight` |  | 块 IO（相对权重），介于 10 和 1000 之间，或 0 表示禁用（默认 0） |
| `--cpu-period` |  | 限制 CPU CFS（完全公平调度器）周期 |
| `--cpu-quota` |  | 限制 CPU CFS（完全公平调度器）配额 |
| `--cpu-rt-period` |  | API 1.25+ 限制 CPU 实时周期（微秒） |
| `--cpu-rt-runtime` |  | API 1.25+ 限制 CPU 实时运行时间（微秒） |
| `-c`, `--cpu-shares` |  | CPU 份额（相对权重） |
| `--cpus` |  | API 1.29+ CPU 数量 |
| `--cpuset-cpus` |  | 允许执行的 CPU（0-3, 0,1） |
| `--cpuset-mems` |  | 允许执行的内存节点（0-3, 0,1） |
| `-m`, `--memory` |  | 内存限制 |
| `--memory-reservation` |  | 内存软限制 |
| `--memory-swap` |  | 交换限制等于内存加交换：-1 表示启用无限交换 |
| `--pids-limit` |  | API 1.40+ 调整容器 PID 限制（设置 -1 表示无限制） |
| `--restart` |  | 容器退出时应用的重启策略 |

## 示例

以下部分说明了使用此命令的方法。

### 更新容器的 cpu-shares (--cpu-shares) {#cpu-shares}

要将容器的 cpu-shares 限制为 512，首先确定容器名称或 ID。您可以使用 `docker ps` 查找这些值。您也可以使用 `docker run` 命令返回的 ID。然后，执行以下操作：

```console
$ docker update --cpu-shares 512 abebf7571666
```

### 使用 cpu-shares 和 memory 更新容器 (-m, --memory) {#memory}

要为多个容器更新多个资源配置：

```console
$ docker update --cpu-shares 512 -m 300M abebf7571666 hopeful_morse
```

### 更新容器的重启策略 (--restart) {#restart}

您可以更改运行中容器的重启策略。在容器上运行 `docker update` 后，新的重启策略会立即生效。

要更新一个或多个容器的重启策略：

```console
$ docker update --restart=on-failure:3 abebf7571666 hopeful_morse
```

请注意，如果容器使用 `--rm` 标志启动，则无法更新其重启策略。`AutoRemove` 和 `RestartPolicy` 对于容器是互斥的。
