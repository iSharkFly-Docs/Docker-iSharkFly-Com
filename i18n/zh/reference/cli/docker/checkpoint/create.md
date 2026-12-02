---
title: docker checkpoint create
description: 从正在运行的容器创建检查点
---

# docker checkpoint create

**描述：** 从正在运行的容器创建检查点

**用法：** `docker checkpoint create [OPTIONS] CONTAINER CHECKPOINT`

> [!NOTE]
> **实验性功能**
>
> 此命令是实验性的。实验性功能旨在进行测试和反馈,因为它们的功能或设计可能在版本之间发生变化而不发出警告,或者可能在未来版本中完全删除。

## 描述

从正在运行的容器创建检查点

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--checkpoint-dir` |  | 使用自定义检查点存储目录 |
| `--leave-running` |  | 创建检查点后保持容器运行 |
