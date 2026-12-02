---
title: sbx policy check
description: 检查策略是否允许访问请求
---

# sbx policy check

**描述：** 检查策略是否允许访问请求

**用法：** `sbx policy check COMMAND`

## 描述

检查当前沙箱策略是否会授权访问请求。

检查是只读的，评估沙箱网络强制执行使用的相同守护进程端策略授权器。

## 命令

| 命令 | 描述 |
|---------|-------------|
| [`sbx policy check http`](/reference/cli/sbx/policy/check/http) | 检查对 URL 的 HTTP 访问 |
| [`sbx policy check network`](/reference/cli/sbx/policy/check/network) | 检查对主机的网络访问 |

## 全局选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--cloud` |  | 调度到 Docker Cloud Sandboxes API 而非本地 sandboxd（越来越多的命令支持此选项 - 运行 'sbx --cloud --help' 查看当前列表） |
| `-D`, `--debug` |  | 启用调试日志 |
| `--no-input` |  | 从不提示；需要回答的命令将失败并显示要运行的命令 |
