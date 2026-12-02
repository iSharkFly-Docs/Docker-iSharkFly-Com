---
title: sbx secret import
description: 从主机环境变量中检测到的密钥导入
---

# sbx secret import

**描述：** 从主机环境变量中检测到的密钥导入

**用法：** `sbx secret import [SERVICE] [flags]`

## 描述

从 sbx 在您的主机环境变量（例如 OPENAI_API_KEY、ANTHROPIC_API_KEY、GH_TOKEN）中检测到的密钥导入到全局密钥链。导入后，密钥可供每个沙箱使用，无需在每个 shell 上设置环境变量。

每个检测到的环境变量都会通过 Y/n 提示和值的最后 4 个字符预览进行交互式确认。现有存储的条目从不会被静默覆盖：

  - 交互模式在覆盖前提示确认。
  - --all 导入新条目而不提示，但跳过覆盖（当您确实想替换存储的值时使用 --force）。
  - --force 无条件导入，包括覆盖。

已配置 OAuth 令牌的服务（例如在 `sbx run claude … -- auth login` 后的 anthropic）将被跳过：OAuth 令牌在运行时优先，因此任何 api-key 导入都不会被使用。如果您想从 OAuth 切换到 api-key 身份验证，请先运行 `sbx secret rm <service>`。

可用服务：anthropic、copilot、cursor、devin、droid、github、google、groq、mistral、nebius、openai、openrouter、xai

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--all` |  | 导入每个检测到的环境变量而不提示 |
| `--dry-run` |  | 显示将被导入的内容而不写入 |
| `-f`, `--force` |  | 覆盖现有存储的条目而不确认 |

## 全局选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--cloud` |  | 调度到 Docker Cloud Sandboxes API 而非本地 sandboxd（越来越多的命令支持此选项 - 运行 'sbx --cloud --help' 查看当前列表） |
| `-D`, `--debug` |  | 启用调试日志 |
| `--no-input` |  | 从不提示；需要回答的命令将失败并显示要运行的命令 |

## 示例

```console
# 遍历每个检测到的环境变量，在每次导入前提示
sbx secret import

# 仅导入 openai 服务（使用 OPENAI_API_KEY）
sbx secret import openai

# 非交互式：导入检测到的所有内容而不提示
sbx secret import --all

# 覆盖现有存储的条目而不确认
sbx secret import openai --force

# 预览将被导入的内容而不写入
sbx secret import --dry-run
```
