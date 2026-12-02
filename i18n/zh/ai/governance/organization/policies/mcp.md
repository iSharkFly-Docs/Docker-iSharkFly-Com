---
title: 组织 MCP 访问策略
description: 使用基于 Cedar 的策略控制 MCP 服务器注册和通过 Docker 沙盒 MCP 网关路由的活动。
---

# 组织 MCP 访问策略

> **订阅：** AI 治理  
> **适用于：** 管理员

MCP 访问策略允许组织管理员控制开发者可以注册哪些模型上下文协议 (MCP) 服务器，以及代理可以通过 Docker 的 MCP 网关执行什么操作。使用这些策略来批准受信任的服务器、撤销对服务器的访问、要求工具调用的审批以及限制主机运行的服务器。要注册 MCP 服务器并将其连接到沙盒，请参阅 [MCP 网关](/ai/sandboxes/mcp-gateway)。

MCP 访问策略仅适用于由 Docker 的 MCP 网关处理的服务器注册和请求。它们不管理代理或 MCP 客户端从沙盒内部直接配置和连接的 MCP 服务器。与远程 MCP 服务器的直接连接是出站沙盒流量，因此[组织网络访问策略](/ai/governance/organization/policies/network)决定沙盒是否可以访问服务器。要通过两种路径阻止访问，请在 MCP 访问策略中阻止服务器，并在网络访问策略中阻止其网络目标。

开发者不能使用本地策略限制 MCP 活动。没有强制执行的组织策略时，网关不评估 Cedar 策略并允许所有 MCP 活动。有关更多详细信息，请参阅[组织策略与本地和工具包规则的关系](/ai/governance/organization/policies/#how-organization-policy-relates-to-local-and-kit-rules)。

MCP 策略使用 Cedar 编写。Docker 定义了您的语句使用的 `MCP` 命名空间，包括您可以匹配的操作、资源类型、属性和审批注释。本页的示例涵盖常见的访问模式。有关每个操作和属性，请参阅 [MCP 策略参考](/ai/governance/reference/mcp-policy)，有关 Cedar 语法，请参阅 [Cedar 文档](https://docs.cedarpolicy.com/)。如果您通过 [AI 治理 API](https://docs.docker.com/reference/api/ai-governance/) 管理策略，MCP 策略是 `cedar_v1` 策略，其语句是策略文本的一部分，而不是单独的规则。

本页解释 MCP 策略适用的位置、如何在允许列表和阻止列表之间选择、常见任务的示例策略，以及您的更改何时到达开发者。要创建 MCP 访问策略并设置其范围，请参阅[创建和管理组织策略](/ai/governance/organization/policies/create-manage)。

## MCP 策略适用的位置

MCP 策略在服务器生命周期的两个点适用。一个点的规则不会自动管理另一个点。

| 管理员决策                             | 评估点                            | 匹配方式                                                                 |
| ------------------------------------------ | ------------------------------------------- | -------------------------------------------------------------------------- |
| 服务器是否可以注册         | 当开发者运行 `sbx mcp add` 时         | 注册名称和解析的服务器属性，如 `identityURL`  |
| 代理可以通过 MCP 网关做什么 | 当网关处理受治理请求时 | 注册的服务器名称、工具注释、资源 URI 或提示名称 |

注册规则在开发者注册服务器时适用。它们仅影响未来的注册，因此不会删除已保存的注册或阻止使用 `sbx mcp load` 加载现有注册。

使用时规则适用于已注册或加载的服务器的工具调用、资源读取和提示检索。它们不会隐藏任何东西：注册保持保存状态，工具和资源列表仍然可以显示策略在代理尝试使用它们时拒绝的条目。

开发者在注册时选择服务器的名称。注册规则可以将该名称与解析的服务器身份一起匹配。在使用时，工具、资源和提示与注册名称绑定，因此现有服务器的规则必须匹配其注册的每个名称。

内置网关工具（如 `mcp-add`、`code-mode` 和 OAuth 授权助手）在使用时也受治理。它们是 `MCP::Primordial` 资源，而不是注册服务器的工具。有关详细信息，请参阅[内置网关工具](/ai/sandboxes/mcp-gateway#built-in-gateway-tools)。

## 允许列表和阻止列表策略

当为开发者强制执行组织策略时，注册和受治理 MCP 请求被拒绝，除非匹配的 `permit` 允许它们。匹配的 `forbid` 覆盖任何 `permit`，包括带有 `@requireApproval` 的 permit。

对允许列表策略使用 permit。对于除显式限制外授予 MCP 活动的阻止列表策略，请从无操作 permit 开始：

```plaintext
permit (principal, action, resource);
```

此语句允许到达 Cedar 评估的每个 MCP 操作。为策略必须强制执行的限制添加 `forbid` 语句。

您不需要在 Cedar 中匹配用户、团队、租户或角色。策略的组织或团队范围决定它适用于谁并提供主体。

## 示例策略

以下策略展示了批准、确认、撤销和限制 MCP 服务器的常见方式。将它们组合在一个策略中或拆分为多个策略，并根据您自己的服务器调整服务器名称和身份 URL。

### 批准服务器

对于允许列表，请批准服务器注册及其使用时功能。以下策略仅当远程服务器注册为 `example` 且具有预期身份 URL 时才批准它。它允许从该注册服务器进行只读工具调用、资源读取和提示检索：

```plaintext
// 允许使用预期名称和身份 URL 注册。
permit (principal, action == MCP::Action::"register", resource)
when {
  resource in MCP::Server::"example" &&
  resource.identityURL == "https://mcp.example.com/mcp"
};

// 允许只读工具调用。
permit (principal, action == MCP::Action::"invokeTool", resource)
when {
  resource in MCP::Server::"example" &&
  resource.readOnly == true
};

// 允许资源读取。
permit (principal, action == MCP::Action::"readResource", resource)
when { resource in MCP::Server::"example" };

// 允许提示检索。
permit (principal, action == MCP::Action::"getPrompt", resource)
when { resource in MCP::Server::"example" };
```

同时匹配名称和身份 URL 建立规范注册。它阻止开发者以批准的名称注册另一个端点，或以另一个名称注册批准的端点。如果开发者不需要该功能，请删除资源或提示 permit。

### 使用 MCP 引出要求确认

使用 `@requireApproval` 要求通过 MCP 进行每个请求的确认。当请求匹配带注释的 `permit` 时，网关向发出受治理请求的同一 MCP 客户端会话发送 `elicitation/create` 请求。在人工驱动的客户端中，操作代理的人会看到提示并决定是否继续。

以下策略要求确认注册为 `example` 的服务器上的非只读工具。将其与注册服务器或使用其他功能所需的任何 permit 一起使用。注释字符串成为引出中显示的原因：

```plaintext
@requireApproval("non-read-only tool call")
permit (principal, action == MCP::Action::"invokeTool", resource)
when {
  resource in MCP::Server::"example" &&
  resource.readOnly == false
};
```

工具注释由服务器提供，是建议性的。对于不声明 `readOnly` 的工具，它默认为 `false`，因此此模式要求确认未注释的工具。

网关按如下方式处理匹配请求：

```mermaid
flowchart TD
  request["代理发送受治理 MCP 请求"] --> evaluate["网关评估 MCP 策略"]
  evaluate -->|"正常 permit"| forward["转发请求"]
  evaluate -->|"没有 permit 或匹配 forbid"| deny["拒绝请求"]
  evaluate -->|"带 @requireApproval 的 permit"| elicit["向连接的客户端发送 MCP 引出"]
  elicit --> confirm{"客户端返回显式确认？"}
  confirm -->|"否、不支持或错误"| deny
  confirm -->|"是"| reevaluate["使用审批摘要重新评估"]
  reevaluate -->|"允许"| forward
  reevaluate -->|"拒绝或更改"| deny
```

提示标识服务器或网关工具，并包含注释原因。它不包含原始工具参数。每个匹配请求都需要新的确认。确认后，网关使用将响应绑定到评估的授权请求的摘要重新评估请求。

将此机制用作人工驱动客户端的确认护栏。它不创建管理员审批或职责分离。自主 MCP 客户端可以以编程方式响应协议内引出。对绝对不能运行的操作使用 `forbid`。

如果发起客户端会话无法处理 MCP 引出、用户拒绝、引出失败或重新评估不允许请求，则请求被拒绝。`sbx mcp add` 无法呈现引出请求，因此带有 `@requireApproval` 的注册 permit 会导致拒绝。从无法中继引出的执行上下文发出的工具调用（包括从 `code-mode` 内部发出的调用）也被拒绝。

### 撤销服务器访问

要撤销更广泛规则允许的服务器的访问，请在注册时和使用时阻止它。注册规则控制未来的 `sbx mcp add` 操作，而使用时规则控制已注册或加载的服务器的请求。

通过匹配其身份 URL 阻止未来的服务器注册：

```plaintext
forbid (principal, action == MCP::Action::"register", resource)
when { resource.identityURL == "https://mcp.example.com/mcp" };
```

拒绝引用该服务器的每个注册名称的使用时请求：

```plaintext
forbid (principal, action == MCP::Action::"invokeTool", resource)
when { resource in MCP::Server::"example" };

forbid (principal, action == MCP::Action::"readResource", resource)
when { resource in MCP::Server::"example" };

forbid (principal, action == MCP::Action::"getPrompt", resource)
when { resource in MCP::Server::"example" };
```

注册保持保存状态，仍然可以列出或加载。这些规则阻止身份 URL 的另一个注册，并拒绝注册名称下的受治理使用。如果服务器以其他名称注册，请为这些名称也添加使用时规则。

OAuth 授权助手是内置网关工具，不是注册服务器的子项。要阻止代理为服务器启动授权，请单独管理助手：

```plaintext
forbid (principal, action == MCP::Action::"invokePrimordial", resource)
when { resource in MCP::Primordial::"example-authorize" };
```

### 限制主机运行的服务器

本地 stdio 服务器在主机上运行，在沙盒 VM 之外。这包括显式主机命令和使用主机 Docker 启动的 OCI 打包 stdio 服务器。有关此边界的详细信息，请参阅 [Docker Engine 隔离](/ai/sandboxes/security/isolation#docker-engine-isolation)。

在否则允许注册的阻止列表策略中，拒绝主机运行的服务器类型：

```plaintext
forbid (principal, action == MCP::Action::"register", resource)
when { resource.type == "local-stdio" };
```

`local-stdio` 涵盖显式命令（包括启动 Docker 容器的命令）和从注册表或清单元数据使用 `--local` 解析的 OCI 打包 stdio 服务器。

## 更改何时生效

注册规则在使用 `sbx mcp add` 注册服务器时评估。更改注册规则本身不会删除现有注册或停止已加载的服务器。

使用时规则由 MCP 网关在沙盒发出受治理 MCP 请求（如工具调用、资源读取、提示检索或内置网关工具调用）时评估。一旦策略更改[同步到开发者的机器](/ai/governance/organization/policies/#when-policy-changes-reach-developers)，使用时规则将应用于后续通过网关的受治理 MCP 请求。

要阻止使用已注册或加载的 MCP 服务器，请为注册的服务器名称添加使用时规则。有关更多详细信息，请参阅[撤销服务器访问](#withdraw-server-access)。
