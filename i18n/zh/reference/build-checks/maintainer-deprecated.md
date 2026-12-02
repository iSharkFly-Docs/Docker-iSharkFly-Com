---
title: MaintainerDeprecated
description: MAINTAINER 指令已弃用,请改用标签来定义镜像作者
---

# MaintainerDeprecated

## 输出

```text
MAINTAINER instruction is deprecated in favor of using label
```

## 描述

历史上用于指定 Dockerfile 作者的 `MAINTAINER` 指令已被弃用。要为镜像设置作者元数据,请使用 `org.opencontainers.image.authors` [OCI 标签](https://github.com/opencontainers/image-spec/blob/main/annotations.md#pre-defined-annotation-keys)。

## 示例

❌ 错误: 不要使用 `MAINTAINER` 指令

```dockerfile
MAINTAINER moby@example.com
```

✅ 正确: 使用 `org.opencontainers.image.authors` 标签指定作者

```dockerfile
LABEL org.opencontainers.image.authors="moby@example.com"
```
