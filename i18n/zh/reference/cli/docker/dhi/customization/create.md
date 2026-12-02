---
title: docker dhi customization create
description: 从 YAML 文件创建新的自定义
---

# docker dhi customization create

**描述：** 从 YAML 文件创建新的自定义

**用法：** `docker dhi customization create <file>`

## 描述

使用 YAML 文件作为输入创建新的 Docker Hardened Images 自定义。
该文件应包含完整的自定义结构，不包含 'id' 字段。

镜像自定义要求在 'platforms' 下至少有一个平台。

标志可以覆盖 YAML 文件中的值（详情请参阅 --help）。
Shell 补全功能可用于 --destination 和 --tag-definition-id 标志。
运行 'docker dhi completion --help' 来设置 shell 补全功能。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `-d`, `--destination` |  | 覆盖目标仓库（例如 myorg/dhi-golang） |
| `--json` |  | 以 JSON 格式输出 |
| `-n`, `--name` |  | 覆盖 YAML 文件中的自定义名称 |
| `-t`, `--tag-definition-id` |  | 覆盖标签定义 ID（仅限单目标） |
