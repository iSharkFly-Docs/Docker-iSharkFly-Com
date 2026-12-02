---
title: docker manifest annotate
description: 向本地镜像清单添加其他信息
---

# docker manifest annotate

**描述：** 向本地镜像清单添加其他信息

**用法：** `docker manifest annotate [OPTIONS] MANIFEST_LIST MANIFEST`

> [!NOTE]
> **实验性**
>
> 此命令是实验性的。实验性功能旨在用于测试和反馈，因为它们的功能或设计可能在版本之间发生变化而不发出警告，或者可能在未来版本中完全删除。

## 描述

向本地镜像清单添加其他信息

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--arch` |  | 设置架构 |
| `--os` |  | 设置操作系统 |
| `--os-features` |  | 设置操作系统特性 |
| `--os-version` |  | 设置操作系统版本 |
| `--variant` |  | 设置架构变体 |
