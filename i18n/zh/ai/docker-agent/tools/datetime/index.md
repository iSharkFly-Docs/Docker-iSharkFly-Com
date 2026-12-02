---
title: 日期和时间工具
description: 以模型选择的格式获取当前日期、时间或日期时间。
---

# 日期和时间工具

_以模型选择的格式获取当前日期、时间或日期时间。_

## 概述

`datetime` 工具集暴露一个只读工具 `get_datetime`。它在每次调用时
读取当前时钟并仅返回格式化的字符串。不需要 shell 或
外部服务。它可在原生和浏览器构建中工作。

## 配置

```yaml
agents:
  root:
    model: openai/gpt-5-mini
    instruction: 使用 get_datetime 获取当前日期或时间。
    toolsets:
      - type: datetime
```

不需要工具集特定的配置。模型在每次工具调用中选择格式和
可选的时区。

## 工具参数

| 参数 | 必需 | 描述 |
| --- | --- | --- |
| `format` | 是 | 基于参考时间 `Mon Jan 2 15:04:05 MST 2006` 的 Go 时间布局。 |
| `timezone` | 否 | IANA 时区，如 `Europe/Paris`、`America/New_York` 或 `UTC`。默认为主机的本地时区；`Local` 也选择它。 |

选择仅包含所需部分的布局：

| 期望输出 | `format` | 示例结果 |
| --- | --- | --- |
| 日期 | `2006-01-02` | `2026-10-07` |
| 时间 | `15:04:05` | `23:04:05` |
| 12 小时制时间 | `3:04 PM` | `11:04 PM` |
| RFC3339 日期时间 | `2006-01-02T15:04:05Z07:00` | `2026-10-07T23:04:05Z` |
| 长日期 | `Monday, January 2, 2006` | `Wednesday, October 7, 2026` |

例如：

```json
{"format":"2006-01-02T15:04:05Z07:00","timezone":"UTC"}
```

结果是纯文本，例如 `2026-10-07T23:04:05Z`，没有标签或
JSON 包装。

使用 Go 布局，而不是 `strftime` 指令（`%Y-%m-%d`）或像
`YYYY-MM-DD` 这样的令牌。布局中的文字文本会被保留。请参阅
[Go 时间布局文档](https://pkg.go.dev/time#Layout) 获取更多格式。
空的或仅含空白的格式和未知的时区返回工具错误。

该工具没有副作用并带有 `ReadOnlyHint`。批准仍然取决于
会话的[安全模式和权限规则](/ai/docker-agent/configuration/permissions/)。

请参阅[示例配置](https://github.com/docker/docker-agent/blob/main/examples/datetime.yaml)。
