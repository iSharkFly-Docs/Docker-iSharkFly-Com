---
title: sbx kit pack
description: 将目录打包为工具包制品
---

# sbx kit pack

**描述：** 将目录打包为工具包制品

**用法：** `sbx kit pack DIRECTORY [flags]`

> [!NOTE]
> **实验性**
>
> 此命令是实验性的。实验性功能旨在用于测试和反馈，因为其功能或设计可能会在版本之间更改而不另行通知，或者在未来版本中完全移除。

## 描述

验证并将工具包制品目录打包为 ZIP 文件。

目录必须包含有效的 spec.yaml 和可选的 files/ 目录。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `-o`, `--output` |  | 输出文件路径；必须以 .zip 结尾（默认：&lt;name>.zip） |

## 全局选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--cloud` |  | 调度到 Docker Cloud Sandboxes API 而非本地 sandboxd（越来越多的命令支持此选项 - 运行 'sbx --cloud --help' 查看当前列表） |
| `-D`, `--debug` |  | 启用调试日志 |
| `--no-input` |  | 从不提示；需要回答的命令将失败并显示要运行的命令 |

## 示例

```console
sbx kit pack ./my-kit

# 选择归档名称
sbx kit pack ./my-kit --output dist/my-kit.zip
```
