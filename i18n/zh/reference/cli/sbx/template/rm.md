---
title: sbx template rm
description: 移除模板镜像
---

# sbx template rm

**描述：** 移除模板镜像

**用法：** `sbx template rm TAG|DIGEST|ID [flags]`

## 描述

从沙箱运行时镜像存储中移除模板镜像。

通过标签、仓库摘要（REPOSITORY@sha256:DIGEST）或镜像 ID（完整或前缀）标识镜像。使用 "sbx template ls --all --digests" 查看可用镜像及其摘要。

使用 --cloud：
通过名称或 tmpl_* ID 移除云沙箱模板。使用 "sbx --cloud template ls" 列出模板。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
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
# 通过标签移除
sbx template rm myimage:v1.0

# 通过镜像 ID（前缀）移除
sbx template rm abc123

# 通过仓库摘要移除
sbx template rm myimage@sha256:0123456789abcdef0123456789abcdef0123456789abcdef0123456789abcdef

# 云：通过名称移除
sbx --cloud template rm my-template

# 云：通过 tmpl_* id 移除
sbx --cloud template rm tmpl_abc123
```
