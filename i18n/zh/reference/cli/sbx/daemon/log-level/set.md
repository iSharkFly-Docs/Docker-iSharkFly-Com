---
title: sbx daemon log-level set
description: "设置类别的日志级别（目标：proxy、general 或 all）"
---

# sbx daemon log-level set

**描述：** 设置类别的日志级别（目标：proxy、general 或 all）

**用法：** `sbx daemon log-level set TARGET LEVEL [flags]`

## 全局选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--cloud` |  | 调度到 Docker Cloud Sandboxes API 而非本地 sandboxd（越来越多的命令支持此选项 - 运行 'sbx --cloud --help' 查看当前列表） |
| `-D`, `--debug` |  | 启用调试日志 |
| `--no-input` |  | 从不提示；需要回答的命令将失败并显示要运行的命令 |

## 示例

```console
sbx daemon log-level set proxy debug

# 一次性设置所有类别
sbx daemon log-level set all info
```
