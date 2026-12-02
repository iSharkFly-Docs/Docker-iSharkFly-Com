---
title: StageNameCasing
description: 阶段名称应使用小写
---

# StageNameCasing

## 输出

```text
Stage name 'BuilderBase' should be lowercase
```

## 描述

为了帮助区分 Dockerfile 指令关键字和标识符,此规则强制多阶段 Dockerfile 中的阶段名称全部使用小写。

## 示例

❌ 错误: 在阶段名称中混合使用大写和小写字符。

```dockerfile
FROM alpine AS BuilderBase
```

✅ 正确: 阶段名称全部使用小写。

```dockerfile
FROM alpine AS builder-base
```
