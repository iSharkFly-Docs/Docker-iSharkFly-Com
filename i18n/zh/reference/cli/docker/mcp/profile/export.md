---
title: # docker mcp profile export

**描述：** 导出配置文件

**用法：**

```
docker mcp profile export [OPTIONS] PROFILE
```

**选项：**

| 选项 | 默认值 | 描述 |
|------|--------|------|
| `-o, --output` | | 输出文件路径 |

**示例：**

导出名为 `my-profile` 的配置文件：

```console
$ docker mcp profile export my-profile -o my-profile.json
```
description: 导出配置文件到文件
---

# docker mcp profile export

**描述：** 将配置文件导出到文件

**用法：** `docker mcp profile export <profile-id> <output-file>`

## 描述

将配置文件导出到文件