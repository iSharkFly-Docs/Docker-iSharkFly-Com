---
title: sbx policy
description: 管理沙箱策略
---

# sbx policy

**描述：** 管理沙箱策略

**用法：** `sbx policy COMMAND`

## 描述

管理沙箱的持久访问策略。

策略包含控制沙箱可以访问什么的规则。本地规则可以全局应用于所有沙箱，或限定于一个沙箱。使用子命令来允许、拒绝、列出或移除规则。

网络规则匹配连接命名的主机名，如其 TLS SNI 或 HTTP Host。与允许的主机共享地址的被拒绝主机仍可在三种情况下访问。首先，在代理不解密的连接上，不检查加密流内的 HTTP Host 或 :authority。其次，在通过 CONNECT 隧道或没有 HTTP_PROXY 发送的明文 HTTP 上，每个连接只检查第一个请求的 Host。第三，当沙箱解析为该地址的任何主机名被允许时，不命名主机的连接被允许，即使这些主机名中的另一个被拒绝。

## 命令

| 命令 | 描述 |
|---------|-------------|
| [`sbx policy allow`](/reference/cli/sbx/policy/allow/) | 为沙箱添加允许规则 |
| [`sbx policy approval`](/reference/cli/sbx/policy/approval/) | 审查和响应待批准请求 |
| [`sbx policy check`](/reference/cli/sbx/policy/check/) | 检查策略是否允许访问请求 |
| [`sbx policy deny`](/reference/cli/sbx/policy/deny/) | 为沙箱添加拒绝规则 |
| [`sbx policy init`](/reference/cli/sbx/policy/init) | 初始化全局网络策略 |
| [`sbx policy inspect`](/reference/cli/sbx/policy/inspect) | 显示策略或规则详情 |
| [`sbx policy log`](/reference/cli/sbx/policy/log) | 显示沙箱策略日志 |
| [`sbx policy ls`](/reference/cli/sbx/policy/ls) | 列出沙箱策略 |
| [`sbx policy refresh`](/reference/cli/sbx/policy/refresh) | 强制立即刷新策略 |
| [`sbx policy reset`](/reference/cli/sbx/policy/reset) | 将策略重置为默认值 |
| [`sbx policy rm`](/reference/cli/sbx/policy/rm/) | 移除策略规则 |

## 全局选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--cloud` |  | 调度到 Docker Cloud Sandboxes API 而非本地 sandboxd（越来越多的命令支持此选项 - 运行 'sbx --cloud --help' 查看当前列表） |
| `-D`, `--debug` |  | 启用调试日志 |
| `--no-input` |  | 从不提示；需要回答的命令将失败并显示要运行的命令 |
