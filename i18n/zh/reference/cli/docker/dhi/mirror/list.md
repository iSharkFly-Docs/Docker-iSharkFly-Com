---
title: docker dhi mirror list
description: 列出所有已镜像的 Docker 加固镜像
---

# docker dhi mirror list

**描述：** 列出所有已镜像的 Docker 加固镜像

**用法：** `docker dhi mirror list`

## 描述

列出当前正在镜像到您组织镜像仓库的所有 Docker 加固镜像。

显示源仓库、目标仓库和镜像状态。

示例：
  # 列出所有已镜像的仓库
  docker dhi mirror list --org myorg

  # 仅列出镜像仓库
  docker dhi mirror list --org myorg --type image

  # 仅列出 Helm Chart 仓库
  docker dhi mirror list --org myorg --type helm-chart

  # 按名称搜索特定仓库
  docker dhi mirror list --org myorg --filter dhi-python

  # 以 JSON 格式输出
  docker dhi mirror list --org myorg --json

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `-f`, `--filter` |  | 按仓库名称筛选（部分匹配） |
| `--json` |  | 以 JSON 格式输出 |
| `--type` |  | 按仓库类型筛选（image 或 helm-chart） |
