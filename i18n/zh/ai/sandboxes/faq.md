---
title: 常见问题
description: Docker 沙盒常见问题解答。
---

# 常见问题

本页中的主机集成和工作空间说明描述的是本地沙盒。在将这些工作流程应用于云端之前，请参阅[本地和云端差异](/ai/sandboxes/cloud/local-vs-cloud)。

## Docker 沙盒是免费的吗？可以商用吗？

`sbx` CLI 和本地沙盒计算免费使用，包括商业和专业用途。云沙盒计算采用[按需付费订阅](/agentic-platform/signup#billing)。模型提供商的费用与沙盒计算费用分开计算。

本地沙盒的组织治理包括集中管理的网络、文件系统和 MCP 策略、[登录强制](/ai/governance/organization/sign-in-enforcement)和[审计日志](/ai/governance/organization/audit/)。这些[组织治理功能](/ai/governance/organization/)需要单独的付费订阅——[联系 Docker 销售](https://www.docker.com/products/ai-governance/#contact-sales)开始使用。

## 为什么需要登录？

Docker 沙盒的理念是您和您的代理是一个团队。登录为每个沙盒提供经过验证的身份，这使 Docker 能够：

- **将沙盒与真实人员关联。** 当代理可以构建容器、安装软件包和推送代码时，治理很重要。您的 Docker 身份是锚点。
- **启用团队功能。** 团队规模的功能如[组织治理](/ai/governance/organization/)、共享环境和审计日志需要"谁"的概念，而在以后添加这个概念对每个人都会更糟。
- **对 Docker 基础设施进行身份验证。** 沙盒拉取镜像、运行守护进程并与 Docker 服务通信。Docker 账户对这些请求进行身份验证。

您的 Docker 账户电子邮件仅用于身份验证，不用于营销。

## 我可以在整个组织中强制执行沙盒策略吗？

可以。管理员可以集中管理网络、文件系统和 MCP 策略。这些控制适用于组织内的本地沙盒。当组织治理激活时，只有组织允许规则授予访问权限：使用 `sbx policy` 设置的本地允许规则不再被评估，而本地拒绝规则仍然在其之上适用。

请参阅[组织策略与本地和工具包规则的关系](/ai/governance/organization/policies/#how-organization-policy-relates-to-local-and-kit-rules)。此功能需要单独的付费订阅——[联系 Docker 销售](https://www.docker.com/products/ai-governance/#contact-sales)开始使用。

云沙盒使用单独的网络策略配置。有关云控制，请参阅[云网络策略](/ai/sandboxes/cloud/network-policy)。

## Docker 沙盒正常工作需要允许哪些域？

如果您的组织使用防火墙或代理限制出站网络访问，请将以下域添加到您的允许列表，以便 `sbx` 可以为本地沙盒进行身份验证、拉取镜像和报告诊断信息。云操作还会连接到 `https://api.sandboxes-cloud.docker.com`。

| 域 | 描述 |
| --- | --- |
| `https://login.docker.com` | 身份验证 |
| `https://hub.docker.com` | Docker Hub |
| `https://api.docker.com` | Docker API |
| `https://marlin-2.docker.com` | 遥测 |
| `https://marlin-api.docker.com` | 遥测 |
| `https://registry-1.docker.io` | Docker 拉取/推送 |
| `https://auth.docker.io` | 注册表身份验证 |
| `https://dhi.io` | Docker 加固镜像 |
| `https://sbx-diagnostics.s3.us-east-1.amazonaws.com` | 诊断上传 |

## CLI 收集遥测数据吗？

`sbx` CLI 收集关于 CLI 调用的基本使用数据：

- 您运行的命令
- 是否成功或失败
- 花费的时间
- 您的主机操作系统，包括 macOS 版本或 Windows 版本和内部版本号。Linux 操作系统版本不会被收集。
- 如果您已登录，则包含您的 Docker 用户名

CLI 使用遥测不包括您的提示或代码。云沙盒在 Docker 托管的基础设施上执行，因此您传输到它们的文件存储在云中。

要永久禁用本地 CLI 和守护进程的遥测，请将 [`telemetry.disabled`](/ai/sandboxes/configuration/settings#telemetrydisabled) 设置为 `true`：

```console
$ sbx settings set telemetry.disabled true
$ sbx daemon restart
```

下一次 CLI 调用使用保存的首选项。正在运行的守护进程在您重启它之前保持其先前的遥测设置。设置 `SBX_NO_TELEMETRY=0` 不会覆盖保存的禁用选择。

您也可以使用 `SBX_NO_TELEMETRY` 环境变量禁用：

```console
$ export SBX_NO_TELEMETRY=1
```

## 如何在沙盒内设置自定义环境变量？

从 `sbx` 0.39.0 版本开始，使用 `-e`/`--env` 或 `--env-file` 配合 `sbx run` 和 `sbx create`。有关语法、优先级规则、现有沙盒的持久配置和凭证指南，请参阅[设置环境变量](/ai/sandboxes/usage#set-environment-variables)。

`/etc/sandbox-persistent.sh` 中的变量可用于使用 `sbx run` 启动的交互式会话和代理。变量仅对添加后启动的会话和代理生效。重启正在运行的代理，或停止并启动沙盒，以获取新值。

## 为什么代理运行时没有批准提示？

沙盒本身就是安全边界。因为代理在具有[网络隔离](/ai/sandboxes/security/isolation#network-isolation)、[凭证隔离](/ai/sandboxes/security/isolation#credential-isolation)且无法访问显式共享路径之外的主机系统的隔离微虚拟机中运行，批准提示的通常原因（防止破坏性命令、网络访问、文件修改）由沙盒隔离层处理。

如果您更喜欢重新启用批准提示，请在会话内更改权限模式。大多数代理允许您在启动后切换权限模式。在 Claude Code 中，使用 `/permissions` 命令交互式更改模式。

要将批准提示设为每个会话的默认设置，请在[环境文件](/ai/sandboxes/configuration/environment-files#set-the-launch-command)或工作负载的 Dockerfile 中设置启动命令。请参阅[构建代理工具包](/ai/sandboxes/customize/author/build-an-agent)。

## 如何知道我的代理是否在沙盒中运行？

询问代理。代理可以看到它是否在沙盒内运行。在 Claude Code 中，使用 `/btw` 斜杠命令在不中断正在进行的任务的情况下询问：

```text
/btw are you running in a sandbox?
```

## 为什么沙盒不使用我的用户级代理配置？

本地沙盒不会导入您的完整用户级代理配置。钩子、设置和 `~/.claude` 等目录下的其他文件仍保留在主机上。工作目录中的项目级配置在沙盒内仍然可用。

共享代理技能是例外。使用 `sbx skills add` 从 Git 仓库安装技能，或运行 `sbx skills import` 从支持的主机目录复制技能。`sbx` 将技能保存在与沙盒共享的持久存储中。有关仓库管理、支持的主机目录、挂载行为和按沙盒禁用，请参阅[共享代理技能](/ai/sandboxes/workflows/agent-skills)。

将项目特定的技能和其他代理配置保存在项目本身中。这将配置与代码一起版本化。不要使用指向主机路径的符号链接，因为沙盒化的代理无法跟随它们到沙盒外部。

## 我可以将图片粘贴到代理中吗？

在本地沙盒中，默认禁用图片粘贴。文本粘贴有效，因为终端直接发送。使用 `Ctrl+V` 粘贴图片或屏幕截图则不同：代理从主机剪贴板读取，沙盒会阻止该访问，除非您选择启用。

启用 [`clipboard.imagePaste`](/ai/sandboxes/configuration/settings#clipboardimagepaste)：

```console
$ sbx settings set clipboard.imagePaste true
```

然后 `Ctrl+V` 可以将主机图片粘贴到读取剪贴板的代理中，包括 Claude Code 和 Codex。该设置在几秒钟内生效，即使对于正在运行的沙盒也是如此。

大于 64 MiB 的剪贴板图片将被忽略。代理收到空剪贴板。

这是可选的，因为它放宽了沙盒的隔离：启用后，沙盒内的进程可以通过主机端代理读取您的主机剪贴板。暴露范围很窄——读取仅在粘贴时发生，仅返回图像数据（`image/png`），剪贴板内容从不缓存或记录——但它仍然是跨越到沙盒的主机数据，所以它保持关闭直到您打开它。

要关闭它：

```console
$ sbx settings set clipboard.imagePaste false
```

## 以 root 身份运行时使用哪些存储路径？

在 Unix 上，以 root 身份运行 `sbx` 使用操作系统中为 root 注册的主目录以及该主目录下的默认存储、凭证和守护进程端点位置。这些位置的继承覆盖，包括 `HOME`、`XDG_CONFIG_HOME`、`XDG_STATE_HOME`、`XDG_CACHE_HOME`、`SANDBOXES_STORAGE_ROOT` 和 `DOCKER_SANDBOXES_API`，将被忽略。以普通用户身份运行的命令保留其现有路径和环境覆盖。

在升级之前，停止任何使用自定义存储的旧版 root 守护进程。自定义存储数据保持不变。

## 我可以在无头 Linux 上使用 Docker 沙盒吗？

可以。在无头 Linux 主机和没有运行 Secret Service 的 WSL 设置上，`sbx` 将密钥存储在受文件权限保护的文件中。无需设置。有关存储路径、root 用户行为和安全考虑，请参阅[密钥存储位置](/ai/sandboxes/configuration/credentials#where-secrets-are-stored)。

要将密钥保存在钥匙圈中，请在存储密钥之前在主机上运行 Secret Service：安装 `gnome-keyring` 并启动 `dbus-run-session`，或在解锁它的登录会话下运行钥匙圈守护进程。一旦可用的 Secret Service 可用，`sbx` 将再次在钥匙链中存储新密钥。
