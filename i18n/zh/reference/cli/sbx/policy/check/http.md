---
title: sbx policy check http
description: 检查对 URL 的 HTTP 访问
---

# sbx policy check http

**描述：** 检查对 URL 的 HTTP 访问

**用法：** `sbx policy check http [--sandbox SANDBOX] [--method METHOD] URL [flags]`

## 描述

评估对 URL 的 HTTP 请求的当前策略。

URL 必须是绝对的 HTTP 或 HTTPS URL。检查首先评估网络访问，然后在适用时评估 HTTP 方法、路径和查询策略。它不解析主机名、发出网络请求或考虑运行时传输行为。需要 HTTP 授权的透明连接在运行时被阻止，而守护进程管理的别名无论策略结果如何都可能可达。主机名的结果不包括应用于其解析 IP 地址的策略。显示的 URL 保留目标的主机拼写；使用 --verbose 时，Resource 显示策略评估的规范化主机和端口。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--format` |  | 输出格式：table、json 或 yaml |
| `--json` |  | 以 JSON 格式输出 |
| `--method` | `GET` | 要评估的 HTTP 方法 |
| `--sandbox` |  | 在特定沙箱策略上下文中评估 |
| `-v`, `--verbose` |  | 显示策略操作和资源 |

## 全局选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--cloud` |  | 调度到 Docker Cloud Sandboxes API 而非本地 sandboxd（越来越多的命令支持此选项 - 运行 'sbx --cloud --help' 查看当前列表） |
| `-D`, `--debug` |  | 启用调试日志 |
| `--no-input` |  | 从不提示；需要回答的命令将失败并显示要运行的命令 |

## 示例

```console
# 检查 GET 请求
sbx policy check http https://api.example.com/v1/items

# 在沙箱上下文中检查 POST 请求
sbx policy check http --sandbox my-sandbox --method POST https://api.example.com/v1/items

# 检查带查询的请求并输出 JSON
sbx policy check http --json 'https://api.example.com/search?team=platform'
```
