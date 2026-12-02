---
title: 云代理身份验证
description: 为代理配置云特定的 API 密钥和 OpenAI OAuth 凭据，无需在云沙箱文件系统中存储凭据。
---

# 云代理身份验证

云代理使用云密钥存储中的凭据进行身份验证。在启动代理之前设置这些凭据，以便身份验证不依赖于存储在沙箱内的文件。

## 使用云密钥存储

以下密钥接口是相互独立的：

- `sbx secret` 管理本地沙箱的密钥
- `sbx --cloud secret` 管理由 CLI 创建的云沙箱的密钥
- Docker 代理平台通过其 Web 界面管理自己的密钥名称

通过一个接口创建的凭据无法通过其他接口使用。在启动云沙箱之前，使用以下方法之一配置云凭据。

## 选择身份验证方法

对于 Claude Code，使用 Anthropic API 密钥。对于 Codex，使用 OpenAI API 密钥或账户范围的 OpenAI OAuth 凭据。

使用相应的命令配置您的代理：

| 代理或提供商 | 推荐命令 | 身份验证 |
| --- | --- | --- |
| Claude Code | `sbx --cloud secret set anthropic` | 提示输入 Anthropic API 密钥 |
| 使用 OpenAI OAuth 的 Codex | `sbx --cloud secret set openai --oauth` | 打开 OpenAI OAuth 流程并将生成的凭据存储在账户范围内 |
| 服务 API 密钥 | `sbx --cloud secret set <service>` | 提示输入 API 密钥或令牌 |

对于 Codex，您可以使用账户范围的 OpenAI OAuth，或使用 `sbx --cloud secret set openai` 存储 OpenAI API 密钥。

存储 Anthropic API 密钥后，启动 Claude Code：

```console
$ sbx --cloud run claude --name cloud-project
```

## 将凭据保持在沙箱文件系统之外

使用 `sbx --cloud secret` 配置的凭据保留在云密钥存储中，位于沙箱文件系统之外。

代理的交互式登录可能会在沙箱内写入凭据。这些文件可能会被包含在模板和 `sbx move` 快照中。如果您在代理内部登录过，请按照提供商的退出指南操作，并在捕获或移动沙箱之前删除这些凭据。

## 设置凭据范围

凭据默认使用账户范围。账户范围的凭据可供 Docker 账户中的云沙箱使用：

```console
$ sbx --cloud secret set github
```

通过名称将 API 密钥或令牌限定到一个沙箱：

```console
$ sbx --cloud secret set openai --sandbox cloud-project
```

对于同一服务，沙箱范围的密钥优先于账户范围的密钥。在创建沙箱之前设置它，以便 CLI 可以在沙箱启动时包含它。OAuth 凭据不能使用沙箱范围。

## 服务标识符

下表显示了[本地沙箱内置服务文档](/ai/sandboxes/configuration/credentials#built-in-services)中云密钥的支持情况：

| 服务 | 云密钥身份验证 |
| --- | --- |
| `anthropic` | API 密钥 |
| `cursor` | API 密钥 |
| `droid` | API 密钥；不支持云管理的 OAuth |
| `github` | 令牌 |
| `google` | API 密钥 |
| `groq` | API 密钥 |
| `mistral` | API 密钥 |
| `nebius` | API 密钥 |
| `openai` | API 密钥或 OAuth |
| `openrouter` | 使用[自定义密钥](#configure-a-custom-secret) |
| `xai` | API 密钥 |

要配置支持的服务，运行 `sbx --cloud secret set <service>`。对于 OpenAI OAuth，添加 `--oauth` 并使用账户范围。

对于其他服务，配置[自定义密钥](#configure-a-custom-secret)。

云密钥命令不支持注册表凭据或动态 `--ref` 和 `--command` 解析器。[环境文件](/ai/sandboxes/configuration/environment-files#secrets)可以使用 `snapshot: true` 一次性解析主机命令或保管库引用，并将结果作为字面云密钥上传。

## 配置自定义密钥

对于不是内置服务的 API，使用 `set-custom`：

```console
$ sbx --cloud secret set-custom --name project-api \
    --host api.example.com --env PROJECT_API_TOKEN
```

该命令会提示输入值。使用此密钥的沙箱会在 `PROJECT_API_TOKEN` 中收到一个占位符。云代理会在发往 `api.example.com` 的请求上设置 `Authorization: Bearer <secret>`。与本地自定义密钥不同，云注入根据目标主机设置头部，无需请求中有匹配的占位符。

要从标准输入读取值而不是提示，请在主机环境中设置 `PROJECT_API_TOKEN` 并使用 `--value-stdin` 管道传递：

```console
$ printf '%s' "$PROJECT_API_TOKEN" | sbx --cloud secret set-custom \
    --name project-api --host api.example.com --env PROJECT_API_TOKEN \
    --value-stdin
```

这可以防止值出现在 `sbx` 命令参数中。`--value-stdin` 不能与 `--value` 或 `--token` 组合使用。

使用 `--header` 选择其他头部。当您指定头部时，默认值是原始密钥。使用 `--format` 加一个 `%s` 占位符来添加前缀，例如 `--header Authorization --format 'Bearer %s'`。

每个 `--host` 必须是精确的 DNS 名称，不带方案、端口或路径。重复该标志以指定多个主机。不支持 IP 地址和通配符。添加 `--sandbox cloud-project` 将密钥限定到该沙箱，并在创建沙箱之前设置它。自定义密钥名称不能与内置服务名称匹配。

## 列出和删除凭据

列出云密钥元数据，不显示值：

```console
$ sbx --cloud secret ls
```

从匹配的范围中删除凭据：

```console
$ sbx --cloud secret rm github
$ sbx --cloud secret rm openai --sandbox cloud-project
$ sbx --cloud secret rm project-api
```

自定义密钥也可以通过其服务的主机删除，使用 `sbx --cloud secret rm --host api.example.com`。删除会要求确认。在脚本中使用 `--force`。云模式不支持一次删除所有密钥的操作。
