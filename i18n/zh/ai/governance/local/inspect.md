---
title: 检查策略状态和规则
description: 列出适用于您的沙盒的策略和规则，查看它们来自哪里，并使用 sbx policy ls 检查组织治理状态。
---

# 检查策略状态和规则

使用 `sbx policy ls` 查看哪些策略和规则适用于您的沙盒以及它们来自哪里，使用 `sbx policy inspect` 查看完整的策略或规则。列表包括来自本地策略、工具包和组织的规则，因此您可以确认添加的规则并找出请求被允许或阻止的原因。要监视网络活动，请参阅[测试和监控网络策略](/ai/governance/local/test-monitor)。

## 列出适用的策略

运行 `sbx policy ls` 查看每个活动策略：

```console
$ sbx policy ls
POLICY                                 SOURCE   APPLIES TO          SUMMARY
default-deny-all                       local    all                 network: deny when no rule decides
local-policy                           local    all                 network: 42 allow, 1 deny; filesystem read: 1 allow; filesystem write: 1 allow
1b2633ea-e604-48bb-a5e6-3ac86ba383fe   kit      sandbox:my-sandbox  network: 3 allow
```

列包括：

- `POLICY`：策略名称。
- `SOURCE`：策略来源。`local` 表示您的本地策略，它包含您的预设和您使用 `sbx policy` 添加的规则。`kit` 表示[工具包](/ai/sandboxes/customize/use-kits)。`org` 表示您的组织。
- `APPLIES TO`：策略适用于哪些沙盒。`all` 表示策略是全局的，`sandbox:<name>` 将其范围限定为一个沙盒。
- `SUMMARY`：按类型和决策的规则条目计数，例如 `network: 5 allow, 1 deny`。命名多个目标的规则为每个目标贡献一个条目。

`default-deny-all` 行表示内置回退：当没有适用的策略决定请求时，访问被阻止。它永远不会覆盖允许规则。它的摘要描述此条件，而不是将其计为显式拒绝。有关每个预设下如何处理未匹配请求，请参阅[规则如何组合](/ai/governance/local/#how-rules-combine)。

## 列出单个沙盒的策略

传递沙盒名称以仅查看全局策略和限定于该沙盒的策略：

```console
$ sbx policy ls my-sandbox
```

输出按类型分组规则。例如，本地策略中有 42 个允许的主机和一个显式拒绝的主机的沙盒的网络部分显示：

```text
NETWORK
  • allow 42 hosts from local-policy
  • deny 1 host from local-policy
  • fallback: deny when no rule decides from default-deny-all
```

回退单独显示在一行，因此 `deny 1 host` 仅计算显式拒绝。其他策略（如工具包提供的策略）也会贡献到沙盒的摘要中。要查看每个规则，请添加 `--wide`。

## 显示规则详细信息

传递 `--wide` 以在单独的行上列出每个规则，包括其规则 ID、类型、决策、协议和资源：

```console
$ sbx policy ls --wide
```

使用此列表中的规则 ID 通过 `sbx policy rm network --id` 删除规则。有关更多详细信息，请参阅[删除规则](/ai/governance/local/network-rules#remove-a-rule)。

要完整查看一个策略或规则，请将其名称或规则 ID 传递给 `sbx policy inspect`：

```console
$ sbx policy inspect local-policy
```

## 筛选列表

筛选器适用于摘要和 `--wide` 列表：

- `--type`：仅显示 `network`、`http` 或 `filesystem` 策略。
- `--source`：仅显示来自 `local`、`kit` 或 `org` 的策略。
- `--decision`：仅显示 `allow` 或 `deny` 规则。
- `--protocol`：仅显示 `tcp` 或 `udp` 的网络规则。
- `--created-via`：仅显示以特定方式创建的规则。传递 `default` 表示预设规则，`added` 表示您自己添加的规则，`provisioned` 表示工具包或应用程序添加的规则，或 `approval` 表示您批准目标时记录的规则。

例如，列出您已批准的目标：

```console
$ sbx policy ls --wide --created-via approval
```

有关更多详细信息，请参阅[响应审批请求](/ai/governance/local/approvals)。

列出工具包添加到沙盒的规则：

```console
$ sbx policy ls my-sandbox --source kit --wide
```

## 列出 HTTP 规则

匹配 HTTP 方法和路径的规则类型为 `http`。要仅列出这些规则，请传递 `--type http`：

```console
$ sbx policy ls --type http
```

在 `--wide` 列表中，HTTP 规则填充 `METHOD` 和 `PATH` 列。匹配整个目标的规则在两列中都显示 `-`。

在 `SUMMARY` 列中，HTTP 规则计为网络规则，每个部分都按其匹配的网络层标记。`L4` 计算匹配整个目标的条目，`L7` 计算同时匹配 HTTP 方法和路径的条目：

```console
$ sbx policy ls
POLICY         SOURCE   APPLIES TO   SUMMARY
local-policy   local    all          network: 2 allow (L4), 1 deny (L7)
```

当同一决策在两层都有条目时，每层都有自己的计数，L4 在前。两个主机允许和一个 HTTP 允许显示为 `network: 2 allow (L4), 1 allow (L7)`。

仅当列表包含至少一个 HTTP 规则时才显示标签。由于筛选器和隐藏的非活动规则会改变列表内容，没有 HTTP 规则的筛选列表显示无标签计数，例如 `network: 42 allow`。

有关更多详细信息，请参阅 [HTTP 方法和路径](/ai/governance/reference/network-rules#http-method-and-path)。

## 列出文件系统挂载规则

文件系统挂载规则控制沙盒可以挂载为工作区的主机路径。要仅列出这些规则，请传递 `--type filesystem`：

```console
$ sbx policy ls --type filesystem
POLICY         SOURCE   APPLIES TO   SUMMARY
local-policy   local    all          filesystem read: 1 allow; filesystem write: 1 allow
```

您的本地策略默认允许对所有路径的读写访问，显示为上面的两个允许条目。有关读写规则如何组合，请参阅[文件系统挂载规则语法](/ai/governance/reference/filesystem-rules)。

## 检查组织治理状态

当组织策略为您强制执行时，`sbx policy ls` 以状态行开头：

```console
$ sbx policy ls
Governance: Managed by my-org · Sync: OK, last synced 08:21:01 · Hidden: 9 inactive rules. Show with: sbx policy ls --include-inactive

POLICY               SOURCE   APPLIES TO   SUMMARY
default filesystem   org      all          filesystem read: 2 allow; filesystem write: 7 allow, 2 deny
default network      org      all          network: 38 allow, 4 deny
```

`--wide` 列表在表格上方显示与 `POLICY RULES` 块相同的字段。

- `Governance` 显示哪个组织管理策略。
- `Sync` 显示守护进程上次拉取组织策略的时间。如果显示错误或旧时间戳，请运行 `sbx policy refresh` 立即获取并应用最新的组织策略。有关更多详细信息，请参阅[组织策略更改未生效](/ai/governance/troubleshooting#organization-policy-changes-arent-taking-effect)。
- `Hidden` 显示列表遗漏了多少非活动规则。有关更多详细信息，请参阅[显示非活动规则](#show-inactive-rules)。

如果状态显示 `Governance: Unresolved`，请参阅 [`sbx policy ls` 显示 Governance: Unresolved](/ai/governance/troubleshooting#sbx-policy-ls-shows-governance-unresolved)。

## 显示非活动规则 {#show-inactive-rules}

当组织策略为您强制执行时，本地和工具包允许规则不会被评估，因此 `sbx policy ls` 会隐藏它们。要列出它们（例如，确认组织策略覆盖了您的哪些允许规则），请将 `--include-inactive` 与 `--wide` 一起传递：

```console
$ sbx policy ls --wide --include-inactive
```

`STATUS` 列显示每个规则的 `active` 或 `inactive`。在组织策略强制执行期间，非活动规则无效。本地和工具包拒绝规则保持活动状态且不会隐藏，因为拒绝仍然适用于组织策略之上。有关更多详细信息，请参阅[组织策略与本地和工具包规则的关系](/ai/governance/organization/policies/#how-organization-policy-relates-to-local-and-kit-rules)。
