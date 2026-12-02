---
title: docker scout config
description: 管理 Docker Scout 配置
---

# docker scout config

**描述：** 管理 Docker Scout 配置

**用法：** `docker scout config [KEY] [VALUE]`

## 描述

`docker scout config` 允许您列出、获取和设置 Docker Scout 配置。

可用的配置键：

- `organization`：默认使用的 Docker 组织的命名空间。

## 示例

### 列出现有配置

```console
$ docker scout config
organization=my-org-namespace
```

### 打印配置值

```console
$ docker scout config organization
my-org-namespace
```

### 设置配置值

```console
$ docker scout config organization my-org-namespace
    ✓ Successfully set organization to my-org-namespace
```
