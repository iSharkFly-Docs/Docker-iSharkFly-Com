---
title: sbx volume create
description: 创建新的持久卷
---

# sbx volume create

**描述：** 创建新的持久卷

**用法：** `sbx volume create NAME [flags]`

## 描述

创建新的持久卷。

卷名称在每个账户中必须唯一；尝试创建与已使用名称同名的卷会被拒绝。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--format` |  | 输出格式：table、json 或 yaml |
| `--json` |  | 以 JSON 格式输出 |

## 全局选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--cloud` |  | 调度到 Docker Cloud Sandboxes API 而非本地 sandboxd（越来越多的命令支持此选项 - 运行 'sbx --cloud --help' 查看当前列表） |
| `-D`, `--debug` |  | 启用调试日志 |
| `--no-input` |  | 从不提示；需要回答的命令将失败并显示要运行的命令 |

## 示例

```console
sbx --cloud volume create my-cache
```
