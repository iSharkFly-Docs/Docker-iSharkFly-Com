---
title: docker scout repo disable
description: 禁用 Docker Scout
---

# docker scout repo disable

**描述：** 禁用 Docker Scout

**用法：** `docker scout repo disable [REPOSITORY]`

## 描述

docker scout repo disable 命令在仓库上禁用 Docker Scout。


## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--all` |  | 禁用组织的所有仓库。不能与 --filter 一起使用。 |
| `--filter` |  | 按名称过滤仓库的正则表达式 |
| `--integration` |  | 用于启用镜像的集成名称 |
| `--org` |  | Docker 组织的命名空间 |
| `--registry` |  | 容器注册表 |

## 示例

### 禁用特定仓库

```console
$ docker scout repo disable my/repository
```

### 禁用组织的所有仓库

```console
$ docker scout repo disable --all
```

### 根据过滤器禁用某些仓库

```console
$ docker scout repo disable --filter namespace/backend
```

### 禁用来自特定注册表的仓库

```console
$ docker scout repo disable my/repository --registry 123456.dkr.ecr.us-east-1.amazonaws.com
```
