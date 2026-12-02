---
title: 云沙箱
description: 在 Docker 托管的云基础设施上运行 Docker 沙箱，了解云特定的命令、存储和计费模式。
---

# 云沙箱

云沙箱在 Docker 托管的基础设施上运行 AI 代理，而不是在您的本地机器上。当您需要一个不依赖于主机计算资源或虚拟化支持的隔离环境时，可以使用云沙箱。

云沙箱使用与本地沙箱相同的 `sbx` CLI。添加全局 `--cloud` 标志可将支持的命令发送到云沙箱 API：

```console
$ sbx --cloud ls
```

云沙箱和本地沙箱具有独立的状态和不同的功能。云沙箱无法挂载主机工作区或使用主机硬件，其密钥、网络策略、端口和生命周期都在云中管理。在调整本地工作流程之前，请参阅[本地和云的差异](/ai/sandboxes/cloud/local-vs-cloud)。

## 前提条件

要使用云沙箱，您需要：

- [`sbx` CLI](/ai/sandboxes/install)，版本 0.45.0 或更高
- 有效的 [Docker 代理平台订阅](/agentic-platform/signup#activate-cloud-access)

按照[注册和计费](/agentic-platform/signup)激活云访问权限并查看计算费用。然后返回此处从 CLI 登录并配置您的代理。

### 从 CLI 登录

使用您订阅时使用的同一 Docker 账户登录：

```console
$ sbx login
```

对于 CI 和其他没有浏览器的环境，使用订阅账户的 Docker 个人访问令牌 (PAT) 登录：

```console
$ echo "$DOCKER_PAT" | sbx login --username <your-docker-id> --password-stdin
```

有关 PAT 设置说明，请参阅 [CI 和无界面使用](/ai/sandboxes/workflows/automation)。

检查云连接和账户访问权限：

```console
$ sbx --cloud diagnose
```

如果检查报告您的账户没有访问权限，请按照[检查账户访问权限](/agentic-platform/signup#check-account-access)操作。

## 开始使用

为本地沙箱配置的凭据对云沙箱不可用。在启动代理之前，请为其配置云凭据。对于 Claude Code，存储一个 Anthropic API 密钥：

```console
$ sbx --cloud secret set anthropic
```

有关其他代理和凭据选项，请参阅[云代理身份验证](/ai/sandboxes/cloud/credentials)。

云沙箱默认在一小时后过期。过期时，服务会停止可恢复的沙箱并删除其余的。在依赖沙箱保留您的工作之前，请检查超时操作。请参阅[配置过期时间](/ai/sandboxes/cloud/usage#configure-expiration)。

创建一个沙箱但不附加，本例中允许访问 GitHub：

```console
$ sbx --cloud create --name cloud-project --allow-network github.com:443 claude
```

云沙箱不接受本地工作区路径。在沙箱内克隆公开的 [Welcome to Docker 仓库](https://github.com/docker/welcome-to-docker)：

```console
$ sbx --cloud exec cloud-project git clone \
    https://github.com/docker/welcome-to-docker.git /home/agent/workspace/project
```

附加到代理：

```console
$ sbx --cloud attach cloud-project
```

请求 Claude 检查 `/home/agent/workspace/project` 并将应用程序描述写入 `/home/agent/workspace/review.md`。当文件准备好后，按 `Ctrl+\` 分离并保持代理运行。

将结果复制到您的机器：

```console
$ sbx --cloud cp cloud-project:/home/agent/workspace/review.md ./review.md
```

阅读结果，完成后删除沙箱：

```console
$ sbx --cloud rm cloud-project
```

删除操作会删除仅存储在沙箱中的文件。对于您自己的项目，在克隆私有仓库之前，请参阅[传输文件](/ai/sandboxes/cloud/usage#transfer-files)和[云代理身份验证](/ai/sandboxes/cloud/credentials)。

有关分步共享、远程开发和本地切换工作流程，请参阅 [Docker 代理平台指南](/agentic-platform/guides/)。

## 了解更多

- [注册和计费](/agentic-platform/signup)涵盖激活和计算费用
- [本地和云的差异](/ai/sandboxes/cloud/local-vs-cloud)比较两种执行环境
- [使用云沙箱](/ai/sandboxes/cloud/usage)涵盖创建、文件、端口和生命周期
- [云代理身份验证](/ai/sandboxes/cloud/credentials)涵盖云特定的密钥、API 密钥和 OAuth
- [管理云网络策略](/ai/sandboxes/cloud/network-policy)涵盖账户级和沙箱级网络访问
- [移动沙箱](/ai/sandboxes/cloud/move)说明本地和云环境之间的文件系统传输
- [`sbx` CLI 参考](/reference/cli/sbx/)列出命令和选项
