---
title: docker builder build
description: 从 Dockerfile 构建镜像
---

# docker builder build

**描述：** 从 Dockerfile 构建镜像

**用法：** `docker builder build [OPTIONS] PATH | URL | -`

**别名：** `docker image build`, `docker build`

## 描述

更多信息请参见 [docker build](/reference/cli/docker/image/build)。


## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--add-host` |  | 添加自定义的主机到 IP 映射（`host:ip`） |
| `--build-arg` |  | 设置构建时变量 |
| `--cache-from` |  | 作为缓存源考虑的镜像 |
| `--cgroup-parent` |  | 为构建期间的 `RUN` 指令设置父 cgroup |
| `--compress` |  | 使用 gzip 压缩构建上下文 |
| `--cpu-period` |  | 限制 CPU CFS（完全公平调度器）周期 |
| `--cpu-quota` |  | 限制 CPU CFS（完全公平调度器）配额 |
| `-c`, `--cpu-shares` |  | CPU 份额（相对权重） |
| `--cpuset-cpus` |  | 允许执行的 CPU（0-3, 0,1） |
| `--cpuset-mems` |  | 允许执行的内存（0-3, 0,1） |
| `-f`, `--file` |  | Dockerfile 的名称（默认为 `PATH/Dockerfile`） |
| `--force-rm` |  | 总是删除中间容器 |
| `--iidfile` |  | 将镜像 ID 写入文件 |
| `--isolation` |  | 容器隔离技术 |
| `--label` |  | 为镜像设置元数据 |
| `-m`, `--memory` |  | 内存限制 |
| `--memory-swap` |  | 交换限制等于内存加交换：-1 启用无限交换 |
| `--network` |  | API 1.25+ 为构建期间的 RUN 指令设置网络模式 |
| `--no-cache` |  | 构建镜像时不使用缓存 |
| `--platform` |  | API 1.38+ 如果服务器支持多平台，则设置平台 |
| `--pull` |  | 始终尝试拉取镜像的较新版本 |
| `-q`, `--quiet` |  | 抑制构建输出并在成功时打印镜像 ID |
| `--rm` | `true` | 成功构建后删除中间容器 |
| `--security-opt` |  | 安全选项 |
| `--shm-size` |  | `/dev/shm` 的大小 |
| `--squash` |  | API 1.25+ **实验性（守护进程）** 将新构建的层压缩为单个新层 |
| `-t`, `--tag` |  | 以 `name:tag` 格式命名并可选择性地添加标签 |
| `--target` |  | 设置要构建的目标构建阶段。 |
| `--ulimit` |  | Ulimit 选项 |
