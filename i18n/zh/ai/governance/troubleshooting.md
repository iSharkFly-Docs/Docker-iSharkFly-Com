---
title: 治理故障排除
description: 解决 Docker 沙盒治理中被阻止的请求、非活动规则、审批提示、策略同步和缺失审计记录等问题。
---

# 治理故障排除

这些问题来自控制沙盒可以访问和挂载内容的治理规则，以及记录这些决策的审计日志。有关其他 Docker 沙盒问题，请参阅[故障排除](/ai/sandboxes/troubleshooting)。

## 命令失败并显示"global network policy has not been initialized"

没有设置网络预设，并且 CLI 无法提示您选择一个，因为它没有在交互式终端中运行，例如在 CI 管道或脚本中。在设置预设之前，使用沙盒的命令（如 `sbx run`、`sbx create` 和 `sbx exec`）会返回此错误。首先设置预设：

```console
$ sbx policy init balanced
```

可用值为 `allow-all`（开放）、`balanced`（平衡）和 `deny-all`（锁定）。有关更多详细信息，请参阅[无提示设置预设](/ai/governance/local/network-rules#set-the-preset-without-the-prompt)。

## 代理无法安装软件包或访问 API

Docker 沙盒使用[网络规则](/ai/governance/local/network-rules)控制出站流量。如果代理无法安装软件包或调用外部 API，则目标可能未被允许。检查哪些请求被阻止：

```console
$ sbx policy log
```

然后允许您的工作流程所需的目标：

```console
$ sbx policy allow network "*.npmjs.org,*.pypi.org,files.pythonhosted.org"
```

要允许所有出站流量：

```console
$ sbx policy allow network "**"
```

如果 `sbx policy allow` 没有解除阻止请求，请参阅[本地允许规则无效](#a-local-allow-rule-has-no-effect)。

## 沙盒的每个请求都被阻止

当策略执行无法获取有效的组织策略时，它会默认关闭并阻止每个网络请求和工作区挂载，无论您的规则允许什么。被阻止请求返回的消息会告诉您原因：

- `Denied because governance could not be resolved`：运行 `sbx policy ls`。如果状态行显示 `Governance: Unresolved`，请参阅 [`sbx policy ls` 显示 Governance: Unresolved](#sbx-policy-ls-shows-governance-unresolved)。
- `Denied because the policy snapshot is stale`：守护进程与治理服务的连接断开，或者您的 Docker 会话已过期。检查您的网络连接，如果问题持续，请运行 `sbx login` 重新登录。

## 本地允许规则无效 {#a-local-allow-rule-has-no-effect}

如果在添加本地允许规则后目标仍被阻止，则可能是组织策略正在为您强制执行。运行 `sbx policy ls` 并检查状态行中是否有 `Governance: Managed by <org>`。当组织策略被强制执行时，本地允许规则处于非活动状态，无法放宽组织策略允许的内容。

要确认，请运行 `sbx policy ls --wide --include-inactive` 并检查您的规则在 `STATUS` 列中是否显示 `inactive`。

如果您需要访问另一个目标，请联系管理员更新组织策略。有关更多详细信息，请参阅[组织策略与本地和工具包规则的关系](/ai/governance/organization/policies/#how-organization-policy-relates-to-local-and-kit-rules)。

## `sbx policy ls` 显示 Governance: Unresolved {#sbx-policy-ls-shows-governance-unresolved}

Docker 无法确定哪个组织管理您的账户。例如，当您的账户属于多个启用了治理的组织时，就会发生这种情况。状态下方的 `Details` 行解释了原因。

在冲突解决之前，策略执行默认关闭，因此本地允许规则无法授予访问权限。请联系受影响组织的管理员以解决冲突的治理配置。

## 请求被阻止并显示"Approval required"

目标需要您的确认。要么没有允许或拒绝规则匹配它，并且没有为您强制执行组织策略，要么组织策略允许它但需要先批准。

运行 `sbx policy approval ls` 查看待处理的请求，并使用 `sbx policy approval respond` 响应它。批准适用于以后的请求，而不是被阻止的那个请求，所以之后再次运行操作。有关更多详细信息，请参阅[响应审批请求](/ai/governance/local/approvals)。

## 允许的主机上的 HTTP 方法或路径被阻止

主机规则允许的目标仍可能有被 HTTP 规则拒绝的单个方法或路径。运行 `sbx policy ls --type http` 查看适用的 HTTP 规则。`sbx policy check network` 仅报告主机的决策，因此即使特定请求被拒绝，它也会显示主机为允许。有关更多详细信息，请参阅[允许或阻止 HTTP 方法和路径](/ai/governance/local/network-rules#allow-or-block-http-methods-and-paths)。

## 沙盒无法挂载其工作区

如果沙盒无法挂载并显示 `mount policy denied` 错误，要么是组织文件系统策略不允许该路径，要么是 Docker 沙盒无法解析该路径。

如果沙盒的工作区在守护进程上次加载沙盒时或沙盒上次尝试启动时被拒绝，`sbx ls` 会在其工作区后显示 `(blocked by policy)`。当策略更改同步时，标签不会更新。被阻止的沙盒在策略允许该路径之前无法启动，但您可以使用 `sbx rm` 将其删除。

当策略拒绝路径时，开发者机器上的 `sbx` 命令返回一个错误，列出每个被拒绝的路径、被拒绝的访问权限和原因。例如，如果名为 `block-ssh` 的拒绝规则拒绝对 `~/.ssh` 的只读挂载，错误为：

```text
mount policy denied: /Users/dev/.ssh: fs:mount:read denied: denied: rule "block-ssh" matched op(action=fs:mount:read, resource=fs:path:/Users/dev/.ssh)
```

| 部分   | 示例中                                 | 描述                                                                                                                                                             |
| ------ | -------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 路径   | `/Users/dev/.ssh`                      | 检查规则时使用的解析路径                                                                                                                        |
| 访问   | `fs:mount:read denied`                 | 被拒绝的访问类型。同时缺少读写权限的可写挂载会分别列出 `fs:mount:read` 和 `fs:mount:write`                                                         |
| 原因   | `denied: rule "block-ssh" matched ...` | 匹配的拒绝规则。没有名称的拒绝规则显示为 `rule ""`。当没有允许规则覆盖该路径时，原因以 `no allow rule matched` 开头 |

管理员可以在审计日志中找到相同的决策，在具有 `filesystem_mount` 操作类型的记录中。有关更多详细信息，请参阅[操作类型](/ai/governance/reference/audit-records#action-types)。

检查以下常见原因：

| 原因                                                                              | 挂载被拒绝的原因                                                                                                                                                  | 修复方法                                             |
| ---------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | --------------------------------------------------------------- |
| 允许规则使用 `*` 而不是 `**`                                           | 单个 `*` 匹配一个路径段，所以 `~/*` 匹配 `~/project` 但不匹配 `~/project/src`                                                              | 使用 `**` 匹配整个目录树，例如 `~/**`  |
| 工作区是可写的，但策略只允许 `read`                       | 可写工作区需要 `read` 和 `write` 两者                                                                                                       | 在规则中添加 `write`                                         |
| 规则使用环境变量如 `%USERPROFILE%` 或 `$HOME`           | 策略引擎只扩展 `~`，所以变量被作为字面文本匹配                                                                                           | 用 `~` 替换变量，例如 `~/**`               |
| 规则使用不同操作系统的路径格式                           | macOS 或 Linux 路径（如 `/data/**`）不匹配 Windows 路径（如 `C:\data`）或 WSL 路径（以 `\\wsl.localhost\<distro>\` 开头）                    | 添加开发者操作系统格式的规则    |
| 规则的大小写与 macOS 或 Linux 路径不匹配                      | macOS 和 Linux 路径区分大小写，所以 `~/Projects/**` 不匹配 `~/projects/app`                                                                              | 匹配磁盘上目录名的大小写               |
| 工作区是指向没有规则允许的目录的符号链接                | 策略检查链接指向的目录，而不是链接本身                                                                                                         | 允许链接的目标目录，或直接挂载目标 |

有关路径的编写和匹配方式，请参阅[文件系统挂载规则语法](/ai/governance/reference/filesystem-rules)。

## 组织策略更改未生效

在管理员更新组织策略后，更改最多需要 5 分钟才能到达开发者机器。要立即在开发者机器上应用它们，请运行 `sbx policy refresh`。它会获取并应用最新的组织策略，而无需重新启动守护进程或停止正在运行的沙盒。

刷新的策略仅适用于新连接。沙盒在之前策略允许时打开的连接即使新策略拒绝它也会保持打开。重新启动沙盒以关闭这些连接。

同步更改何时生效还取决于策略类型。有关更多详细信息，请参阅[策略更改何时到达开发者](/ai/governance/organization/policies/#when-policy-changes-reach-developers)。

## 审计记录缺失

如果组织的审计日志不包含来自开发者的记录，请检查以下内容：

- 开发者受治理。记录仅来自已登录、拥有 AI 治理许可证并受组织策略强制执行的用户。在开发者的机器上，运行 `sbx policy ls` 并检查状态行中是否有 `Governance: Managed by <org>`。
- 开发者运行 Docker 沙盒 0.39.0 或更高版本。运行 `sbx version` 检查，如果需要，[安装](/ai/sandboxes/install)更新版本。
- 云交付已开启。记录仅通过云交付到达 Docker Home 中的审计事件和 SIEM 流。在托管审计日志可用之前使用本地审计日志的组织默认关闭云交付。有关更多详细信息，请参阅[配置审计交付](/ai/governance/organization/audit/configure)。
- 本地文件已最终化。使用本地交付时，守护进程将记录写入 `.tmp` 文件，并在 5 分钟、1000 个事件或 50 MiB 后，或守护进程正常关闭时将其重命名为 `.jsonl`。有关更多详细信息，请参阅[记录存储位置](/ai/governance/organization/audit/#where-records-are-stored)。
