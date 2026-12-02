---
title: # docker mcp secret set

**说明**：设置 MCP 密钥

**用法**：`docker mcp secret set SECRET_NAME SECRET_VALUE`

<!---MARKER_GEN_START-->
设置 MCP 密钥

### 选项

| 选项 | 默认值 | 说明 |
|:-----|:------|:-----|
| `-f`, `--file` |  | 从文件读取密钥 |


<!---MARKER_GEN_END-->
description: 在本地操作系统密钥链中设置密钥
---

# docker mcp secret set

**描述：** 在本地操作系统密钥链中设置密钥

**用法：** `docker mcp secret set key[=value]`

## 描述

在本地操作系统密钥链中设置密钥

## 示例

### 通过 STDIN 传递密钥

```console
echo my-secret-password > pwd.txt
cat pwd.txt | docker mcp secret set postgres_password
```