---
title: RedundantTargetPlatform
description: 在 FROM 中将平台设置为预定义的 $TARGETPLATFORM 是多余的,因为这是默认行为
---

# RedundantTargetPlatform

## 输出

```text
Setting platform to predefined $TARGETPLATFORM in FROM is redundant as this is the default behavior
```

## 描述

可以为基础镜像使用自定义平台。默认平台与目标输出相同,因此将平台设置为 `$TARGETPLATFORM` 是多余和不必要的。

## 示例

❌ 错误: 此 `--platform` 的用法是多余的,因为 `$TARGETPLATFORM` 是默认值。

```dockerfile
FROM --platform=$TARGETPLATFORM alpine AS builder
RUN apk add --no-cache git
```

✅ 正确: 省略 `--platform` 参数。

```dockerfile
FROM alpine AS builder
RUN apk add --no-cache git
```
