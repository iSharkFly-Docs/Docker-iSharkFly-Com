---
title: docker compose convert
description: 将 compose 文件转换为平台的规范格式
---

# docker compose convert

**描述：** 将 compose 文件转换为平台的规范格式

**用法：** `docker compose convert [OPTIONS] [SERVICE...]`

**别名：** `docker compose config`

## 描述

`docker compose convert` 渲染要应用于目标平台的实际数据模型。与 Docker 引擎一起使用时，
它合并由 `-f` 标志设置的 Compose 文件，解析 Compose 文件中的变量，并将简写符号扩展为规范格式。

为了允许从 docker-compose 平滑迁移，此子命令声明了别名 `docker compose config`

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--format` | `yaml` | 格式化输出。值：[yaml \| json] |
| `--hash` |  | 每行打印一个服务配置哈希。 |
| `--images` |  | 每行打印一个镜像名称。 |
| `--no-consistency` |  | 不检查模型一致性 - 警告：可能会产生无效的 Compose 输出 |
| `--no-interpolate` |  | 不插值环境变量。 |
| `--no-normalize` |  | 不规范化 compose 模型。 |
| `-o`, `--output` |  | 保存到文件（默认为 stdout） |
| `--profiles` |  | 每行打印一个配置文件名称。 |
| `-q`, `--quiet` |  | 仅验证配置，不打印任何内容。 |
| `--resolve-image-digests` |  | 将镜像标签固定到摘要。 |
| `--services` |  | 每行打印一个服务名称。 |
| `--volumes` |  | 每行打印一个卷名称。 |
