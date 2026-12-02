---
title: sbx secret
description: 管理存储的密钥
---

# sbx secret

**描述：** 管理存储的密钥

**用法：** `sbx secret COMMAND`

## 描述

管理沙箱环境的存储密钥。

服务密钥（例如 "github"、"anthropic"、"openai"）
  当沙箱启动时，代理使用存储的密钥代表代理对 API 请求进行身份验证。密钥从不直接暴露。
  范围为全局（在所有沙箱间共享）或限定于特定沙箱。

注册表密钥（例如 "ghcr.io"、"myregistry.azurecr.io"）
  用于在沙箱创建之前拉取私有模板镜像和工具包构件。与服务密钥不同，注册表凭据默认仅限主机。它们不会被注入沙箱，除非设置了 --all-sandboxes 或 --sandbox（凭据从不进入沙箱文件系统）。
  使用 "sbx secret set --registry &lt;host> --password-stdin" 存储它们。

## 命令

| 命令 | 描述 |
|---------|-------------|
| [`sbx secret import`](/reference/cli/sbx/secret/import) | 从主机环境变量中检测到的密钥导入 |
| [`sbx secret ls`](/reference/cli/sbx/secret/ls) | 列出存储的密钥 |
| [`sbx secret rm`](/reference/cli/sbx/secret/rm) | 移除密钥 |
| [`sbx secret set`](/reference/cli/sbx/secret/set) | 创建或更新密钥 |
| [`sbx secret set-custom`](/reference/cli/sbx/secret/set-custom) | **实验性** 创建或更新自定义密钥 |

## 全局选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--cloud` |  | 调度到 Docker Cloud Sandboxes API 而非本地 sandboxd（越来越多的命令支持此选项 - 运行 'sbx --cloud --help' 查看当前列表） |
| `-D`, `--debug` |  | 启用调试日志 |
| `--no-input` |  | 从不提示；需要回答的命令将失败并显示要运行的命令 |
