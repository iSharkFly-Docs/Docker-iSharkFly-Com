---
title: # docker mcp catalog create

**描述**

创建目录

**用法**

```
docker mcp catalog create [OPTIONS] CATALOG
```

**选项**

| 选项 | 默认值 | 描述 |
|------|--------|------|
| `--description` | | 目录描述 |
description: 从配置文件、旧版目录或社区注册表创建新目录
---

# docker mcp catalog create

**描述：** 从配置文件、旧版目录或社区注册表创建新目录


**用法：** `docker mcp catalog create <oci-reference> [--server <ref1> --server <ref2> ...] [--from-profile <profile-id>] [--from-legacy-catalog <url>] [--from-community-registry <hostname>] [--title <title>]`

## 描述

从配置文件、旧版目录或社区注册表创建新目录


## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--from-community-registry` |  | 用于获取服务器的社区注册表主机名（例如 registry.modelcontextprotocol.io） |
| `--from-legacy-catalog` |  | 用于创建目录的旧版目录 URL |
| `--from-profile` |  | 用于创建目录的配置文件 ID |
| `--server` |  | 要包含的服务器，使用 URI 指定：https://（MCP 注册表引用）或 docker://（Docker 镜像引用）或 catalog://（目录引用）或 file://（本地文件路径）。可以多次指定。 |
| `--title` |  | 目录的标题 |