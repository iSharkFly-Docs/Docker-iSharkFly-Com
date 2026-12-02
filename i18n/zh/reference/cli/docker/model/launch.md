---
title: docker model launch
description: 启动配置为使用 Docker Model Runner 的应用程序
---

# docker model launch

**描述：** 启动配置为使用 Docker Model Runner 的应用程序

**用法：** `docker model launch [APP] [-- APP_ARGS...]`

## 描述

启动配置为使用 Docker Model Runner 的应用程序。

如果不带参数，则列出所有支持的应用程序。

支持的应用程序：anythingllm、claude、codex、openclaw、opencode、openwebui

示例：
  docker model launch
  docker model launch opencode
  docker model launch claude -- --help
  docker model launch openwebui --port 3000
  docker model launch claude --config

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--config` |  | 打印配置而不启动 |
| `--detach` |  | 在后台运行容器化应用程序 |
| `--dry-run` |  | 打印将要执行的命令而不实际运行 |
| `--image` |  | 覆盖容器化应用程序的容器镜像 |
| `--model` |  | 要使用的模型（用于 opencode） |
| `--port` |  | 要暴露的主机端口（Web UI） |
