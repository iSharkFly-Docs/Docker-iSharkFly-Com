---
title: 审计日志
description: 捕获、查看、导出和收集 Docker AI 治理策略决策的结构化审计记录。
---

# 审计日志

> **订阅：** AI 治理  
> **适用于：** 管理员

您组织的策略决定沙盒可以做什么。审计日志显示发生了什么：每次策略决定来自受治理开发者沙盒的请求时，记录都会捕获谁发出了请求、请求是什么以及策略决定了什么。您可以在 Docker Home 中查看记录、导出它们、将它们转发到您的 SIEM，或从每台机器收集它们。

本页解释审计日志记录什么、记录去哪里，以及您可以用它们做什么。

> [!NOTE]
> 审计日志涵盖本地沙盒，即在开发者机器上运行的沙盒。审计日志不涵盖云沙盒。有关云网络决策，请参阅[云策略日志](/ai/sandboxes/cloud/network-policy#inspect-network-policy)。

## 审计日志记录什么

审计日志涵盖来自 Docker 沙盒的两种事件：为每个请求做出的策略决策，以及沙盒会话生命周期事件。

记录仅包含元数据，例如谁发出了请求、目标是什么以及策略决定了什么。它们永远不包含提示内容、代理输出或参数值。当参数键有助于识别操作时，它们可能会出现。有关记录可以包含的每个字段，请参阅[审计记录参考](/ai/governance/reference/audit-records)。

记录仅来自您的组织治理的开发者：已登录、拥有 AI 治理许可证且组织策略为其强制执行的用户。其他用户不生成审计记录，因此它们不会出现在审计事件或 SIEM 转发输出中。

## 交付模式

Docker 支持两种审计记录交付模式：

- **本地磁盘**：沙盒守护进程在每台主机上写入 JSON Lines (`.jsonl`) 文件。对于主机本地保留、空气隔离收集或通过您自己的日志发送器收集，请使用此模式。
- **Docker Cloud**：Docker 将审计记录存储在 Docker Cloud 中。云交付支持托管审计日志视图、CSV 导出、SIEM 流和审计日志 API。

要选择您的组织使用哪些交付模式，请参阅[配置审计交付](/ai/governance/organization/audit/configure)。

### 记录存储位置

使用本地交付时，每台机器上的沙盒守护进程将审计记录写入其审计目录。无论云交付是否开启，本地文件都保留在生成它们的主机上。

目录遵循每个操作系统的应用程序日志约定：

| 操作系统      | 默认路径                                                      |
| ------- | ----------------------------------------------------------------- |
| macOS   | `~/Library/Logs/com.docker.sandboxes/sandboxes/auditkit/`         |
| Linux   | `${XDG_STATE_HOME:-~/.local/state}/sandboxes/sandboxes/auditkit/` |
| Windows | `%LOCALAPPDATA%\DockerSandboxes\sandboxes\logs\auditkit\`         |

每个文件命名为 `audit-<utc-timestamp>-<process-uuid>-<seq>.jsonl`。守护进程首先将记录写入临时 `.tmp` 文件，然后在达到轮换阈值或正常关闭时将其重命名为 `.jsonl`。默认情况下，阈值是 5 分钟、1000 个事件或 50 MiB，以先到者为准。仅收集 `.jsonl` 文件，因为 `.tmp` 文件仍在写入中。

Docker 沙盒永远不会删除 `.jsonl` 文件，因此保留和清理取决于您的日志发送器或您自己的维护。

## 您可以用记录做什么

如何使用审计记录取决于它们的去向：

- 使用云交付时，在 Docker Home 中[查看和导出事件](/ai/governance/organization/audit/view-export)、[将它们转发到您的 SIEM](/ai/governance/organization/audit/siem)，以及[使用审计日志 API 检索它们](/ai/governance/organization/audit/api)。托管视图、CSV 导出、SIEM 转发和 API 都需要云交付。仅本地交付无法支持它们。
- 使用本地交付时，使用您自己的日志发送器从每台机器收集 `.jsonl` 文件。有关更多详细信息，请参阅[使用日志发送器收集本地审计文件](/ai/governance/organization/audit/siem#collect-local-audit-files-with-a-log-shipper)。

## 数据处理

当云交付开启时，Docker 将审计记录存储在 Docker Cloud 中 90 天。有关管理 Docker 服务的法律和隐私条款，请参阅 Docker 的[服务条款](https://www.docker.com/legal/docker-terms-service/)和[隐私政策](https://www.docker.com/legal/privacy/)。
