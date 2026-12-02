---
title: FromAsCasing
description: "'as' 关键字应与 'from' 关键字的大小写匹配"
---

# FromAsCasing

## 输出

```text
'as' and 'FROM' keywords' casing do not match
```

## 描述

虽然 Dockerfile 关键字可以是大写或小写,但不建议混合大小写风格以保持可读性。此规则报告在带有声明阶段名称的 `AS` 关键字的 `FROM` 指令中发生混合大小写风格的违规情况。

## 示例

❌ 错误: `FROM` 是大写的,`AS` 是小写的。

```dockerfile
FROM debian:latest as builder
```

✅ 正确: `FROM` 和 `AS` 都是大写的

```dockerfile
FROM debian:latest AS deb-builder
```

✅ 正确: `FROM` 和 `AS` 都是小写的。

```dockerfile
from debian:latest as deb-builder
```

## 相关错误

- [`FileConsistentCommandCasing`](/reference/build-checks/consistent-instruction-casing)
