---
title: sbx policy allow
description: 为沙箱添加允许规则
---

# sbx policy allow

**描述：** 为沙箱添加允许规则

**用法：** `sbx policy allow COMMAND`

## 描述

添加允许沙箱访问指定资源的规则。

允许的资源在选定的策略范围内可访问。如果资源同时匹配允许规则和拒绝规则，拒绝规则优先。

没有 --cloud 时，当同一范围已对同一资源在任何相同协议上持有相反决策时（对于 HTTP 规则，相同的方法、路径和查询约束），规则会被拒绝，不会添加任何内容。首先使用 "sbx policy rm network --id RULE_ID" 移除现有规则，如果规则是沙箱范围的，请添加 --sandbox SANDBOX。不同范围内的规则，如全局允许和沙箱范围的拒绝，可以共存，拒绝规则优先。来自您组织策略的规则从不会导致此拒绝。使用 --cloud 时，新规则会替换同一范围内的相反规则。

## 命令

| 命令 | 描述 |
|---------|-------------|
| [`sbx policy allow network`](/reference/cli/sbx/policy/allow/network) | 允许网络访问指定主机 |

## 全局选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--cloud` |  | 调度到 Docker Cloud Sandboxes API 而非本地 sandboxd（越来越多的命令支持此选项 - 运行 'sbx --cloud --help' 查看当前列表） |
| `-D`, `--debug` |  | 启用调试日志 |
| `--no-input` |  | 从不提示；需要回答的命令将失败并显示要运行的命令 |
