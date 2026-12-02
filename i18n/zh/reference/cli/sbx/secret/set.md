---
title: sbx secret set
description: 创建或更新密钥
---

# sbx secret set

**描述：** 创建或更新密钥

**用法：** `sbx secret set [SERVICE] [flags]`

## 描述

创建或更新服务密钥或注册表凭据。

### 服务密钥

可用服务：anthropic、copilot、cursor、devin、droid、github、google、groq、mistral、nebius、openai、openrouter、xai

服务密钥默认全局应用。使用 --sandbox 将密钥限定于一个沙箱。省略 SERVICE 时，交互式提示选择它。

### 动态密钥

使用 --ref 或 --command 存储密钥源而非密钥值。sbx 在需要时在主机上解析源并根据 --refresh 策略缓存值。

--ref 支持 1Password op:// 引用和 AWS Secrets Manager ARN。必须安装并认证相应的 op 或 aws CLI。--command 运行 shell 命令并使用其标准输出作为密钥值。

命令密钥在验证和刷新期间从主机上的全新临时目录运行。主机临时目录必须是绝对路径，并且必须在可写沙箱挂载之外。相对引用如 ./helper 或 cat token 不再相对于项目或守护进程工作目录解析。在共享工作空间之外使用绝对助手路径。sbx 不会复制助手、检查其依赖项或限制其执行。助手及其加载的任何代码或配置必须保持在可写沙箱挂载之外。进入共享工作空间的显式路径和暴露主机配置或主机临时目录的广泛挂载仍然不安全，包括稍后添加到运行中沙箱的挂载。

### 注册表凭据

使用 --registry 存储容器注册表的拉取凭据。与服务密钥不同，注册表凭据默认仅限主机：

- 默认情况下，凭据用于主机上的模板和工具包拉取。它们从不注入沙箱。
- 使用 --all-sandboxes，凭据用于主机拉取并由代理注入每个新沙箱的注册表登录。凭据从不进入沙箱。
- 使用 --sandbox，凭据仅注入指定的沙箱。

使用 --password-stdin 读取密码或令牌。--token 和 --oauth 不支持与 --registry 一起使用。

对于 Bearer 认证端点使用不同主机名的注册表，使用 --registry-auth-endpoint 信任其精确的 HTTPS URL。

使用 --cloud：
为云沙箱存储服务密钥。省略 SERVICE 以交互方式选择。从标准输入读取值或传递 --token。现有密钥将被替换。使用 --sandbox 限制范围。OpenAI 和 Anthropic OAuth 密钥是账户范围的。
可用服务：anthropic、aws、cursor、droid、github、google、groq、mistral、nebius、openai、xai

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--all-sandboxes` |  | 将注册表凭据注入每个沙箱（需要 --registry） |
| `--command` |  | 使用命令的标准输出作为密钥值 |
| `-f`, `--force` |  | 覆盖现有的 API 密钥、OAuth 或注册表凭据而不确认 |
| `--no-verify` |  | 存储时跳过检查 --ref 或 --command 源 |
| `--oauth` |  | 启动 OAuth 流程并存储 OAuth 令牌（仅 openai/全局）使用 --cloud：openai 或 anthropic，仅存储在云中（从不在本地密钥引擎中） |
| `--password-stdin` |  | 从标准输入读取注册表密码或令牌（与 --registry 一起使用） |
| `--ref` |  | 使用 1Password op:// 引用或 AWS Secrets Manager ARN 作为密钥源 |
| `--refresh` |  | 密钥刷新策略：按需或在持续时间后（默认：55m） |
| `--registry` |  | 拉取凭据的注册表主机名（例如 ghcr.io） |
| `--registry-auth-endpoint` |  | 跨主机注册表领域的受信任 HTTPS 认证端点 |
| `--sandbox` |  | 将密钥限定于一个沙箱而非其默认范围 |
| `--show-error` |  | 如果初始检查失败则显示解析器标准错误（可能包含密钥） |
| `-t`, `--token` |  | 密钥值（不太安全：在 shell 历史中可见） |
| `--username` |  | 注册表用户名（与 --registry 一起使用；对于仅令牌认证则省略） |

## 全局选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--cloud` |  | 调度到 Docker Cloud Sandboxes API 而非本地 sandboxd（越来越多的命令支持此选项 - 运行 'sbx --cloud --help' 查看当前列表） |
| `-D`, `--debug` |  | 启用调试日志 |
| `--no-input` |  | 从不提示；需要回答的命令将失败并显示要运行的命令 |

## 示例

```console
# 全局存储 GitHub 令牌（可供所有沙箱使用）
sbx secret set github

# 为特定沙箱存储 OpenAI 密钥
sbx secret set openai --sandbox my-sandbox

# 通过标准输入的非交互式（例如，从密钥管理器或环境变量）
echo "$ANTHROPIC_API_KEY" | sbx secret set anthropic

# 启动 OpenAI OAuth 流程并存储全局 OAuth 令牌
sbx secret set openai --oauth

# 在使用时解析 1Password 引用（需要已认证的 op CLI）
sbx secret set anthropic --ref 'op://Private/Anthropic/api-key'

# 在使用时解析 AWS Secrets Manager ARN（需要已认证的 aws CLI）
sbx secret set anthropic --ref 'arn:aws:secretsmanager:us-west-2:123456789012:secret:anthropic-api-key'

# 使用任意命令解析密钥
sbx secret set github --command 'gh auth token'

# 注册表：仅主机（模板/工具包拉取，不注入沙箱）
gh auth token | sbx secret set --registry ghcr.io --password-stdin

# 注册表：主机拉取 + 注入每个新沙箱
gh auth token | sbx secret set --all-sandboxes --registry ghcr.io --password-stdin

# 注册表：仅特定沙箱
gh auth token | sbx secret set --sandbox my-sandbox --registry ghcr.io --password-stdin

# 带有跨主机认证端点的自托管注册表
echo "$GITLAB_PAT" | sbx secret set --all-sandboxes \
--registry registry.example.com --username "$GITLAB_USER" \
--registry-auth-endpoint https://gitlab.example.com/jwt/auth \
--password-stdin

sbx --cloud secret set github --sandbox my-sandbox
sbx --cloud secret set openai --oauth
```
