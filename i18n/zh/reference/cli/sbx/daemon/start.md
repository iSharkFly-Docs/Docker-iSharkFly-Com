---
title: sbx daemon start
description: 启动 sandboxd 守护进程
---

# sbx daemon start

**描述：** 启动 sandboxd 守护进程

**用法：** `sbx daemon start [flags]`

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `-d`, `--detach` |  | 在后台运行守护进程 |
| `--policy` |  | 初始化全局网络策略："allow-all"、"balanced" 或 "deny-all" |

## 全局选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--cloud` |  | 调度到 Docker Cloud Sandboxes API 而非本地 sandboxd（越来越多的命令支持此选项 - 运行 'sbx --cloud --help' 查看当前列表） |
| `-D`, `--debug` |  | 启用调试日志 |
| `--no-input` |  | 从不提示；需要回答的命令将失败并显示要运行的命令 |

## 示例

```console
sbx daemon start

# 在后台运行
sbx daemon start --detach
```
