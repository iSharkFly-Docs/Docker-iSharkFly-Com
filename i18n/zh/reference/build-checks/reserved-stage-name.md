---
title: ReservedStageName
description: 保留字不应用作阶段名称
---

# ReservedStageName

## 输出

```text
'scratch' is reserved and should not be used as a stage name
```

## 描述

保留字不应用作多阶段构建中的阶段名称。
保留字包括:

- `context`
- `scratch`

## 示例

❌ 错误: `scratch` 和 `context` 是保留名称。

```dockerfile
FROM alpine AS scratch
FROM alpine AS context
```

✅ 正确: 阶段名称 `builder` 不是保留字。

```dockerfile
FROM alpine AS builder
```
