---
title: sbx template prune
description: 移除未使用的模板镜像
---

# sbx template prune

**描述：** 移除未使用的模板镜像

**用法：** `sbx template prune [flags]`

## 描述

从本地镜像存储中移除未使用的仅摘要和未标记镜像。

正在运行或已停止的沙箱、进行中的操作或保留的镜像依赖项引用的镜像受到保护。这不会移除沙箱。使用 --all 也移除未使用的带标签镜像，包括保存的模板。

使用 --filter until=TIMESTAMP 仅移除在时间戳或从现在起的持续时间之前创建的镜像引用。使用 --dry-run 预览选择。确认后更改或成为引用的镜像将被跳过。空间回收可能因共享层或运行时租约而延迟。

仅限本地：不支持云模板清理。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `-a`, `--all` |  | 也移除未使用的带标签镜像，包括保存的模板 |
| `--dry-run` |  | 列出将被移除的镜像而不移除它们 |
| `--filter` |  | 过滤候选项（支持：until=TIMESTAMP — 在 TIMESTAMP 之前创建） |
| `-f`, `--force` |  | 跳过确认提示 |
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
# 预览未使用的仅摘要和未标记镜像
sbx template prune --dry-run

# 移除超过一周的所有未使用镜像
sbx template prune --all --filter until=168h

# 不确认直接移除未使用镜像
sbx template prune --all --force

# 以 JSON 输出预览
sbx template prune --all --dry-run --format json
```
