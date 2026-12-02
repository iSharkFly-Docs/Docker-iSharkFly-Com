---
title: docker volume rm
description: 删除一个或多个卷
---

# docker volume rm

**描述：** 删除一个或多个卷

**用法：** `docker volume rm [OPTIONS] VOLUME [VOLUME...]`

**别名：** `docker volume remove`

## 描述

删除一个或多个卷。您无法删除正在被容器使用的卷。


## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `-f`, `--force` |  | API 1.25+ 强制删除一个或多个卷 |

## 示例

```console
$ docker volume rm hello

hello
```
