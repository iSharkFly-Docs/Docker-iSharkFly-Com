---
title: MCP 策略参考
description: Docker MCP 策略操作、资源、属性、上下文字段和审批行为的参考。
---

# MCP 策略参考

MCP 策略是使用 Docker 的 `MCP` 命名空间用 Cedar 编写的组织策略。此参考定义了通过 Docker 的 [MCP 网关](/ai/sandboxes/mcp-gateway)提供给沙盒的模型上下文协议 (MCP) 活动的 Docker 特定策略表面。MCP 策略在开发者注册服务器时和代理使用 MCP 网关时适用。注册规则控制未来的 `sbx mcp add` 操作。使用时规则控制已注册或加载的服务器的工具调用、内置网关工具、资源读取和提示检索。

将此参考与[组织 MCP 访问策略](/ai/governance/organization/policies/mcp)一起使用以了解常见策略模式。有关 Cedar 语言，请参阅 [Cedar 文档](https://docs.cedarpolicy.com/)。

## 评估模型

Cedar 根据主体、操作、资源和上下文评估 MCP 请求。对于 Docker MCP 策略，策略范围提供主体。针对操作、资源和上下文编写策略。引用主体属性的子句（如 `principal in ...`、`principal.role` 或 `principal.tenant`）不匹配。

受治理 MCP 活动默认拒绝。请求被阻止，除非匹配的 `permit` 允许它。匹配的 `forbid` 覆盖任何 `permit`，包括带有 `@requireApproval` 注释的 permit。

有关 Docker 沙盒何时为用户评估 MCP 策略的详细信息，请参阅 [MCP 策略适用的位置](/ai/governance/organization/policies/mcp#where-mcp-policy-applies)。

无操作 `permit` 匹配到达 Cedar 评估的每个 MCP 操作：

```plaintext
permit (principal, action, resource);
```

## 操作

| 操作              | 管理                     | 说明                                                                                                          |
| ------------------- | --------------------------- | -------------------------------------------------------------------------------------------------------------- |
| `register`          | MCP 服务器注册     | 服务器注册需要显式 `permit`。使用服务器属性限定注册范围。                   |
| `invokeTool`        | MCP 工具调用              | 大多数工具访问策略针对此操作。                                                                  |
| `invokePrimordial`  | 内置网关工具调用 | 适用于内置网关工具，如 `mcp-exec`、`mcp-add`、`code-mode` 和 OAuth 授权助手。 |
| `readResource`      | MCP 资源读取          | 规则匹配 `MCP::Resource` 和 `resource.uri`。                                                |
| `getPrompt`         | MCP 提示检索        | 规则匹配 `MCP::Prompt` 和 `resource.name`。                                                 |
| `listTools`         | MCP 工具列表            | 在架构中定义但不受 Cedar 控制。工具列表可以包含调用时被拒绝的工具。               |
| `listResources`     | MCP 资源列表        | 在架构中定义但不受 Cedar 控制。资源列表可以包含被策略拒绝的资源。           |
| `subscribeResource` | MCP 资源订阅   | 在架构中定义但不受 Cedar 控制。                                                                     |

## 资源

使用 MCP 实体类型和请求的属性匹配资源。

| 实体            | 匹配方式                 | 说明                                                                                                            |
| ----------------- | -------------------------- | -------------------------------------------------------------------------------------------------------------------------------- |
| `MCP::Server`     | 注册的服务器名称     | 规范服务器身份是 `resource.identityURL` 属性，而不是实体 ID。                                        |
| `MCP::Tool`       | 裸工具名称             | 使用 `resource.name`。不包括显示前缀。裸名称匹配适用于公开具有该名称的工具的每个服务器。 |
| `MCP::Resource`   | 资源 URI               | 使用 `resource.uri`。                                                                                              |
| `MCP::Prompt`     | 提示名称                | 使用 `resource.name`。                                                                                             |
| `MCP::Primordial` | 内置网关工具名称 | 使用实体引用匹配特定的内置网关工具。                                                                 |

示例：

```plaintext
resource in MCP::Server::"notion"
resource.name == "move_file"
resource.uri like "*/docs/*"
resource in MCP::Primordial::"code-mode"
```

## 资源属性

工具注释属性来自 MCP 工具注释或目录元数据，是建议性的。

| 属性                  | 适用于        | 说明                                                                                                                                                 |
| -------------------------- | ----------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------- |
| `resource.name`            | 工具和提示 | 对于工具，这是裸工具名称，而不是显示前缀名称。                                                                   |
| `resource.uri`             | 资源         | 与字符串运算符（如 `like`）一起使用。                                                                                                             |
| `resource.readOnly`        | 工具             | 当工具不声明时默认为 `false`。                                                                                                   |
| `resource.destructive`     | 工具             | 当工具不声明时默认为 `true`。                                                                                                    |
| `resource.idempotent`      | 工具             | 当工具不声明时默认为 `false`。                                                                                                   |
| `resource.openWorld`       | 工具             | 当工具不声明时默认为 `true`。                                                                                                    |
| `resource.type`            | 服务器           | 用于服务器注册规则。有关更多详细信息，请参阅[服务器类型值](#server-type-values)。                                                                     |
| `resource.identityURL`     | 服务器           | 规范服务器身份。值取决于注册类型。有关更多详细信息，请参阅[服务器身份值](#server-identity-values)。                         |
| `resource.requiresOAuth`   | 服务器           | 用于服务器注册规则。                                                                                                                    |
| `resource.requiresNetwork` | 服务器           | 用于服务器注册规则。                                                                                                                    |
| `resource.command`         | 服务器           | 本地 stdio 服务器命令（如 `npx` 或 `docker`，如果可用）。对于远程服务器和不包含命令详细信息的注册为空。 |
| `resource.args`            | 服务器           | 本地 stdio 服务器参数（如果可用）。这是一个集合，因此 `.contains()` 可以匹配值。当没有命令详细信息可用时为空。           |

对字符串属性使用 `like`。在 Cedar 中，`like` 使用 `*` 作为通配符，匹配完整字符串，将 `?` 视为字面字符，将 `\*` 视为字面星号。

仅对集合属性（如 `resource.args`）使用 `.contains()`。对字符串属性使用 `like`。

### 服务器类型值 {#server-type-values}

通过 MCP 网关的注册使用这些值：

- `local-stdio`：主机运行的 stdio 服务器。这包括显式命令和使用 `--local` 从元数据解析的 OCI 打包 stdio 服务器。
- `container-stdio`：不使用 `--local` 从元数据解析的 OCI 打包服务器。此值可以出现在 `register` 决策中，但 MCP 网关无法附加或运行此服务器类型。
- `remote-dcr`：不需要 OAuth 或支持 OAuth 动态客户端注册的远程端点。
- `remote-no-dcr`：不支持动态客户端注册的远程 OAuth 端点。

### 服务器身份值 {#server-identity-values}

对于远程服务器，`resource.identityURL` 是端点 URL。对于显式本地命令，它是主机上解析的可执行文件路径。对于 `--local` 元数据注册，它是 `local://stdio/<name>`，而不是注册表或清单 URL。

## 上下文字段

| 字段                  | 说明                                                                                                                                       |
| ---------------------- | ------------------------------------------------------------------------------------------------------------------------------------------- |
| `context.request_time` | 为工具调用、内置网关工具调用、资源读取和提示检索绑定。注册请求不包含它。            |
| `context.args`         | 由网关评估的 `invokeTool` 和 `invokePrimordial` 请求的参数。当参数作为 JSON 对象可用时存在。 |

以 `context.request_time` 为条件的注册 `permit` 不匹配，因此注册落入默认拒绝。

使用 `context has args` 和字段检查保护工具调用参数规则：

```plaintext
permit (principal, action == MCP::Action::"invokeTool", resource)
when {
  resource.name == "approve_expense" &&
  context has args &&
  context.args has amount &&
  context.args.amount <= 500
};
```

以缺失参数为条件的 `permit` 不匹配，因此请求落入默认拒绝。以缺失参数为条件的 `forbid` 不匹配，因此它不阻止请求。

只有对象形状的工具参数在 `context.args` 中表示。不支持或格式错误的参数被省略。

## 审批注释

在 `permit` 语句上使用 `@requireApproval("reason")` 以在匹配请求运行之前通过 MCP 引出要求会话内确认：

```plaintext
@requireApproval("write tool call")
permit (principal, action == MCP::Action::"invokeTool", resource)
when { resource.readOnly == false };
```

当请求匹配带注释的 `permit` 且没有 `forbid` 覆盖它时，策略引擎返回需要审批的结果。注释字符串显示为引出原因。需要审批的结果优先于正常 `permit`。匹配的 `forbid` 拒绝请求而不引出。

有关请求流程和信任模型，请参阅[使用 MCP 引出要求确认](/ai/governance/organization/policies/mcp#require-confirmation-with-mcp-elicitation)。

审批需要可以向用户呈现 MCP 引出请求的客户端会话。如果请求无法呈现以供审批，请求被拒绝。审批是会话内确认，而不是带外审批工作流程。每个确认适用于一个授权请求。客户端确认后，网关使用审批摘要重新评估请求。

`sbx mcp add` 无法呈现引出请求。因此，带有 `@requireApproval` 的注册 permit 会导致拒绝。

只有确切的注释名称 `@requireApproval` 适用审批行为。其他注释名称（如 `@requireConsent` 或 `@requireConfirmation`）不要求审批。

## 限制

- 工具和资源列表操作不受 Cedar 控制。列表可以包含当沙盒尝试使用它们时策略拒绝的条目。
- 当执行上下文无法将 MCP 引出中继到发起客户端时，需要审批的请求被拒绝。这包括从 `code-mode` 内部发出的工具调用。
- 注册规则在服务器注册时评估。它们本身不删除现有注册或停止已加载的服务器。使用使用时规则（如 `invokeTool`、`readResource` 和 `getPrompt`）管理现有注册。
- 使用 `resource.command` 或 `resource.args` 的服务器命令和参数规则仅在解析的服务器注册包含本地 stdio 命令详细信息时适用。远程服务器和元数据解析的本地服务器这些属性的值可能为空。使用 `resource.type == "local-stdio"` 独立于命令详细信息匹配主机运行的服务器。
- 基于主体的规则不生效。使用组织和团队策略范围针对用户。
- MCP 策略不支持服务器组。单独引用服务器。
