---
title: docker network inspect
description: 显示一个或多个网络的详细信息
---

# docker network inspect

**描述：** 显示一个或多个网络的详细信息

**用法：** `docker network inspect [OPTIONS] NETWORK [NETWORK...]`

## 描述

返回一个或多个网络的信息。默认情况下，此命令以 JSON 对象格式渲染所有结果。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `-f`, `--format` |  | 使用自定义模板格式化输出：<br>'json'：以 JSON 格式打印<br>'TEMPLATE'：使用给定的 Go 模板打印输出。<br>有关使用模板格式化输出的更多信息，请参阅 https://docs.docker.com/go/formatting/ |
| `-v`, `--verbose` |  | 用于诊断的详细输出 |
