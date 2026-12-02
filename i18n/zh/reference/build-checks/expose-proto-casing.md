---
title: ExposeProtoCasing
description: EXPOSE 指令中的协议应使用小写
---

# ExposeProtoCasing

## 输出

```text
Defined protocol '80/TcP' in EXPOSE instruction should be lowercase
```

## 描述

[`EXPOSE`](/reference/dockerfile#expose) 指令中的协议名称应使用小写以保持一致性和可读性。此规则检查不是小写的协议并报告它们。

## 示例

❌ 错误: 协议不是小写的。

```dockerfile
FROM alpine
EXPOSE 80/TcP
```

✅ 正确: 协议是小写的。

```dockerfile
FROM alpine
EXPOSE 80/tcp
```
