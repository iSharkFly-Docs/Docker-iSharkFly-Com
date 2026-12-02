---
title: sbx settings unset
description: 移除设置覆盖
---

# sbx settings unset

**描述：** 移除设置覆盖

**用法：** `sbx settings unset KEY [flags]`

## 描述

移除设置的用户覆盖。

管理员策略仍然有效。否则，设置从其环境变量、远程默认值或内置默认值进行评估。

## 全局选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--cloud` |  | 调度到 Docker Cloud Sandboxes API 而非本地 sandboxd（越来越多的命令支持此选项 - 运行 'sbx --cloud --help' 查看当前列表） |
| `-D`, `--debug` |  | 启用调试日志 |
| `--no-input` |  | 从不提示；需要回答的命令将失败并显示要运行的命令 |

## 示例

```console
# 移除设置的覆盖
sbx settings unset proxy.daemon
```
