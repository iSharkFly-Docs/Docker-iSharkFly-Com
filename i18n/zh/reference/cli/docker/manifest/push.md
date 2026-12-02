---
title: docker manifest push
description: 将清单列表推送到仓库
---

# docker manifest push

**描述：** 将清单列表推送到仓库

**用法：** `docker manifest push [OPTIONS] MANIFEST_LIST`

> [!NOTE]
> **实验性**
>
> 此命令是实验性的。实验性功能旨在用于测试和反馈，因为它们的功能或设计可能在版本之间发生变化而不发出警告，或者可能在未来版本中完全删除。

## 描述

将清单列表推送到仓库

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--insecure` |  | 允许推送到不安全的仓库 |
| `-p`, `--purge` |  | 推送后删除本地清单列表 |
