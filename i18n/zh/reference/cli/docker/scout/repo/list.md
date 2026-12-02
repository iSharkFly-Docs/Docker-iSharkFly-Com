---
title: docker scout repo list
description: 列出 Docker Scout 仓库
---

# docker scout repo list

**描述：** 列出 Docker Scout 仓库

**用法：** `docker scout repo list`

## 描述

docker scout repo list 命令显示组织中的所有仓库。

如果未提供 ORG，则将使用默认配置的组织。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--filter` |  | 按名称过滤仓库的正则表达式 |
| `--only-disabled` |  | 仅过滤禁用的仓库 |
| `--only-enabled` |  | 仅过滤启用的仓库 |
| `--only-registry` |  | 仅过滤特定注册表：<br>- hub.docker.com<br>- ecr (AWS ECR) |
| `--org` |  | Docker 组织的命名空间 |
