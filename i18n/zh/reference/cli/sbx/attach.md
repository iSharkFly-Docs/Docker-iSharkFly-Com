---
title: sbx attach
description: 连接到云沙箱，如果已停止则先启动
---

# sbx attach

**描述：** 连接到云沙箱，如果已停止则先启动

**用法：** `sbx attach SANDBOX [flags]`

## 描述

将交互式终端会话连接到云沙箱。

SANDBOX 是来自 "sbx --cloud ls" 的云沙箱 ID（sbx_*）或名称。

针对沙箱的代理进程打开一个 PTY 支持的 exec 会话。沙箱必须已经存在；已停止的沙箱会先启动。使用 `sbx --cloud run` 可以在一步中创建沙箱并连接。

仅支持 --cloud。有关云沙箱模型，请参阅 https://docs.docker.com/ai/sandboxes/。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--detach-keys` |  | 覆盖保持会话运行的分离手势（Docker 风格，例如 "ctrl-\"、"ctrl-x,ctrl-d"）。默认：Ctrl-\。当默认值与代理的键盘映射冲突时使用（仅限云）。 |

## 全局选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--cloud` |  | 调度到 Docker Cloud Sandboxes API 而非本地 sandboxd（越来越多的命令支持此选项 - 运行 'sbx --cloud --help' 查看当前列表） |
| `-D`, `--debug` |  | 启用调试日志 |
| `--no-input` |  | 从不提示；需要回答的命令将失败并显示要运行的命令 |

## 示例

```console
# 通过 ID 或名称连接到沙箱
sbx --cloud attach sbx_abc123
sbx --cloud attach claude/my-sandbox
```
