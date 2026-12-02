---
title: docker model install-runner
description: 安装 Docker Model Runner（仅限 Docker Engine）
---

# docker model install-runner

**描述：** 安装 Docker Model Runner（仅限 Docker Engine）

**用法：** `docker model install-runner`

## 描述

此命令在执行 docker model 命令时会隐式运行。您可以显式运行此命令以添加新配置。


## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--backend` |  | 指定后端（llama.cpp\|vllm\|diffusers）。默认：llama.cpp |
| `--debug` |  | 启用调试日志记录 |
| `--do-not-track` |  | 不在 Docker Model Runner 中追踪模型使用情况 |
| `--gpu` | `auto` | 指定 GPU 支持（none\|auto\|cuda\|rocm\|musa\|cann） |
| `--host` | `127.0.0.1` | Docker Model Runner 绑定的主机地址 |
| `--port` |  | Docker Model Runner 的 Docker 容器端口（默认：Docker Engine 为 12434，云模式为 12435） |
| `--proxy-cert` |  | 用于代理 SSL 检查的 CA 证书文件路径 |
| `--tls` |  | 为 Docker Model Runner API 启用 TLS/HTTPS |
| `--tls-cert` |  | TLS 证书文件路径（如未提供则自动生成） |
| `--tls-key` |  | TLS 私钥文件路径（如未提供则自动生成） |
| `--tls-port` |  | Docker Model Runner 的 TLS 端口（默认：Docker Engine 为 12444，云模式为 12445） |
