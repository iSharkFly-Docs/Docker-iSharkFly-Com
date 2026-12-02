---
title: sbx template inspect
description: 显示模板详情
---

# sbx template inspect

**描述：** 显示模板详情

**用法：** `sbx template inspect NAME|ID [flags]`

## 描述

显示单个模板的完整元数据。

NAME|ID 可以是模板名称（通过服务器的 ?name= 过滤器解析为其 ID）或模板 ID（tmpl_*）。

v1 仅限云：需要 --cloud。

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
sbx --cloud template inspect my-template
sbx --cloud template inspect tmpl_abc123

# 以 JSON 格式输出
sbx --cloud template inspect my-template --json
```
