---
title: ExposeInvalidFormat
description: EXPOSE 指令中不应使用 IP 地址和主机端口映射。这将在未来版本中变成错误
---

# ExposeInvalidFormat

## 输出

```text
EXPOSE instruction should not define an IP address or host-port mapping, found '127.0.0.1:80:80'
```

## 描述

Dockerfile 中的 [`EXPOSE`](/reference/dockerfile#expose) 指令用于指示容器在运行时监听哪些端口。它不应包含 IP 地址或主机端口映射,因为这不是 `EXPOSE` 指令的预期用途。相反,它应该只指定端口号和可选的协议(TCP 或 UDP)。

> [!IMPORTANT]
> 这将在未来版本中变成错误。

## 示例

❌ 错误: 使用了 IP 地址和主机端口映射。

```dockerfile
FROM alpine
EXPOSE 127.0.0.1:80:80
```

✅ 正确: 只指定端口号。

```dockerfile
FROM alpine
EXPOSE 80
```

❌ 错误: 使用了主机端口映射。

```dockerfile
FROM alpine
EXPOSE 80:80
```

✅ 正确: 只指定端口号。

```dockerfile
FROM alpine
EXPOSE 80
```
