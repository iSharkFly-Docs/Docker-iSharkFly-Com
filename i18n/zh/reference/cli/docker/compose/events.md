---
title: docker compose events
description: 从容器接收实时事件
---

# docker compose events

**描述：** 从容器接收实时事件

**用法：** `docker compose events [OPTIONS] [SERVICE...]`

## 描述

流式传输项目中每个容器的容器事件。

使用 `--json` 标志，每行打印一个 json 对象，格式如下：

```json
{
    "time": "2015-11-20T18:01:03.615550",
    "type": "container",
    "action": "create",
    "id": "213cf7...5fc39a",
    "service": "web",
    "attributes": {
      "name": "application_web_1",
      "image": "alpine:edge"
    }
}
```

可以使用此命令接收的事件可以在[这里](/reference/cli/docker/system/events#object-types)查看。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--json` |  | 将事件作为 json 对象流输出 |
| `--since` |  | 显示自时间戳以来创建的所有事件 |
| `--until` |  | 流式传输事件直到此时间戳 |
