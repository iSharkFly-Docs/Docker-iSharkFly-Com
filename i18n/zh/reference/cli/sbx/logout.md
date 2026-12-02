---
title: sbx logout
description: 停止运行本地沙箱并退出 Docker 登录
---

# sbx logout

**描述：** 停止运行本地沙箱并退出 Docker 登录

**用法：** `sbx logout [flags]`

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `-y`, `--yes` |  | 跳过确认提示 |

## 全局选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--cloud` |  | 调度到 Docker Cloud Sandboxes API 而非本地 sandboxd（越来越多的命令支持此选项 - 运行 'sbx --cloud --help' 查看当前列表） |
| `-D`, `--debug` |  | 启用调试日志 |
| `--no-input` |  | 从不提示；需要回答的命令将失败并显示要运行的命令 |

## 示例

```console
sbx logout

# 跳过确认提示
sbx logout --yes
```
