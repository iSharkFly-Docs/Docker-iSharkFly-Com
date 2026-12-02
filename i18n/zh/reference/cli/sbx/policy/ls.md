---
title: sbx policy ls
description: 列出沙箱策略
---

# sbx policy ls

**描述：** 列出沙箱策略

**用法：** `sbx policy ls [SANDBOX] [flags]`

## 描述

列出活动的沙箱策略。

没有 SANDBOX 时，命令显示每个策略的一行概览，包括其来源、适用范围和按资源类型的决策摘要。有 SANDBOX 时，它总结适用于该沙箱的活动规则。

使用 --wide 显示详细的规则级表格，包括单独的 POLICY、POLICY_ID、RULE 和 RULE_ID 列以及资源、状态和规则元数据。RULE_ID 是 "sbx policy rm network --id" 接受的标识符（仅限本地规则）。使用 --json 获取过滤的守护进程响应。

当远程治理活动时，默认隐藏非活动策略规则。使用 --include-inactive 显示非活动规则以进行故障排除。使用 "sbx policy inspect &lt;policy-or-rule>" 获取所选策略或规则的完整详情。

使用 --cloud：
列出云网络策略的默认模式、允许和拒绝模式以及 HTTP 规则。

没有 SANDBOX 时，显示账户策略。指定沙箱名称或 ID 以显示其策略。云规则没有规则 ID；使用 "sbx --cloud policy rm network" 加上 --resource 移除模式，为 HTTP 规则添加 --method、--path 和 --query。-q 仅打印允许和拒绝模式，不包括 HTTP 规则。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--created-via` |  | 按创建方式过滤策略："default"、"added"、"provisioned" 或 "approval" |
| `--decision` |  | 按决策过滤策略："allow" 或 "deny" |
| `--format` |  | 输出格式：table、json 或 yaml |
| `--include-inactive` |  | 显示被远程治理隐藏的非活动策略规则 |
| `--json` |  | 以 JSON 格式输出 |
| `--protocol` |  | 按协议过滤网络规则：tcp 或 udp |
| `-q`, `--quiet` |  | 仅显示规则 ID（使用 --cloud 时为网络模式） |
| `--source` |  | 按来源过滤策略："local"、"org" 或 "kit" |
| `--type` | `all` | 按类型过滤策略："all"、"network"、"http"、"filesystem"（默认 "all"） |
| `--wide` |  | 显示带规则 ID 和资源的详细规则级输出 |

## 全局选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--cloud` |  | 调度到 Docker Cloud Sandboxes API 而非本地 sandboxd（越来越多的命令支持此选项 - 运行 'sbx --cloud --help' 查看当前列表） |
| `-D`, `--debug` |  | 启用调试日志 |
| `--no-input` |  | 从不提示；需要回答的命令将失败并显示要运行的命令 |

## 示例

```console
# 列出所有策略
sbx policy ls

# 列出适用于一个沙箱的策略
sbx policy ls my-sandbox

# 显示带规则 ID 和资源的详细规则级行
sbx policy ls --wide

# 以 JSON 输出过滤的规则
sbx policy ls --json

# 仅列出规则 ID
sbx policy ls -q

# 仅列出网络策略
sbx policy ls --type network

# 列出拒绝访问的组织策略
sbx policy ls --source org --decision deny

# 列出从批准提示创建的持久规则
sbx policy ls --wide --created-via approval

# 包含被远程治理隐藏的非活动规则
sbx policy ls --include-inactive

# 显示账户策略
sbx --cloud policy ls

# 显示一个沙箱的策略
sbx --cloud policy ls my-sandbox

# 以 JSON 输出策略
sbx --cloud policy ls --format json

# 仅列出允许和拒绝模式
sbx --cloud policy ls -q
```
