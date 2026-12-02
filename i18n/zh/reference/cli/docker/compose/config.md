---
title: docker compose config
description: 以规范格式解析、解析和渲染 compose 文件
---

# docker compose config

**描述：** 以规范格式解析、解析和渲染 compose 文件

**用法：** `docker compose config [OPTIONS] [SERVICE...]`

## 描述

`docker compose config` 渲染要应用于 Docker 引擎的实际数据模型。
它合并由 `-f` 标志设置的 Compose 文件，解析 Compose 文件中的变量，并将简写符号扩展为规范格式。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--environment` |  | 打印用于插值的环境。 |
| `--format` |  | 格式化输出。值：[yaml \| json] |
| `--hash` |  | 每行打印一个服务配置哈希。 |
| `--images` |  | 每行打印一个镜像名称。 |
| `--lock-image-digests` |  | 生成包含镜像摘要的覆盖文件 |
| `--models` |  | 每行打印一个模型名称。 |
| `--networks` |  | 每行打印一个网络名称。 |
| `--no-consistency` |  | 不检查模型一致性 - 警告：可能会产生无效的 Compose 输出 |
| `--no-env-resolution` |  | 不解析服务环境文件 |
| `--no-interpolate` |  | 不插值环境变量 |
| `--no-normalize` |  | 不规范化 compose 模型 |
| `--no-path-resolution` |  | 不解析文件路径 |
| `-o`, `--output` |  | 保存到文件（默认为 stdout） |
| `--profiles` |  | 每行打印一个配置文件名称。 |
| `-q`, `--quiet` |  | 仅验证配置，不打印任何内容 |
| `--resolve-image-digests` |  | 将镜像标签固定到摘要 |
| `--services` |  | 每行打印一个服务名称。 |
| `--variables` |  | 打印模型变量和默认值。 |
| `--volumes` |  | 每行打印一个卷名称。 |
