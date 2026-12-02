---
title: docker model restart-runner
description: 重启 Docker Model Runner（仅限 Docker Engine）
---

# docker model restart-runner

**描述：** 重启 Docker Model Runner（仅限 Docker Engine）

**用法：** `docker model restart-runner`

## 描述

此命令在不拉取容器镜像的情况下重启 Docker Model Runner。当您本地已有所需镜像时，请使用此命令重启运行器。

对于首次设置或确保拥有最新镜像，请改用 `docker model install-runner`。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--debug` |  | 启用调试日志记录 |
| `--do-not-track` |  | 不在 Docker Model Runner 中追踪模型使用情况 |
| `--gpu` | `auto` | 指定 GPU 支持（none\|auto\|cuda\|rocm\|musa\|cann） |
| `--host` | `127.0.0.1` | Docker Model Runner 绑定的主机地址 |
| `--port` |  | Docker Model Runner 的 Docker 容器端口（默认：Docker Engine 为 12434，云模式为 12435） |
| `--proxy-cert` |  | 用于代理 SSL 检查的 CA 证书文件路径 |
