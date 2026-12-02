---
title: sbx diagnose
description: 诊断 sbx 安装的常见问题
---

# sbx diagnose

**描述：** 诊断 sbx 安装的常见问题

**用法：** `sbx diagnose [flags]`

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--format` |  | 输出格式：table、json、yaml 或 github-issue |
| `--json` |  | 以 JSON 格式输出 |
| `--upload` |  | 保存包含可用本地诊断信息的包，即使使用 --cloud 也是如此，然后询问是否上传到 Docker 支持（仅限表格格式） |

## 全局选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--cloud` |  | 调度到 Docker Cloud Sandboxes API 而非本地 sandboxd（越来越多的命令支持此选项 - 运行 'sbx --cloud --help' 查看当前列表） |
| `-D`, `--debug` |  | 启用调试日志 |
| `--no-input` |  | 从不提示；需要回答的命令将失败并显示要运行的命令 |

## 示例

```console
sbx diagnose

# 以 JSON 格式打印报告
sbx diagnose --format json

# 将报告上传到 Docker 支持
sbx diagnose --upload
```
