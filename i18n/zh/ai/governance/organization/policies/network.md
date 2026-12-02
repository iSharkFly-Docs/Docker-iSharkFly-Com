---
title: 组织网络访问策略
description: 使用组织网络访问策略控制 Docker 沙盒的出站网络访问。
---

# 组织网络访问策略

> **订阅：** AI 治理  
> **适用于：** 管理员

网络访问策略是控制沙盒出站连接的组织策略。当为开发者强制执行组织策略时，他们的沙盒只能访问您的网络规则允许的目标。每个策略包含一个或多个规则，允许工作流程所需的主机、IP 范围和端口，或阻止应保持不可用的目标。规则还可以匹配请求的 HTTP 方法、路径和查询参数，因此策略可以允许 API 的一部分而不允许全部。

开发者也可以使用[本地策略](/ai/governance/local/network-rules)在自己的机器上添加网络规则，但在强制执行的组织策略下，只有您的允许规则授予访问权限。有关更多详细信息，请参阅[组织策略与本地和工具包规则的关系](/ai/governance/organization/policies/#how-organization-policy-relates-to-local-and-kit-rules)。

对于您希望某人确认的目标，策略可以要求审批而不是直接授予访问权限。本页解释规则可以匹配什么、审批如何工作，以及您的更改何时到达开发者。要创建网络访问策略，请参阅[创建和管理组织策略](/ai/governance/organization/policies/create-manage)。

## 网络规则可以匹配什么

每个规则都有可选的 **Rule name**、决定规则匹配什么的 **Type**，以及 **Allow** 或 **Deny** 的 **Decision**。类型是 **All traffic**（涵盖整个目标）或 **HTTP**（涵盖对一个目标的特定请求）。

### 所有流量规则

**All traffic** 规则匹配到您列出的目标的每个请求，无论端口、方法和路径。

- 在 **Protocols** 下，选择 **TCP**、**UDP** 或 **Both**。
- 在 **Destinations** 下，添加规则涵盖的主机、IP 地址或 CIDR 范围。除非您添加端口（如 `example.com:8080`），否则目标匹配任何端口。

### HTTP 规则

**HTTP** 规则仅匹配具有您指定的方法、路径和查询参数的 HTTP 请求。

- 在 **Destination** 中，输入规则涵盖的主机或 IP 地址。除非您添加端口，否则它匹配任何端口。输入不带方案和路径的目标，所以是 `api.github.com` 而不是 `https://api.github.com/repos`。
- 在 **HTTP methods** 下，选择规则适用的方法。使用 **Select all** 选择每个方法，或 **Read-only** 选择 `GET`、`HEAD` 和 `OPTIONS`。至少选择一个方法。没有选择方法的规则无法通过验证。编辑器不列出 `CONNECT` 或 `TRACE`，这与 CLI 不同，CLI 中 `--method ANY` 匹配每个 HTTP 方法。
- 在 **Path patterns** 下，添加规则涵盖的一个或多个路径，如 `/repos/*` 和 `/v1/**`。留空以匹配任何路径。
- 在 **Query parameters** 下，为请求必须包含的每个参数添加 `name=value` 条目，如 `ref=Release*`。在每个条目后按 Enter，或用 `&` 分隔条目。请求只有包含每个条目时才匹配。留空以匹配任何查询字符串。条目适用于规则中的每个路径模式。

HTTP 规则的路径都属于其一个目标，因此要覆盖第二个主机上的路径，请添加第二个规则。有关模式和查询参数语法以及 HTTP 规则如何与 **All traffic** 规则组合，请参阅 [HTTP 规则](/ai/governance/reference/network-rules#http-method-and-path)。

## 需要审批的访问 {#approval-required-access}

网络访问策略可以要求审批而不是直接授予访问权限。策略允许的目标在开发者确认之前不可访问，这使得允许列表足够广泛以便于使用，同时仍然在代理访问的每个目标前面放置一个人。要在创建或编辑策略时启用它，请参阅[创建和管理组织策略](/ai/governance/organization/policies/create-manage)。

在组织策略中，审批是策略的属性而不是单个规则的属性，因此启用它会将其应用于该策略中的每个允许规则。只有当没有允许它的策略要求审批时，目标才保持直接可访问。如果需要审批的策略也匹配，则无论其他策略允许什么，请求都需要审批。

请求按如下方式处理：

```mermaid
flowchart TD
  request["沙盒发送出站请求"] --> denied{"任何拒绝规则匹配？"}
  denied -->|"是，来自任何来源"| block["阻止请求"]
  denied -->|"否"| orgallow{"组织策略允许吗？"}
  orgallow -->|"否"| block
  orgallow -->|"是"| needs{"任何允许策略要求审批？"}
  needs -->|"否"| allow["允许请求"]
  needs -->|"是"| approved{"开发者已批准此目标？"}
  approved -->|"是"| allow
  approved -->|"否"| ask["阻止请求并要求开发者批准"]
  ask -.->|"审批后的后续请求"| allow
```

只有开发者已批准的目标才满足要求。预设规则、工具包规则和开发者使用 `sbx policy allow network` 添加的规则不能回答它。审批也不能访问组织根本不允许的目标，也不能覆盖拒绝规则。要撤回目标，请添加拒绝规则，它优先于任何已记录的审批。

开发者从命令行响应审批请求。有关他们看到的内容以及如何响应，请参阅[响应审批请求](/ai/governance/local/approvals)。

## 更改何时生效

网络策略在每个出站请求时评估。一旦策略更改[同步到开发者的机器](/ai/governance/organization/policies/#when-policy-changes-reach-developers)，它会立即应用于后续请求。

审批要求从策略更改同步的点开始应用。开发者已批准的目标保持可访问，因为审批记录在开发者的机器上。
