---
title: DuplicateStageName
description: 阶段名称应该是唯一的
---

# DuplicateStageName

## 输出

```text
Duplicate stage name 'foo-base', stage names should be unique
```

## 描述

定义多个具有相同名称的阶段会导致错误,因为构建器无法唯一地解析阶段名称引用。

## 示例

❌ 错误: `builder` 被声明为阶段名称两次。

```dockerfile
FROM debian:latest AS builder
RUN apt-get update; apt-get install -y curl

FROM golang:latest AS builder
```

✅ 正确: 阶段具有唯一的名称。

```dockerfile
FROM debian:latest AS deb-builder
RUN apt-get update; apt-get install -y curl

FROM golang:latest AS go-builder
```
