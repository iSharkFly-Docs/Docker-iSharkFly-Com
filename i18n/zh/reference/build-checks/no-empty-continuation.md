---
title: NoEmptyContinuation
description: 空的续行将在未来版本中变成错误
---

# NoEmptyContinuation

## 输出

```text
Empty continuation line found in: RUN apk add     gnupg     curl
```

## 描述

对空续行(`/`)的支持已被弃用,将在未来版本的 Dockerfile 语法中生成错误。

空续行是换行转义符后的空行:

```dockerfile
FROM alpine
RUN apk add \

    gnupg \

    curl
```

对此类空行的支持已被弃用,未来的 BuildKit 版本将完全删除对此语法的支持,导致构建失败。为避免将来出错,请删除空行或添加注释,因为带有注释的行不被视为空行。

## 示例

❌ 错误: `EXPOSE` 和 80 之间有空续行。

```dockerfile
FROM alpine
EXPOSE \

80
```

✅ 正确: 注释不算作空行。

```dockerfile
FROM alpine
EXPOSE \
# Port
80
```
