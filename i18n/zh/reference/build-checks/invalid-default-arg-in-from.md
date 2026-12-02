---
title: InvalidDefaultArgInFrom
description: 全局 ARG 的默认值导致空的或无效的基础镜像名称
---

# InvalidDefaultArgInFrom

## 输出

```text
Using the global ARGs with default values should produce a valid build.
```

## 描述

在镜像引用中使用的 `ARG` 在不使用构建参数时应该是有效的。镜像构建不应该需要使用 `--build-arg` 来生成有效的构建。

## 示例

❌ 错误: 不要依赖于设置 ARG 才能使镜像引用有效

```dockerfile
ARG TAG
FROM busybox:${TAG}
```

✅ 正确: 为 ARG 包含默认值

```dockerfile
ARG TAG=latest
FROM busybox:${TAG}
```

✅ 正确: 如果镜像在 ARG 为空时仍然有效,则 ARG 可以为空

```dockerfile
ARG VARIANT
FROM busybox:stable${VARIANT}
```

✅ 正确: 如果构建参数不存在则使用默认值

```dockerfile
ARG TAG
FROM alpine:${TAG:-3.14}
```
