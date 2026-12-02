---
title: docker image inspect
description: 显示一个或多个镜像的详细信息
---

# docker image inspect

**描述：** 显示一个或多个镜像的详细信息

**用法：** `docker image inspect [OPTIONS] IMAGE [IMAGE...]`

## 描述

显示一个或多个镜像的详细信息

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `-f`, `--format` |  | 使用自定义模板格式化输出：<br>'json':             以 JSON 格式打印<br>'TEMPLATE':         使用给定的 Go 模板打印输出。<br>有关使用模板格式化输出的更多信息，请参阅 https://docs.docker.com/go/formatting/ |
| `--platform` |  | API 1.49+ 检查多平台镜像的特定平台。<br>如果镜像或服务器不支持多平台，且平台不匹配，命令将报错。<br>'os[/arch[/variant]]': 明确的平台（例如 linux/amd64） |
