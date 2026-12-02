---
title: # docker mcp profile show

**显示 MCP 配置文件的详细信息**

## 用法

```
docker mcp profile show [OPTIONS] PROFILE
```

## 描述

显示指定 MCP 配置文件的详细信息，包括其配置和状态。

## 选项

| 选项 | 默认值 | 描述 |
|------|--------|------|
| `--format` | | 使用自定义模板格式化输出：<br>'json': 以 JSON 格式打印<br>'TEMPLATE': 使用给定的 Go 模板打印输出 |
description: 显示配置文件
---

# docker mcp profile show

**描述：** 显示配置文件

**用法：** `docker mcp profile show <profile-id>`

## 描述

显示配置文件

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--clients` |  | 在输出中包含客户端信息 |
| `--format` | `human` | 支持的格式：json、yaml、human。 |
| `--yq` |  | 应用于输出的 YQ 表达式 |