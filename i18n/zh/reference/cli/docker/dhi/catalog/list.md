---
title: docker dhi catalog list
description: 列出可用的 Docker 强化镜像
---

# docker dhi catalog list

**描述：** 列出可用的 Docker 强化镜像

**用法：** `docker dhi catalog list`

## 描述

列出目录中所有可用的 Docker 强化镜像和 Helm chart

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `-f`, `--filter` |  | 按名称过滤（不区分大小写的子字符串匹配） |
| `--fips` |  | 过滤符合 FIPS 标准的镜像（使用 --fips=false 来排除） |
| `--json` |  | 以 JSON 格式输出 |
| `--stig` |  | 过滤经过 STIG 认证的镜像（使用 --stig=false 来排除） |
| `--type` |  | 按类型过滤（image、helm、chart 或 helm-chart） |
