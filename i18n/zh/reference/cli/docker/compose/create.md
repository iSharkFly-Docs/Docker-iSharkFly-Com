---
title: docker compose create
description: 为服务创建容器
---

# docker compose create

**描述：** 为服务创建容器

**用法：** `docker compose create [OPTIONS] [SERVICE...]`

## 描述

为服务创建容器

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--build` |  | 在启动容器之前构建镜像 |
| `--force-recreate` |  | 即使配置和镜像未更改，也重新创建容器 |
| `--no-build` |  | 不构建镜像，即使这是策略 |
| `--no-recreate` |  | 如果容器已经存在，不重新创建它们。与 --force-recreate 不兼容。 |
| `--pull` | `policy` | 在运行之前拉取镜像（"always"\|"missing"\|"never"\|"build"） |
| `--quiet-pull` |  | 拉取时不打印进度信息 |
| `--remove-orphans` |  | 删除 Compose 文件中未定义的服务的容器 |
| `--scale` |  | 将 SERVICE 扩展到 NUM 个实例。如果存在，覆盖 Compose 文件中的 `scale` 设置。 |
| `-y`, `--yes` |  | 对所有提示假定为 "yes" 并以非交互方式运行 |
