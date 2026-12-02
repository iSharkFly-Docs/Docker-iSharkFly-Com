---
title: sbx policy refresh
description: 强制立即刷新策略
---

# sbx policy refresh

**描述：** 强制立即刷新策略

**用法：** `sbx policy refresh [flags]`

## 描述

强制 sandboxd 立即获取和应用治理策略。

守护进程通常定期轮询策略更改。在更改组织策略设置（例如切换 AI 治理）后使用此命令，以便更改立即生效而无需等待下一次轮询。这也会使缓存的注册表凭据失效；它从不重启守护进程或停止运行的沙箱。

刷新的策略仅适用于新连接。沙箱在先前策略允许时打开的连接即使新策略拒绝它们也保持打开；重启沙箱以断开它们。

## 全局选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--cloud` |  | 调度到 Docker Cloud Sandboxes API 而非本地 sandboxd（越来越多的命令支持此选项 - 运行 'sbx --cloud --help' 查看当前列表） |
| `-D`, `--debug` |  | 启用调试日志 |
| `--no-input` |  | 从不提示；需要回答的命令将失败并显示要运行的命令 |

## 示例

```console
sbx policy refresh
```
