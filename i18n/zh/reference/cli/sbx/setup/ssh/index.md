---
title: sbx setup ssh
description: 设置沙箱端点的 SSH 客户端配置
---

# sbx setup ssh

**描述：** 设置沙箱端点的 SSH 客户端配置

**用法：** `sbx setup ssh [flags]`

> [!NOTE]
> **实验性**
>
> 此命令是实验性的。实验性功能旨在进行测试和反馈，因为其功能或设计可能在版本之间发生变化而不发出警告，或者可能在将来的版本中完全删除。

## 描述

编写生成的 SSH 配置 + known_hosts 并从 ~/.ssh/config 包含它，这样 "ssh &lt;name>.sbx" 无需提示即可连接。命名的应用实例使用 "ssh &lt;name>.sbx-&lt;app>"。随时重新运行；它是幂等的。

不需要 SSH 客户端密钥 — 身份验证由守护进程的本地套接字或命名管道（操作系统用户边界）结合活动的 Docker 登录处理。首先登录（sbx login）。在 macOS 和 Windows 上，使用 --auto-create 安装固定的 codex.sbx 和 claude.sbx 桌面配置文件。沙箱使用标准资源默认值创建。

使用 --cloud：
编写 sbx_cloud SSH 别名以连接到云沙箱。首先使用 sbx login 登录。别名使用选定的云 API 端点；连接时获取凭据。

## 命令

| 命令 | 描述 |
|---------|-------------|
| [`sbx setup ssh remove`](/reference/cli/sbx/setup/ssh/remove) | **实验性** 移除 SSH 配置和桌面目标；保留沙箱 |

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--alias` | `*.sbx` | 要写入的 ssh_config Host 模式 |
| `--auto-create` |  | 在 macOS 和 Windows 上启用托管的 Codex 和 Claude Desktop 配置文件 |

## 全局选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--cloud` |  | 调度到 Docker Cloud Sandboxes API 而非本地 sandboxd（越来越多的命令支持此选项 - 运行 'sbx --cloud --help' 查看当前列表） |
| `-D`, `--debug` |  | 启用调试日志 |
| `--no-input` |  | 从不提示；需要回答的命令将失败并显示要运行的命令 |

## 示例

```console
sbx setup ssh
ssh my-sandbox.sbx -- echo hello

sbx --cloud setup ssh
ssh sbx_ID@sbx_cloud
```
