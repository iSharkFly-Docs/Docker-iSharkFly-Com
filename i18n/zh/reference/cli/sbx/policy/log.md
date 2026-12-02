---
title: sbx policy log
description: 显示沙箱策略日志
---

# sbx policy log

**描述：** 显示沙箱策略日志

**用法：** `sbx policy log [SANDBOX] [flags]`

## 描述

显示所有沙箱的策略日志，或按特定沙箱名称过滤。

显示代理允许或阻止的主机，以及匹配的规则、代理类型和请求计数。用于调试连接问题或审计网络活动。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--format` |  | 输出格式：table、json 或 yaml |
| `--json` |  | 以 JSON 格式输出 |
| `--limit` | `0` | 每个类别（允许和阻止）中显示的最大条目数；0 显示全部 |
| `--type` | `all` | 按类型过滤日志："all" 或 "network"（默认："all"） |

## 全局选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--cloud` |  | 调度到 Docker Cloud Sandboxes API 而非本地 sandboxd（越来越多的命令支持此选项 - 运行 'sbx --cloud --help' 查看当前列表） |
| `-D`, `--debug` |  | 启用调试日志 |
| `--no-input` |  | 从不提示；需要回答的命令将失败并显示要运行的命令 |

## 示例

```console
# 显示所有策略日志
sbx policy log

# 显示特定沙箱的日志
sbx policy log my-sandbox

# 以 JSON 格式输出
sbx policy log --json

# 显示最多 20 个允许和 20 个阻止条目
sbx policy log --limit 20
```
