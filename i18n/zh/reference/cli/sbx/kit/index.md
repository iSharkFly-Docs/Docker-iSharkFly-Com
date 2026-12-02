---
title: sbx kit
description: 管理工具包制品
---

# sbx kit

**描述：** 管理工具包制品

**用法：** `sbx kit COMMAND`

> [!NOTE]
> **实验性**
>
> 此命令是实验性的。实验性功能旨在用于测试和反馈，因为其功能或设计可能会在版本之间更改而不另行通知，或者在未来版本中完全移除。

## 描述

管理工具包制品。

工具包是声明式的 YAML 制品，用于定义沙箱代理或通过额外的凭据、网络策略、环境变量、启动命令和文件来扩展它们。

## 命令

| 命令 | 描述 |
|---------|-------------|
| [`sbx kit add`](/reference/cli/sbx/kit/add) | **实验性** 向沙箱添加混入 |
| [`sbx kit builder`](/reference/cli/sbx/kit/builder/) | **实验性** 管理工具包构建器沙箱 |
| [`sbx kit inspect`](/reference/cli/sbx/kit/inspect) | **实验性** 显示工具包制品详细信息 |
| [`sbx kit pack`](/reference/cli/sbx/kit/pack) | **实验性** 将目录打包为工具包制品 |
| [`sbx kit provenance`](/reference/cli/sbx/kit/provenance) | **实验性** 显示附加到工具包的 SLSA 来源证明 |
| [`sbx kit pull`](/reference/cli/sbx/kit/pull) | **实验性** 从 OCI 注册表拉取工具包制品 |
| [`sbx kit push`](/reference/cli/sbx/kit/push) | **实验性** 将工具包制品推送到 OCI 注册表 |
| [`sbx kit sign`](/reference/cli/sbx/kit/sign) | **实验性** 签名工具包制品 |
| [`sbx kit validate`](/reference/cli/sbx/kit/validate) | **实验性** 验证工具包制品 |
| [`sbx kit verify`](/reference/cli/sbx/kit/verify) | **实验性** 验证工具包制品的签名 |

## 全局选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--cloud` |  | 调度到 Docker Cloud Sandboxes API 而非本地 sandboxd（越来越多的命令支持此选项 - 运行 'sbx --cloud --help' 查看当前列表） |
| `-D`, `--debug` |  | 启用调试日志 |
| `--no-input` |  | 从不提示；需要回答的命令将失败并显示要运行的命令 |
