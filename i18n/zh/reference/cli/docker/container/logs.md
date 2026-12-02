---
title: docker container logs
description: "获取容器的日志"
---

# docker container logs

**描述：** 获取容器的日志

**用法：** `docker container logs [OPTIONS] CONTAINER`

**别名：** `docker logs`

## 描述

`docker logs` 命令批量获取执行时存在的日志。

有关选择和配置日志驱动程序的更多信息，请参阅[配置日志驱动程序](/engine/logging/configure)。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--details` |  | 显示提供给日志的额外详细信息 |
| `-f`, `--follow` |  | 跟踪日志输出 |
| `--since` |  | 显示自指定时间戳以来的日志（例如 `2013-01-02T13:23:37Z`）或相对时间（例如 `42m` 表示 42 分钟） |
| `-n`, `--tail` | `all` | 从日志末尾显示的行数 |
| `-t`, `--timestamps` |  | 显示时间戳 |
| `--until` |  | API 1.35+ 显示指定时间戳之前的日志（例如 `2013-01-02T13:23:37Z`）或相对时间（例如 `42m` 表示 42 分钟） |

## 示例

### 流式输出日志 (-f, --follow) {#follow}

`docker logs --follow` 命令将继续流式输出容器 `STDOUT` 和 `STDERR` 的新输出。

### 获取最后的日志 (-n, --tail) {#tail}

向 `--tail` 传递负数或非整数是无效的，在这种情况下，该值将被设置为 `all`。

### 获取带时间戳的日志 (-t, --timestamps) {#timestamps}

`docker logs --timestamps` 命令将为每个日志条目添加一个 [RFC3339Nano 时间戳](https://pkg.go.dev/time#RFC3339Nano)，例如 `2014-09-16T06:17:46.000000000Z`。为确保时间戳对齐，必要时会用零填充时间戳的纳秒部分。

### 获取带附加属性的日志 (--details) {#details}

`docker logs --details` 命令将添加额外的属性，例如创建容器时通过 `--log-opt` 提供的环境变量和标签。

### 获取自特定时间点以来生成的日志 (--since) {#since}

`--since` 选项仅显示给定日期之后生成的容器日志。您可以将日期指定为 RFC 3339 日期、UNIX 时间戳或 Go 持续时间字符串（例如 `1m30s`、`3h`）。除了 RFC3339 日期格式外，您还可以使用 RFC3339Nano、`2006-01-02T15:04:05`、`2006-01-02T15:04:05.999999999`、`2006-01-02T07:00` 和 `2006-01-02`。如果您在时间戳末尾未提供 `Z` 或 `+-00:00` 时区偏移量，将使用客户端上的本地时区。当提供 Unix 时间戳时，请输入秒数[.纳秒]，其中秒数是自 1970 年 1 月 1 日（午夜 UTC/GMT）以来经过的秒数，不计算闰秒（又称 Unix 纪元或 Unix 时间），可选的 .纳秒字段是不超过九位数的秒的小数部分。您可以将 `--since` 选项与 `--follow` 或 `--tail` 选项中的一个或两个结合使用。

### 获取特定时间点之前的日志 (--until) {#until}

要获取特定时间点之前的日志，请运行：

```console
$ docker run --name test -d busybox sh -c "while true; do $(echo date); sleep 1; done"
$ date
Tue 14 Nov 2017 16:40:00 CET
$ docker logs -f --until=2s test
Tue 14 Nov 2017 16:40:00 CET
Tue 14 Nov 2017 16:40:01 CET
Tue 14 Nov 2017 16:40:02 CET
```
