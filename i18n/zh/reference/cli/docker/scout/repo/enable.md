---
title: docker scout repo enable
description: 启用 Docker Scout
---

# docker scout repo enable

**描述：** 启用 Docker Scout

**用法：** `docker scout repo enable [REPOSITORY]`

## 描述

docker scout repo enable 命令在仓库上启用 Docker Scout。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--all` |  | 启用组织的所有仓库。不能与 --filter 一起使用。 |
| `--filter` |  | 按名称过滤仓库的正则表达式 |
| `--integration` |  | 用于启用镜像的集成名称 |
| `--org` |  | Docker 组织的命名空间 |
| `--registry` |  | 容器注册表 |

## 示例

### 启用特定仓库

```console
$ docker scout repo enable my/repository
```

### 启用组织的所有仓库

```console
$ docker scout repo enable --all
```

### 根据过滤器启用某些仓库

```console
$ docker scout repo enable --filter namespace/backend
```

### 启用来自特定注册表的仓库

```console
$ docker scout repo enable my/repository --registry 123456.dkr.ecr.us-east-1.amazonaws.com
```
