---
title: docker compose volumes
description: 列出卷
---

# docker compose volumes

**描述：** 列出卷

**用法：** `docker compose volumes [OPTIONS] [SERVICE...]`

## 描述

列出卷

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--format` | `table` | 使用自定义模板格式化输出：<br>'table'：以表格格式打印输出，带列标题（默认）<br>'table TEMPLATE'：使用给定的 Go 模板以表格格式打印输出<br>'json'：以 JSON 格式打印<br>'TEMPLATE'：使用给定的 Go 模板打印输出。<br>有关使用模板格式化输出的更多信息，请参阅 https://docs.docker.com/go/formatting/ |
| `-q`, `--quiet` |  | 只显示卷名称 |
