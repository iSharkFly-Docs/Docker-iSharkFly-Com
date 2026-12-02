---
title: docker desktop logs
description: "打印 Docker Desktop 的日志条目"
---

# docker desktop logs

**描述：** 打印 Docker Desktop 的日志条目

**用法：** `docker desktop logs [OPTIONS]`

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `-b`, `--boot` |  | 显示指定启动的日志。零表示当前启动，一表示倒数第二次启动，依此类推 |
| `-c`, `--color` |  | 启用彩色输出。优先级级别会被高亮显示。 |
| `-m`, `--color-mode` |  | 要使用的颜色模式。可以是 `default` 或 `priority` |
| `-D`, `--directory` |  | 指定要搜索日志条目的自定义目录 |
| `-p`, `--priority` | `-1` | 按日志优先级过滤输出。`-1` 是全部，`0` 是 info 或更高，`1` 过滤 warnings 或更高，`2` 过滤 errors。 |
| `-S`, `--since` |  | 开始显示指定日期和时间当天或之后的条目。使用 systemd.time(7) 格式。 |
| `-u`, `--unit` |  | 按一个或多个类别过滤（例如 `--unit=com.docker.backend.ipc`、`com.docker.backend.apiproxy`） |
| `-U`, `--until` |  | 开始显示指定日期和时间当天或之前的条目。使用 systemd.time(7) 格式。 |
