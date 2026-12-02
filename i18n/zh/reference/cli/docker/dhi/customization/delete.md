---
title: docker dhi customization delete
description: 删除一个或多个自定义
---

# docker dhi customization delete

**描述：** 删除一个或多个自定义

**用法：** `docker dhi customization delete <id> [id...]`

## 描述

通过 ID 删除一个或多个 Docker Hardened Images 自定义。

可以将多个 ID 指定为位置参数。

示例：
  # 删除单个自定义
  docker dhi customization delete abc123

  # 删除多个自定义
  docker dhi customization delete abc123 def456 ghi789

  # 删除时不显示确认提示
  docker dhi customization delete abc123 def456 --force

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `-f`, `--force` |  | 跳过确认提示；如果任何 ID 不存在则中止 |
