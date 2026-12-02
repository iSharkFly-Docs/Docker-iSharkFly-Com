---
title: sbx kit validate
description: 验证工具包制品
---

# sbx kit validate

**描述：** 验证工具包制品

**用法：** `sbx kit validate REFERENCE [flags]`

> [!NOTE]
> **实验性**
>
> 此命令是实验性的。实验性功能旨在用于测试和反馈，因为其功能或设计可能会在版本之间更改而不另行通知，或者在未来版本中完全移除。

## 描述

验证目录或 ZIP 文件是否为有效的工具包制品。

引用可以是本地目录、ZIP 文件路径或 git 仓库。

声明必需参数的工具包在提供这些参数之前是无效的，因此请传递与 sbx create 相同的 --kit-arg 值。

--offline 跳过守护进程支持的工具包策略（kit.allowedSources、kit.allowLocalKits、kit.requireSignature），因此命令不需要 sandboxd 或已登录的会话；它只接受本地目录或 ZIP 引用，因为这些是此检查适用的唯一引用。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--format` |  | 输出格式：table、json 或 yaml |
| `--json` |  | 以 JSON 格式输出 |
| `--kit-arg` |  | **实验性** 工具包声明的参数值，格式为 name=value（适用于所有工具包）或 kit.name=value（适用于一个）（可重复） |
| `--kit-args-file` |  | **实验性** name=value 工具包参数文件，每行一个（可重复）；--kit-arg 覆盖 |
| `--offline` |  | 跳过守护进程支持的工具包策略检查；仅限本地目录或 ZIP 引用 |

## 全局选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--cloud` |  | 调度到 Docker Cloud Sandboxes API 而非本地 sandboxd（越来越多的命令支持此选项 - 运行 'sbx --cloud --help' 查看当前列表） |
| `-D`, `--debug` |  | 启用调试日志 |
| `--no-input` |  | 从不提示；需要回答的命令将失败并显示要运行的命令 |

## 示例

```console
sbx kit validate ./my-kit
sbx kit validate ./my-kit.zip

# 提供工具包声明的参数
sbx kit validate ./my-kit --kit-arg region=eu

# 在没有运行 sandboxd 或 Docker 登录的情况下验证
sbx kit validate ./my-kit --offline
```
