---
title: ConsistentInstructionCasing
description: Dockerfile 中的所有命令应使用相同的大小写(全部大写或全部小写)
---

# ConsistentInstructionCasing

## 输出

```text
Command 'EntryPoint' should be consistently cased
```

## 描述

指令关键字应使用一致的大小写(全部小写或全部大写)。使用混合大小写,如 `PascalCase` 或 `snakeCase`,会导致可读性差。

## 示例

❌ 错误: 不要混合使用大写和小写。

```dockerfile
From alpine
Run echo hello > /greeting.txt
EntRYpOiNT ["cat", "/greeting.txt"]
```

✅ 正确: 全部大写。

```dockerfile
FROM alpine
RUN echo hello > /greeting.txt
ENTRYPOINT ["cat", "/greeting.txt"]
```

✅ 正确: 全部小写。

```dockerfile
from alpine
run echo hello > /greeting.txt
entrypoint ["cat", "/greeting.txt"]
```
