---
title: docker context export
description: "将上下文导出到 tar 归档文件或 STDOUT 的 tar 流"
---

# docker context export

**描述：** 将上下文导出到 tar 归档文件或 STDOUT 的 tar 流

**用法：** `docker context export [OPTIONS] CONTEXT [FILE|-]`

## 描述

将上下文导出到文件，然后可以使用 `docker context import` 导入。

默认输出文件名为 `<CONTEXT>.dockercontext`。要导出到 `STDOUT`，请使用 `-` 作为文件名，例如：

```console
$ docker context export my-context -
```
