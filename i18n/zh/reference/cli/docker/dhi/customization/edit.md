---
title: docker dhi customization edit
description: 从 YAML 文件编辑现有的自定义
---

# docker dhi customization edit

**描述：** 从 YAML 文件编辑现有的自定义

**用法：** `docker dhi customization edit <file>`

**别名：** `docker dhi customization update`

## 描述

使用 YAML 文件作为输入编辑现有的 Docker Hardened Images 自定义。该文件应包含完整的自定义结构，并带有 'id' 字段以标识要更新的自定义。自定义的名称无法更改：文件中与现有名称不同的任何 'name' 都将被忽略。


## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--json` |  | 以 JSON 格式输出 |
