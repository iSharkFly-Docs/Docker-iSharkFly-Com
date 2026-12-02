---
title: 测试和监控网络策略
description: 使用 sbx policy check 和 sbx policy log 检查策略是否允许目标，并查看沙盒发出的网络请求。
---

# 测试和监控网络策略

使用 `sbx policy check` 在沙盒尝试访问目标之前查明策略是否允许该目标，使用 `sbx policy log` 查看沙盒发出的请求以及匹配的规则。无论规则来自本地策略、工具包还是组织，两者的工作方式都相同。

## 检查目标是否被允许

使用要测试的目标运行 `sbx policy check network`：

```console
$ sbx policy check network api.anthropic.com
$ sbx policy check network blocked.example.com
```

输出报告 `Allowed` 或 `Denied`，以及治理和上下文详细信息。被拒绝的检查返回退出状态 1，因此您可以在脚本中使用该命令。

目标可以是主机名、`host:port` 对、IP 地址或 URL。没有端口的主机名和 IP 地址在端口 443 上检查。URL 仅提供其主机和端口，因此检查会忽略其路径。

要检查单个沙盒的目标（包括限定于它的规则），请传递 `--sandbox`：

```console
$ sbx policy check network --sandbox my-sandbox api.example.com
```

检查永远不会创建审批请求。沙盒会要求您批准的目标显示为 `Denied`，`Reason` 行为 `no matching allow rule (default deny)`，或者当组织策略为您强制执行时为 `approval required by policy`。

检查报告的是主机的决策，而不是 HTTP 方法或路径。要测试 HTTP 规则，请从沙盒内部发送请求。有关更多详细信息，请参阅[允许或阻止 HTTP 方法和路径](/ai/governance/local/network-rules#allow-or-block-http-methods-and-paths)。

## 查看网络活动

运行 `sbx policy log` 查看沙盒联系了哪些主机以及匹配了哪些规则：

```console
$ sbx policy log
BLOCKED REQUESTS
SANDBOX      TYPE     HOST                   PROXY        RULE            REASON         LAST SEEN        COUNT
my-sandbox   network  blocked.example.com    transparent  domain-blocked  default-deny   10:15:25 29-Jan  1

ALLOWED REQUESTS
SANDBOX      TYPE     HOST                   PROXY          RULE             REASON   LAST SEEN        COUNT
my-sandbox   network  api.anthropic.com      forward        domain-allowed            10:15:23 29-Jan  42
my-sandbox   network  registry.npmjs.org     forward-bypass domain-allowed            10:15:20 29-Jan  18
my-sandbox   network  app.example.com        browser-open                             10:15:10 29-Jan  1
```

`RULE` 列标识与请求匹配的策略规则。`REASON` 列包括守护进程记录的额外上下文。`PROXY` 列显示请求如何离开沙盒：

| 值            | 描述                                                                                               |
| ---------------- | --------------------------------------------------------------------------------------------------------- |
| `forward`        | 通过转发代理路由。支持凭据注入。                                          |
| `forward-bypass` | 通过转发代理路由但不进行凭据注入。                                            |
| `transparent`    | 被透明代理拦截。策略被强制执行，但凭据注入不可用。       |
| `network`        | 非 HTTP 流量。TCP 和实验性 UDP 出口遵循网络策略。ICMP 被阻止。                 |
| `browser-open`   | 沙盒进程请求在主机浏览器中打开 URL。在打开 URL 之前强制执行策略。 |

有关转发和透明代理如何处理沙盒流量，请参阅[网络](/ai/sandboxes/architecture#networking)。

日志按主机记录网络请求，不包含其 HTTP 方法和路径。文件系统挂载决策不在日志中。

禁用 UDP 出口时，一些被阻止的目标共享 `<further blocked attempts>` 日志条目。有关详细信息，请参阅[允许出站 UDP](/ai/governance/local/network-rules#allow-outbound-udp)。

## 筛选日志

要仅查看单个沙盒的请求，请传递其名称：

```console
$ sbx policy log my-sandbox
```

使用 `--limit N` 最多显示 N 个允许和 N 个阻止的条目：

```console
$ sbx policy log --limit 20
```

使用 `--limit 0` 显示所有条目。

## 以 JSON 或 YAML 格式获取日志

传递 `--json` 或 `--format yaml` 以获取脚本可读的输出：

```console
$ sbx policy log --json
```

文档的形式为 `{updated_at, allowed: [...], blocked: [...]}`。每个条目包括 `sandbox_id`、`host`、`proxy_type`、`rule`、`reason`、`count`、`first_seen` 和 `last_seen`。`--limit` 标志也适用于结构化输出。
