---
title: docker context update
description: "更新上下文"
---

# docker context update

**描述：** 更新上下文

**用法：** `docker context update [OPTIONS] CONTEXT`

## 描述

更新现有的 `context`。
请参阅 [context create](/reference/cli/docker/context/create)。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--description` |  | 上下文的描述 |
| `--docker` |  | 设置 docker 端点 |

## 示例

### 更新现有上下文

```console
$ docker context update \
    --description "some description" \
    --docker "host=tcp://myserver:2376,ca=~/ca-file,cert=~/cert-file,key=~/key-file" \
    my-context
```
