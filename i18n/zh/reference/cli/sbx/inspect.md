---
title: sbx inspect
description: 显示沙箱的详细信息
---

# sbx inspect

**描述：** 显示沙箱的详细信息

**用法：** `sbx inspect SANDBOX [flags]`

## 描述

显示沙箱的人类可读摘要：其代理、工具包、状态、认证模式、工作区和挂载、网络策略、密钥、发布的端口和活动会话。

使用 --cloud 时，SANDBOX 是来自 "sbx --cloud ls" 的云沙箱 ID（sbx_*）或名称，摘要报告云记录的内容：模板、大小、超时行为，以及每个发布端口可访问的 URL。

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
sbx inspect my-sandbox
sbx inspect my-sandbox --format json

sbx --cloud inspect my-sandbox
sbx --cloud inspect my-sandbox --format json
```
