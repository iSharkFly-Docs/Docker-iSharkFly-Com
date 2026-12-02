---
title: # docker mcp secret

由于您只提供了标题 "docker mcp secret"，这是一个命令或章节标题，通常在技术文档中会保持命令本身不翻译。

如果这是完整的待翻译内容，那么翻译结果为：

# docker mcp secret

---

如果您有该章节下的完整文档内容需要翻译，请提供完整的文本内容，我将为您进行专业的翻译。
description: 在本地操作系统密钥链中管理密钥
---

# docker mcp secret

**描述：** 在本地操作系统密钥链中管理密钥

## 描述

在本地操作系统密钥链中管理密钥

## 示例

### 通过 STDIN 传递密钥

> echo my-secret-password > pwd.txt
> cat pwd.txt | docker mcp secret set POSTGRES_PASSWORD

## 子命令

| 命令 | 描述 |
|---------|-------------|
| [`docker mcp secret ls`](/reference/cli/docker/mcp/secret/ls) | 列出本地操作系统密钥链以及任何活动的密钥引擎提供程序中的所有密钥 |
| [`docker mcp secret rm`](/reference/cli/docker/mcp/secret/rm) | 从本地操作系统密钥链中删除密钥 |
| [`docker mcp secret set`](/reference/cli/docker/mcp/secret/set) | 在本地操作系统密钥链中设置密钥 |