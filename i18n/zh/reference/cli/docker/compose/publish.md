---
title: docker compose publish
description: 发布 compose 应用程序
---

# docker compose publish

**描述：** 发布 compose 应用程序

**用法：** `docker compose publish [OPTIONS] REPOSITORY[:TAG]`

## 描述

发布 compose 应用程序

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--app` |  | 已发布的 compose 应用程序（包括引用的镜像） |
| `--oci-version` |  | OCI 镜像/工件规范版本（默认自动确定） |
| `--resolve-image-digests` |  | 将镜像标签固定到摘要 |
| `--with-env` |  | 在已发布的 OCI 工件中包含环境变量 |
| `-y`, `--yes` |  | 对所有提示假定为 "yes" |
