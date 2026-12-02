---
title: sbx setup
description: 检测主机配置并准备 Docker Sandboxes
---

# sbx setup

**描述：** 检测主机配置并准备 Docker Sandboxes

**用法：** `sbx setup [COMMAND]`

> [!NOTE]
> **实验性**
>
> 此命令是实验性的。实验性功能旨在进行测试和反馈，因为其功能或设计可能在版本之间发生变化而不发出警告，或者可能在将来的版本中完全删除。

## 描述

检测主机上已配置的内容并准备 Docker Sandboxes。

代理密钥从内置代理工具包规范和此主机上设置的环境变量中检测，接受的密钥被导入全局密钥存储（与 "sbx secret set" 相同的存储）。设置可以使用每个客户端的 SSH_AUTH_SOCK 启用 SSH 代理转发，或者在该变量未设置时使用原生 Windows OpenSSH 代理管道。也可以配置固定端点。

## 命令

| 命令 | 描述 |
|---------|-------------|
| [`sbx setup ssh`](/reference/cli/sbx/setup/ssh/) | **实验性** 设置沙箱端点的 SSH 客户端配置 |

## 全局选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--cloud` |  | 调度到 Docker Cloud Sandboxes API 而非本地 sandboxd（越来越多的命令支持此选项 - 运行 'sbx --cloud --help' 查看当前列表） |
| `-D`, `--debug` |  | 启用调试日志 |
| `--no-input` |  | 从不提示；需要回答的命令将失败并显示要运行的命令 |
