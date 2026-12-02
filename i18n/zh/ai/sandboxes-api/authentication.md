---
title: 身份验证和授权
description: 使用个人访问令牌或浏览器登录验证对 Docker Sandboxes API 的请求，并了解您的应用程序需要哪些权限。
---

# 身份验证和授权

在交互式运行应用程序时使用浏览器登录，或在自动化场景中使用个人访问令牌 (PAT)。SDK 会获取短期访问令牌并根据需要续期。

您需要一个有效的 [Docker Agentic Platform 订阅](/agentic-platform/signup#activate-cloud-access)。
使用您订阅时使用的 Docker 账户进行身份验证。

## 通过浏览器登录

使用 OAuth 助手通过您的 Docker 账户登录：

```typescript
import { oauth, Sandboxes } from '@docker/sandboxes';

const auth = oauth({
  onVerification({ verificationUriComplete, verificationUri, userCode }) {
    console.log(`Open ${verificationUriComplete ?? verificationUri}`);
    console.log(`Verification code: ${userCode}`);
  },
});
await auth.getAccessToken();
const client = new Sandboxes({ auth });
```

打开打印的 URL 并完成登录。浏览器登录支持单点登录和双因素身份验证。`getAccessToken()` 调用会等待您完成后程序才会继续。

SDK 会将凭据保存在内存中，并在您的应用程序运行时刷新它们。使用默认配置，每次启动应用程序时都需要重新登录。SDK 登录与 `docker login` 和 `sbx login` 是分开的。

## 使用 PAT 进行自动化身份验证

在 CI 作业和无人值守应用程序中使用[个人访问令牌](/security/access-tokens/personal-access-tokens)。
创建令牌时，选择 **Allow Cloud Sandboxes access**。这将授予 `sandbox:use` 作用域。同一令牌也可以具有仓库权限，例如推送镜像和使用 Cloud Sandboxes。仅有仓库权限不会授予 Cloud Sandboxes 访问权限。

将您的 Docker ID 和 PAT 提供给 SDK。例如，从应用程序的环境中读取它们：

```typescript
import { pat, Sandboxes } from '@docker/sandboxes';

const username = process.env.DOCKER_ID;
const personalAccessToken = process.env.DOCKER_PAT;
if (!username || !personalAccessToken) {
  throw new Error('Set DOCKER_ID and DOCKER_PAT');
}

const client = new Sandboxes({
  auth: pat({ username, personalAccessToken }),
});
```

SDK 会将 PAT 交换为短期访问令牌，并在需要时重复交换。如果 PAT 无效或已被撤销，身份验证将失败。

将 PAT 存储在您的 CI 或应用程序的密钥存储中，并将其排除在源代码控制和日志之外。

## 验证代理

AI 代理除了您的 Docker 登录外，还需要其模型提供商的凭据。例如，Claude Code 可以使用 Anthropic API 密钥，Codex 可以使用 OpenAI API 密钥。

将提供商密钥存储为密钥，并在创建沙箱时附加它。例如，使用经过身份验证的 `client` 和 `providerKey` 中的 Anthropic API 密钥：

```typescript
const secret = await client.secrets.create({
  displayName: 'anthropic-key',
  serviceType: 'anthropic',
  token: { value: providerKey },
});

const sandbox = await client.kits.launchAndWait('claude', {
  storage: { secrets: [secret.name] },
});
```

密钥在代理运行之前附加。将密钥排除在命令参数、源文件和沙箱内的普通环境变量之外。

## 资源访问和权限

您的凭据决定您可以访问哪个账户的资源。云使用它们来识别账户，因此在请求中将可选的 `parent` 字段留空。

每个请求还会检查您是否有权对目标资源执行该操作。例如，创建沙箱需要 `sandboxesCreate`，读取它需要 `sandboxesRead`，删除它需要 `sandboxesDelete`。

账户权限还控制对可选功能的访问。请参阅[支持的云选项](/ai/sandboxes-api/concepts#choose-supported-cloud-options)。

## 验证直接 API 请求

如果您在不使用 SDK 的情况下调用 REST API，请在您的应用程序中获取和续期访问令牌。使用具有 `sandbox:use` 作用域的 Docker ID 和 PAT，通过 [Docker Hub 身份验证 API](https://docs.docker.com/reference/api/hub/latest/operations/AuthCreateAccessToken/) 进行交换：

```console
$ ACCESS_TOKEN=$(curl --silent --show-error --fail --request POST \
  --url https://hub.docker.com/v2/auth/token \
  --header "Content-Type: application/json" \
  --data '{"identifier":"<DOCKER_ID>","secret":"<PERSONAL_ACCESS_TOKEN>"}' \
  | jq -er '.access_token')
```

在调用 `https://connect.docker.com/sandboxes` 时，在 `Authorization` 头中发送返回的访问令牌：

```http
Authorization: Bearer <access_token>
```

Sandboxes API 接受交换返回的访问令牌，而不是 PAT 本身。

如果您管理访问令牌但使用 SDK 进行请求，请从 `@docker/sandboxes` 导入 `bearer` 并使用 `auth: bearer(accessToken)` 配置客户端。当前一个令牌过期时，使用新令牌创建客户端。

## 验证沙箱请求

当您使用沙箱的方法运行命令或传输文件时，SDK 会处理身份验证。它获取限定于该沙箱和操作的令牌，然后根据需要重用或续期令牌。

例如，运行命令需要 `sandboxesExec`，获取其令牌需要 `sandboxesCredential`。您的账户必须同时拥有这两个权限。

如果您直接调用沙箱端点，请使用为该沙箱颁发的令牌。不要将用于管理请求的 Docker Hub 令牌发送到沙箱端点。请参阅[管理和沙箱端点](/ai/sandboxes-api/concepts#management-and-sandbox-endpoints)。
