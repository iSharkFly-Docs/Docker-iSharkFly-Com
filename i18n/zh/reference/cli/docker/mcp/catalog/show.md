---
title: # docker mcp catalog show

**说明**：显示目录的详细信息

**用法**：`docker mcp catalog show CATALOG`

**别名**：`docker mcp catalog show`、`docker mcp catalog inspect`

## 描述

显示目录的详细信息
description: 显示目录
---

# docker mcp catalog show

**描述：** 显示目录

**用法：** `docker mcp catalog show <oci-reference> [--pull <pull-option>]`

## 描述

显示目录

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--format` | `human` | 支持的格式：json、yaml、human。 |
| `--no-tools` |  | 从输出中排除工具（已弃用，请改用 --yq） |
| `--pull` | `never` | 支持的值：missing、never、always、initial、exists 或持续时间（例如 '1h'、'1d'）。持续时间表示自上次更新以来的时间。 |
| `--yq` |  | 应用于输出的 YQ 表达式 |