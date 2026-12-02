---
title: docker mcp secret set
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