---
title: sbx policy inspect
description: 显示策略或规则详情
---

# sbx policy inspect

**描述：** 显示策略或规则详情

**用法：** `sbx policy inspect POLICY|RULE [flags]`

## 描述

检查所选策略或规则的完整详情。

选择器可以是策略 ID、策略名称、规则 ID 或规则名称。选择策略会列出每个资源及其决策、规则和状态，以及显示每个规则的 RULE_ID、是否可编辑以及精确的移除命令或其为只读的原因的规则表。选择规则仅显示该规则及相同的可编辑性详情。RULE_ID 是 "sbx policy rm network --id" 接受的标识符（仅限本地规则）。使用 "sbx policy ls" 查找策略名称，使用 "sbx policy ls --wide" 查找规则 ID 和资源值。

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
# 按名称检查策略
sbx policy inspect "Developer access"

# 按 ID 检查规则
sbx policy inspect 2d3c1f0e-4a73-4e05-bc9d-f2f9a4b50d67

# 用于脚本的机器可读输出
sbx policy inspect "Developer access" --json
```
