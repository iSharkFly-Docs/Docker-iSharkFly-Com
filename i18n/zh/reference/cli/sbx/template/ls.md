---
title: sbx template ls
description: 列出模板镜像
---

# sbx template ls

**描述：** 列出模板镜像

**用法：** `sbx template ls [flags]`

## 描述

列出沙箱运行时镜像存储中带标签的模板镜像。

使用 --cloud：
列出云沙箱模板。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `-a`, `--all` |  | 包含仅摘要和未标记的镜像 |
| `--digests` |  | 显示镜像摘要 |
| `--format` |  | 输出格式：table、json 或 yaml |
| `--json` |  | 以 JSON 格式输出 |
| `--no-trunc` |  | 显示完整镜像 ID |
| `-q`, `--quiet` |  | 仅显示模板名称 |

## 全局选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--cloud` |  | 调度到 Docker Cloud Sandboxes API 而非本地 sandboxd（越来越多的命令支持此选项 - 运行 'sbx --cloud --help' 查看当前列表） |
| `-D`, `--debug` |  | 启用调试日志 |
| `--no-input` |  | 从不提示；需要回答的命令将失败并显示要运行的命令 |

## 示例

```console
# 列出带标签的模板镜像
sbx template ls

# 包含仅摘要和未标记的镜像及其摘要和完整 ID
sbx template ls --all --digests --no-trunc

# 以 JSON 格式输出
sbx template ls --json

# 云：列出模板
sbx --cloud template ls

# 云：以 JSON 格式输出
sbx --cloud template ls --json
```
