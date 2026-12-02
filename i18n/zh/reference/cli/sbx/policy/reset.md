---
title: sbx policy reset
description: 将策略重置为默认值
---

# sbx policy reset

**描述：** 将策略重置为默认值

**用法：** `sbx policy reset [flags]`

## 描述

移除所有自定义策略并重启守护进程以恢复默认值。

这会删除本地策略存储并立即重启守护进程。然后会提示您选择全局网络策略；没有交互式终端时，在重置后通过选择如下所示的预设来初始化它。

如果沙箱当前正在运行，它们将在守护进程关闭时停止。除非使用 --force，否则会提示确认。

使用 --cloud：
移除您账户的自定义云网络策略而不重启本地守护进程。确认重置或传递 --force。然后命令显示云默认策略。

如果您账户的网络策略在 Docker 治理中，reset 将该策略设置为允许所有主机。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `-f`, `--force` |  | 跳过确认提示 |

## 全局选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--cloud` |  | 调度到 Docker Cloud Sandboxes API 而非本地 sandboxd（越来越多的命令支持此选项 - 运行 'sbx --cloud --help' 查看当前列表） |
| `-D`, `--debug` |  | 启用调试日志 |
| `--no-input` |  | 从不提示；需要回答的命令将失败并显示要运行的命令 |

## 示例

```console
# 重置策略 — 如果沙箱正在运行则提示
sbx policy reset

# 不确认直接重置策略
sbx policy reset --force

# 在脚本中重置并初始化；使用 balanced、allow-all 或 deny-all
sbx --no-input policy reset --force && sbx policy init balanced

sbx --cloud policy reset
sbx --cloud policy reset --force
```
