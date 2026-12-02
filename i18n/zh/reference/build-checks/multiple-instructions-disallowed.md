---
title: MultipleInstructionsDisallowed
description: 同一阶段中不应使用多个相同类型的指令
---

# MultipleInstructionsDisallowed

## 输出

```text
Multiple CMD instructions should not be used in the same stage because only the last one will be used
```

## 描述

如果您的 Dockerfile 中有多个 `CMD`、`HEALTHCHECK` 或 `ENTRYPOINT` 指令,只有最后一个会被使用。一个镜像只能有一个 `CMD`、`HEALTHCHECK` 和 `ENTRYPOINT`。

## 示例

❌ 错误: 重复的指令。

```dockerfile
FROM alpine
ENTRYPOINT ["echo", "Hello, Norway!"]
ENTRYPOINT ["echo", "Hello, Sweden!"]
# Only "Hello, Sweden!" will be printed
```

✅ 正确: 只有一个 `ENTRYPOINT` 指令。

```dockerfile
FROM alpine
ENTRYPOINT ["echo", "Hello, Norway!\nHello, Sweden!"]
```

您可以同时拥有一个常规的顶级 `CMD` 和一个用于 `HEALTHCHECK` 指令的单独 `CMD`。

✅ 正确: 只有一个顶级 `CMD` 指令。

```dockerfile
FROM python:alpine
RUN apk add curl
HEALTHCHECK --interval=1s --timeout=3s \
  CMD ["curl", "-f", "http://localhost:8080"]
CMD ["python", "-m", "http.server", "8080"]
```
