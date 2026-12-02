---
title: docker desktop enable model-runner
description: "管理 Docker Model Runner 设置"
---

# docker desktop enable model-runner

**描述：** 管理 Docker Model Runner 设置

**用法：** `docker desktop enable model-runner [OPTIONS]`

## 描述

启用和管理 'docker model' 使用的 Docker Model Runner 设置

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--no-tcp` |  | 禁用 TCP 连接。不能与 --tcp 一起使用。 |
| `--tcp` | `12434` | 启用或更改 TCP 连接端口（1-65535）。不能与 --no-tcp 一起使用。 |
| `--cors` | `all` | CORS 配置。可以是 `all`、`none` 或以逗号分隔的允许来源列表。 |
| `--gpu` |  | 为 Model Runner 启用 GPU 支持（仅限 Windows）。 |
