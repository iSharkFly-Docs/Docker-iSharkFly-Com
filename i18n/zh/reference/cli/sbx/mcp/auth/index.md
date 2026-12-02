---
title: sbx mcp auth
description: 授权 MCP 服务器
---

# sbx mcp auth

**描述：** 授权 MCP 服务器

**用法：** `sbx mcp auth [SERVER] [flags]`

## 描述

使用 OAuth 授权已注册的 MCP 服务器。

使用本地网关或服务器注册中的 OAuth 覆盖时，凭据存储在本地。否则，托管的 MCP 控制平面管理它们。

托管操作使用来自 'sbx login' 的 Docker Hub 账户。控制平面派生用户和租户身份；它们不会在请求体中发送。

运行 'sbx mcp auth &lt;server>' 授权或重新授权一个服务器，即使它已经有存储的凭据。

使用 'sbx mcp auth status' 在不启动 OAuth 的情况下检查凭据状态，使用 'sbx mcp auth rm' 移除凭据而不移除本地 MCP 服务器注册。

传递 --scope（可重复）为此次运行授权特定的范围集，覆盖 'sbx mcp add' 时记录的默认值。优先级是 --no-scope > 显式 --scope > 记录的默认值 > 资源说它需要的范围集（来自其 RFC 9728 元数据或其 WWW-Authenticate 挑战）> 宣传的 openid、email、profile 和 offline_access 中的任何一个。其他宣传的范围从此回退中排除。如果没有选择范围，则省略 scope 参数，以便授权服务器可以应用其自己的默认授权。

因此，发布必需集的资源会在没有任何标志的情况下请求它，同意块将该集标记为派生而非选择。传递 --no-scope 抑制所有范围回退并请求服务器的默认授权。

使用记录的默认值或资源范围时，如果授权服务器宣传 offline_access，sbx 也会请求它，允许刷新令牌。此命令上的显式 --scope 仅请求该集，不添加 offline_access。

您选择的范围会根据授权服务器的 RFC 8414 scopes_supported 和资源的 RFC 9728 元数据进行检查。两者都不存在的范围会打印警告但仍会被请求。如果两个文档都不发布范围，则按原样接受请求。
成员资格不是承诺：scopes_supported 是服务器支持的，而不是它将授予此客户端的，因此宣传的范围仍可能在同意时被拒绝。在本地数据平面模式下，拒绝会打印请求的集、宣传的集、服务器命名的范围和更窄的重试命令；托管控制平面仅报告授权失败或超时。

对于现有或刚完成的授权，授予的集 — 授权服务器实际交付的 — 与状态一起报告。授权服务器可能授予的比请求的少；当它根本不重述任何集时，RFC 6749 §5.1 使其成为请求的集。

范围值可以是 URN 形式（urn:ietf:params:oauth:scope:mail）或 URL 形式（https://www.fastmail.com/dev/mcp）；两者都不需要引号。

## 命令

| 命令 | 描述 |
|---------|-------------|
| [`sbx mcp auth rm`](/reference/cli/sbx/mcp/auth/rm) | 移除 MCP 服务器 OAuth 凭据 |
| [`sbx mcp auth status`](/reference/cli/sbx/mcp/auth/status) | 显示 MCP 服务器 OAuth 状态 |

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--all` |  | 应用于所有已注册的 OAuth 服务器 |
| `--format` | `text` | 输出格式："text" 或 "json" |
| `--json` |  | 以 JSON 格式输出 |
| `--no-scope` |  | 此次运行不请求任何范围，以便授权服务器应用其自己的默认授权。抑制记录的、必需的和 OIDC 回退范围；不能与 --scope 组合 |
| `--scope` |  | 此次运行授权的 OAuth 范围（可重复；覆盖记录的默认值；未识别的范围会警告但仍会被请求）。没有 --scope 且没有记录的默认值时，请求资源本身所需的范围集；没有这些时，请求宣传的 openid、email、profile 和 offline_access 中的任何一个；其他宣传的范围从此回退中排除 |
| `-v`, `--verbose` |  | 打印授权轮询进度 |

## 全局选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--cloud` |  | 调度到 Docker Cloud Sandboxes API 而非本地 sandboxd（越来越多的命令支持此选项 - 运行 'sbx --cloud --help' 查看当前列表） |
| `-D`, `--debug` |  | 启用调试日志 |
| `--no-input` |  | 从不提示；需要回答的命令将失败并显示要运行的命令 |

## 示例

```console
sbx mcp auth status --all
sbx mcp auth status notion
sbx mcp auth rm --all
sbx mcp auth rm notion
sbx mcp auth --all
sbx mcp auth notion
sbx mcp auth notion --scope read --scope write
sbx mcp auth notion --no-scope
```
