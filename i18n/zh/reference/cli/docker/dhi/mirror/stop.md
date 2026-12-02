---
title: docker dhi mirror stop
description: 停止镜像一个或多个 Docker 加固镜像
---

# docker dhi mirror stop

**描述：** 停止镜像一个或多个 Docker 加固镜像

**用法：** `docker dhi mirror stop <repository> [repository...]`

## 描述

停止镜像一个或多个 Docker 加固镜像仓库。

可以将多个仓库指定为位置参数。

每个仓库可以指定为：
  - namespace/name（例如，myorg/dhi-python）- org 必须与 --org 标志或配置匹配
  - 仅名称（例如，dhi-python）- 为简单起见，可以省略命名空间，
    命令将自动默认使用当前组织

示例：
  # 停止镜像单个仓库
  docker dhi mirror stop myorg/dhi-python --org myorg

  # 仅使用名称停止镜像（默认使用当前组织）
  docker dhi mirror stop dhi-python --org myorg

  # 停止镜像多个仓库
  docker dhi mirror stop dhi-python dhi-golang dhi-node --org myorg

  # 停止镜像并删除仓库
  docker dhi mirror stop dhi-python dhi-golang --org myorg --delete

  # 停止镜像，删除且不显示确认提示
  docker dhi mirror stop dhi-python dhi-golang --org myorg --delete --force

  # 停止镜像所有匹配筛选器的仓库（使用 shell 替换）
  docker dhi mirror stop $(docker dhi mirror list --org myorg --filter golang --json | jq -r '.[].repository') --org myorg

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--delete` |  | 停止镜像后删除仓库 |
| `-f`, `--force` |  | 删除仓库时跳过确认提示 |
