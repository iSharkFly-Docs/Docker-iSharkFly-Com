---
title: docker service logs
description: 获取服务或任务的日志
---

# docker service logs

**描述:** 获取服务或任务的日志

**用法:** `docker service logs [OPTIONS] SERVICE|TASK`

**编排器:** Swarm

## 描述

`docker service logs` 命令批量检索执行时存在的日志。

> [!NOTE]
> 这是一个集群管理命令,必须在 swarm 管理节点上执行。要了解管理节点和工作节点,请参阅文档中的
> [Swarm 模式章节](/engine/swarm/)。

`docker service logs` 命令可以与服务的名称或 ID 或任务的 ID 一起使用。如果传递服务,它将显示该服务中所有容器的日志。如果传递任务,它将仅显示该特定任务的日志。

> [!NOTE]
> 此命令仅对使用 `json-file` 或 `journald` 日志驱动启动的服务有效。

有关选择和配置日志驱动的更多信息,请参阅[配置日志驱动](/engine/logging/configure)。

`docker service logs --follow` 命令将继续从服务的 `STDOUT` 和 `STDERR` 流式传输新输出。

向 `--tail` 传递负数或非整数无效,在这种情况下,该值设置为 `all`。

`docker service logs --timestamps` 命令将添加 [RFC3339Nano 时间戳](https://pkg.go.dev/time#RFC3339Nano),例如 `2014-09-16T06:17:46.000000000Z`,到每个日志条目。为确保时间戳对齐,时间戳的纳秒部分将在必要时用零填充。

`docker service logs --details` 命令将添加额外的属性,例如在创建服务时提供给 `--log-opt` 的环境变量和标签。

`--since` 选项仅显示在给定日期之后生成的服务日志。您可以将日期指定为 RFC 3339 日期、UNIX 时间戳或 Go 持续时间字符串(例如 `1m30s`、`3h`)。除了 RFC3339 日期格式之外,您还可以使用 RFC3339Nano、`2006-01-02T15:04:05`、`2006-01-02T15:04:05.999999999`、`2006-01-02T07:00` 和 `2006-01-02`。如果您没有在时间戳末尾提供 `Z` 或 `+-00:00` 时区偏移量,将使用客户端上的本地时区。在提供 Unix 时间戳时,输入 seconds[.nanoseconds],其中 seconds 是自 1970 年 1 月 1 日(UTC/GMT 午夜)以来经过的秒数,不计算闰秒(也称为 Unix 纪元或 Unix 时间),可选的 .nanoseconds 字段是不超过九位数的秒的分数。您可以将 `--since` 选项与 `--follow` 或 `--tail` 选项中的一个或两个结合使用。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--details` |  | API 1.30+ 显示提供给日志的额外详细信息 |
| `-f`, `--follow` |  | 跟随日志输出 |
| `--no-resolve` |  | 不要将 ID 映射到输出中的名称 |
| `--no-task-ids` |  | 输出中不包含任务 ID |
| `--no-trunc` |  | 不截断输出 |
| `--raw` |  | API 1.30+ 不整齐地格式化日志 |
| `--since` |  | 显示自时间戳以来的日志(例如 `2013-01-02T13:23:37Z`)或相对时间(例如 `42m` 表示 42 分钟) |
| `-n`, `--tail` | `all` | 从日志末尾显示的行数 |
| `-t`, `--timestamps` |  | 显示时间戳 |
