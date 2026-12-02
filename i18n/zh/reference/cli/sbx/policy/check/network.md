---
title: sbx policy check network
description: 检查对主机的网络访问
---

# sbx policy check network

**描述：** 检查对主机的网络访问

**用法：** `sbx policy check network [--sandbox SANDBOX] TARGET [flags]`

## 描述

检查当前策略是否允许网络访问 TARGET。

TARGET 可以是主机名、host:port、IP 字面量或 URL。裸主机和 IP 字面量以端口 443 评估。HTTP(S) URL 使用其默认端口；其他 URL 方案必须包含显式端口。URL 仅提供其主机和端口：此命令评估网络授权，而非 HTTP 方法或路径。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--format` |  | 输出格式：table、json 或 yaml |
| `--json` |  | 以 JSON 格式输出 |
| `--protocol` |  | 要评估的网络协议：tcp 或 udp |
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
# 检查全局网络策略
sbx policy check network api.example.com

# 在沙箱上下文中检查策略
sbx policy check network --sandbox my-sandbox api.example.com:443

# 检查粘贴的 URL 并输出 JSON
sbx policy check network --json https://api.example.com/v1
```
