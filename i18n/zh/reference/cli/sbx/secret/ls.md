---
title: sbx secret ls
description: 列出存储的密钥
---

# sbx secret ls

**描述：** 列出存储的密钥

**用法：** `sbx secret ls [flags]`

## 描述

列出全局和沙箱范围内存储的密钥。

没有范围标志时，显示所有存储的密钥。使用 --global 仅显示全局密钥，或使用 --sandbox 仅显示限定于一个沙箱的密钥。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--env-name` |  | 自定义模式：按环境变量名称过滤 |
| `--format` |  | 输出格式：table、json 或 yaml |
| `-g`, `--global` |  | 仅列出全局密钥 |
| `--host` |  | 自定义模式：按主机或 IP 过滤 |
| `--json` |  | 以 JSON 格式输出 |
| `--placeholder` |  | 自定义模式：按占位符过滤 |
| `-q`, `--quiet` |  | 仅显示密钥名称 |
| `--sandbox` |  | 仅列出一个沙箱的密钥 |
| `--service` |  | 按密钥服务名称过滤 |

## 全局选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--cloud` |  | 调度到 Docker Cloud Sandboxes API 而非本地 sandboxd（越来越多的命令支持此选项 - 运行 'sbx --cloud --help' 查看当前列表） |
| `-D`, `--debug` |  | 启用调试日志 |
| `--no-input` |  | 从不提示；需要回答的命令将失败并显示要运行的命令 |

## 示例

```console
# 列出所有密钥
sbx secret ls

# 仅列出全局密钥
sbx secret ls -g

# 列出特定沙箱的密钥
sbx secret ls --sandbox my-sandbox

# 按服务过滤
sbx secret ls --service github

# 用于脚本的机器可读输出
sbx secret ls --json
```
