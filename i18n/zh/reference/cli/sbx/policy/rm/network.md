---
title: sbx policy rm network
description: 移除网络规则
---

# sbx policy rm network

**描述：** 移除网络规则

**用法：** `sbx policy rm network [--sandbox SANDBOX] [flags]`

## 描述

通过规则 ID、资源或两者移除网络规则。

--id 接受 "sbx policy ls --wide" 和 "sbx policy inspect" 显示的 RULE_ID 值 — 规则的标识符，而非其名称。传递规则名称会失败并显示错误，该错误会命名实际的规则 ID，对于可移除的规则，还会显示精确的更正命令。

规则默认从全局策略移除。使用 --sandbox 从范围限定于单个沙箱的策略 "local" 移除。

使用 "sbx policy ls --wide" 查看活动规则 ID 和资源，或 "sbx policy ls --json" 获取过滤的规则；网络值以 CLI 接受回的形式打印。

使用 --method 为规则指定 HTTP 方法。它接受以逗号分隔的 HTTP 方法或 ANY；--path 默认为 /**。重复 --query name=value 以要求查询参数。

HTTP 路径、查询参数名称和查询值匹配不区分 ASCII 字母大小写。例如，/API/** 匹配 /api/items，Tag=PROD 匹配 tag=prod。

使用 --cloud：
通过模式移除云网络规则。

云规则没有 ID：--resource 从允许和拒绝列表中移除该模式，输出命名从中移除的每个列表。规则默认从账户策略中移除；使用 --sandbox 将移除范围限定于一个沙箱。添加 --method 加规则的 --path 和 --query 以从一个沙箱移除 HTTP 规则。使用 "sbx --cloud policy ls" 查看当前规则。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `-f`, `--force` |  | 跳过确认提示 |
| `--id` |  | 通过规则 ID 移除 |
| `--method` |  | 将规则限制为这些 HTTP 方法（以逗号分隔）；使用 ANY 匹配所有方法 |
| `--path` |  | 将规则限制为此 HTTP 路径通配（例如 /repos/**）；默认为 /** |
| `--query` |  | 要求 HTTP 查询参数（name=value 模式）；可重复 |
| `--resource` |  | 通过资源值移除，以逗号分隔 |
| `--sandbox` |  | 将移除限定于特定沙箱（默认：全局策略） |

## 全局选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--cloud` |  | 调度到 Docker Cloud Sandboxes API 而非本地 sandboxd（越来越多的命令支持此选项 - 运行 'sbx --cloud --help' 查看当前列表） |
| `-D`, `--debug` |  | 启用调试日志 |
| `--no-input` |  | 从不提示；需要回答的命令将失败并显示要运行的命令 |

## 示例

```console
# 列出规则以查找要移除的 ID 或资源
sbx policy ls --wide

# 通过资源移除全局规则
sbx policy rm network --resource api.example.com

# 通过 ID 移除全局规则
sbx policy rm network --id 2d3c1f0e-4a73-4e05-bc9d-f2f9a4b50d67

# 通过资源移除沙箱范围的规则
sbx policy rm network --sandbox my-sandbox --resource api.example.com

# 通过资源、方法和路径移除 HTTP 规则
sbx policy rm network --resource api.example.com --method GET --path '/v1/**'

# 从它所在的允许或拒绝列表中通过模式移除云规则
sbx --cloud policy rm network --resource api.example.com

# 从一个云沙箱的规则中移除模式
sbx --cloud policy rm network --sandbox my-sandbox --resource api.example.com

# 从一个云沙箱移除 HTTP 规则
sbx --cloud policy rm network --sandbox my-sandbox --resource api.example.com --method GET --path '/v1/**'
```
