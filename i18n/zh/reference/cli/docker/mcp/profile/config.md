---
title: docker mcp profile config
description: 更新配置文件的配置
---

# docker mcp profile config

**描述：** 更新配置文件的配置

**用法：** `docker mcp profile config <profile-id> [--set <config-arg1> <config-arg2> ...] [--get <config-key1> <config-key2> ...] [--del <config-arg1> <config-arg2> ...]`

## 描述

更新配置文件的配置

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--del` |  | 删除配置值：&lt;key>（可多次指定） |
| `--format` | `human` | 支持的格式：json、yaml、human。 |
| `--get` |  | 获取配置值：&lt;key>（可多次指定） |
| `--get-all` |  | 获取所有配置值 |
| `--set` |  | 设置配置值：&lt;key>=&lt;value>（可重复）。值可以是 JSON 格式以设置类型化的值（数组、数字、布尔值、对象）。 |