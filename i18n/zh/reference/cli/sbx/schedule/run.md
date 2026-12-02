---
title: sbx schedule run
description: 立即开始计划的一次运行
---

# sbx schedule run

**描述：** 立即开始计划的一次运行

**用法：** `sbx schedule run SCHEDULE_ID [flags]`

## 描述

立即开始计划的一次运行，不受其 cron 周期限制。计划定义不变。


## 全局选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--cloud` |  | 调度到 Docker Cloud Sandboxes API 而非本地 sandboxd（越来越多的命令支持此选项 - 运行 'sbx --cloud --help' 查看当前列表） |
| `-D`, `--debug` |  | 启用调试日志 |
| `--no-input` |  | 从不提示；需要回答的命令将失败并显示要运行的命令 |

## 示例

```console
sbx --cloud schedule run SCHEDULE_ID
```
