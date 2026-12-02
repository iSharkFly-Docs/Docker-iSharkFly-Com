---
title: sbx kit inspect
description: 显示工具包制品详细信息
---

# sbx kit inspect

**描述：** 显示工具包制品详细信息

**用法：** `sbx kit inspect REFERENCE [flags]`

> [!NOTE]
> **实验性**
>
> 此命令是实验性的。实验性功能旨在用于测试和反馈，因为其功能或设计可能会在版本之间更改而不另行通知，或者在未来版本中完全移除。

## 描述

加载并显示工具包制品的详细信息。

引用可以是本地目录、ZIP 文件路径、OCI 注册表引用或 git 仓库。

传递 --kit-arg 预览工具包如何使用给定的参数集解析；输出显示替换后的内容。

--resolved 将工具包的 extends: 父级合并到其中，因此输出是 sbx 应用的内容，而不仅仅是工具包声明的内容。

--offline 跳过守护进程支持的工具包策略（kit.allowedSources、kit.allowLocalKits、kit.requireSignature），因此命令不需要 sandboxd 或已登录的会话；它只接受本地目录或 ZIP 引用，因为这些是此检查适用的唯一引用。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--format` |  | 输出格式：table、json 或 yaml |
| `--json` |  | 以 JSON 格式输出 |
| `--kit-arg` |  | **实验性** 工具包声明的参数值，格式为 name=value（适用于所有工具包）或 kit.name=value（适用于一个）（可重复） |
| `--kit-args-file` |  | **实验性** name=value 工具包参数文件，每行一个（可重复）；--kit-arg 覆盖 |
| `--offline` |  | 跳过守护进程支持的工具包策略检查；仅限本地目录或 ZIP 引用 |
| `--resolved` |  | 将工具包的 extends: 父级合并到输出中 |

## 全局选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--cloud` |  | 调度到 Docker Cloud Sandboxes API 而非本地 sandboxd（越来越多的命令支持此选项 - 运行 'sbx --cloud --help' 查看当前列表） |
| `-D`, `--debug` |  | 启用调试日志 |
| `--no-input` |  | 从不提示；需要回答的命令将失败并显示要运行的命令 |

## 示例

```console
sbx kit inspect ./my-kit
sbx kit inspect ghcr.io/myorg/my-kit:1.0

# 机器可读输出
sbx kit inspect ghcr.io/myorg/my-kit:1.0 --format json

# 显示合并了 extends: 父级的工具包
sbx kit inspect ./my-kit --resolved --format yaml

# 在没有运行 sandboxd 或 Docker 登录的情况下检查
sbx kit inspect ./my-kit --offline
```
