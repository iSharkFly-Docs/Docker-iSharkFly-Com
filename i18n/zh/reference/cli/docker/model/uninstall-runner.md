---
title: docker model uninstall-runner
description: 卸载 Docker Model Runner（仅限 Docker Engine）
---

# docker model uninstall-runner

**描述：** 卸载 Docker Model Runner（仅限 Docker Engine）

**用法：** `docker model uninstall-runner`

## 描述

卸载 Docker Model Runner（仅限 Docker Engine）

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--backend` |  | 卸载延迟后端（例如 vllm、diffusers） |
| `--images` |  | 移除 docker/model-runner 镜像 |
| `--models` |  | 移除模型存储卷 |
