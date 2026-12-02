---
title: docker compose stats
description: 显示容器资源使用统计信息的实时流
---

# docker compose stats

**描述：** 显示容器资源使用统计信息的实时流

**用法：** `docker compose stats [OPTIONS] [SERVICE]`

## 描述

显示容器资源使用统计信息的实时流

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--aggregate` |  | 每个项目显示一行，汇总其容器的资源使用情况（仅 'table' 和 'json' 格式） |
| `-a`, `--all` |  | 显示所有容器（默认只显示运行中的） |
| `--all-projects` |  | 显示所有项目的容器而不是当前项目的容器，以及它们的项目（仅 'table' 和 'json' 格式） |
| `--format` |  | 使用自定义模板格式化输出：<br>'table'：以表格格式打印输出，带列标题（默认）<br>'table TEMPLATE'：使用给定的 Go 模板以表格格式打印输出<br>'json'：以 JSON 格式打印<br>'TEMPLATE'：使用给定的 Go 模板打印输出。<br>有关使用模板格式化输出的更多信息，请参阅 https://docs.docker.com/engine/cli/formatting/ |
| `--no-stream` |  | 禁用流式统计，仅拉取第一个结果 |
| `--no-trunc` |  | 不截断输出 |
