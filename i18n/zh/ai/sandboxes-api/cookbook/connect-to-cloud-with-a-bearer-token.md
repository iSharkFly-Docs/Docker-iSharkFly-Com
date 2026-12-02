---
title: 向 Docker 进行身份验证
description: 交互式登录、使用 Docker 个人访问令牌或从您的应用程序提供访问令牌。
---

# 向 Docker 进行身份验证

登录 Docker，以便您的应用程序可以创建和使用 Cloud Sandboxes。在开始之前，[安装 SDK](/ai/sandboxes-api/install) 并确保您的 Docker 账户有 Cloud Sandboxes 访问权限。

在自己运行示例时选择交互式登录。对于服务或 CI 作业，使用个人访问令牌 (PAT)。如果您的应用程序已经管理 Docker 访问令牌，请传递令牌或令牌提供者。

## 交互式登录 {#1-sign-in-interactively}

使用下面的函数调用 `const client = await login()`。它在您的终端中打印一个链接和一个代码。在浏览器中打开链接，输入代码，并使用您的 Docker 账户批准登录。

该函数等待登录完成后才返回您可以用来调用 API 的客户端。如果您拒绝登录或验证码过期，它会报告错误。再次运行程序以获取新代码。[完整程序](/ai/sandboxes-api/cookbook/run-a-complete-example)展示了如何登录和创建沙箱。

SDK 将您的登录详细信息保存在内存中，并在您的登录保持有效期间自动续期访问。除非您如下所述保存这些详细信息，否则在重新启动程序时需要再次登录。完成后调用 `await client.close()`。关闭客户端不会删除您的沙箱或让您退出 Docker。

您可以将相同的身份验证器传递给多个客户端以重用其登录。关闭一个客户端会让身份验证器对其他客户端仍然可用。

<Tabs :tabs="[{label:'TypeScript',value:'TypeScript'}]">

<TabItem value="TypeScript">

```typescript
export const login = async () => {
  const auth = oauth({
    onVerification: ({ verificationUri, userCode }) => {
      console.log(`Open ${verificationUri} and enter ${userCode}`);
    },
  });
  await auth.getAccessToken();
  return new Sandboxes({ auth });
};
```

<details>
<summary>完整 TypeScript 示例：cloudauth/login.ts</summary>

```typescript
import {
  fileOAuthCredentialStore,
  oauth,
  Sandboxes,
} from '@docker/sandboxes';

export const login = async () => {
  const auth = oauth({
    onVerification: ({ verificationUri, userCode }) => {
      console.log(`Open ${verificationUri} and enter ${userCode}`);
    },
  });
  await auth.getAccessToken();
  return new Sandboxes({ auth });
};

export async function loginWithSavedCredentials(path: string) {
  const storedAuth = oauth({
    store: fileOAuthCredentialStore({ path }),
    onVerification: ({ verificationUri, userCode }) => {
      console.log(`Open ${verificationUri} and enter ${userCode}`);
    },
  });
  await storedAuth.getAccessToken();
  return new Sandboxes({ auth: storedAuth });
}
```

</details>

</TabItem>

</Tabs>

## 可选：在运行之间保存凭据 {#2-optional-save-credentials-between-runs}

要在 Node.js 程序重新启动时重用您的登录，请展开上面的完整示例并使用 `await loginWithSavedCredentials(path)`。将 `path` 设置为您想要保存登录详细信息的文件。该函数在保存的详细信息仍然有效时使用它们，否则要求您再次登录，然后返回客户端。

文件存储在 Node.js 上适用于 macOS 和 Linux 等系统，但不适用于浏览器或 Windows。该文件未加密。将其保存在私有目录中，从源代码控制中排除它，不要在正在运行的程序之间共享它。要将登录详细信息保存在钥匙串或密钥管理器中，请使用 `load` 和 `save` 实现 `OAuthCredentialStore`。

当您的应用程序不再需要存储的凭据时，将其删除。您的应用程序负责该删除；关闭客户端不会删除文件或撤销凭据。

## 使用个人访问令牌 {#3-use-a-personal-access-token}

为您的应用程序将使用的 Docker 账户创建一个 [Docker 个人访问令牌](/security/access-tokens/)。通过您的应用程序的密钥管理器或环境提供您的 Docker 用户名和 PAT，然后将它们传递给 SDK 的 PAT 身份验证选项。

SDK 将 PAT 交换为短期访问令牌，并在需要时重复交换。将 PAT 作为 PAT 凭据提供，而不是作为访问令牌或 Authorization 头。撤销或过期的 PAT 需要替换凭据。

托管 OAuth 和 PAT 身份验证使用默认的 Docker 服务地址。当您需要覆盖该地址时，使用调用者提供的访问令牌或提供者。

您的 PAT 需要 `sandbox:use` 作用域。创建令牌时，选择 **Allow Cloud Sandboxes access**。同一令牌也可以具有仓库权限。在 `https://app.docker.com/accounts/[username]/settings/personal-access-tokens` 创建令牌。

将 PAT 保存在运行您的应用程序的机器上。不要将其放在沙箱的环境、源代码或日志中。

<Tabs :tabs="[{label:'TypeScript',value:'TypeScript'}]">

<TabItem value="TypeScript">

```typescript
return new Sandboxes({
  auth: pat({ username, personalAccessToken }),
});
```

<details>
<summary>完整 TypeScript 示例：cloudauth/pat.ts</summary>

```typescript
import { pat, Sandboxes } from '@docker/sandboxes';

export function connectWithPAT(
  username: string,
  personalAccessToken: string,
) {
  return new Sandboxes({
    auth: pat({ username, personalAccessToken }),
  });
}
```

</details>

</TabItem>

</Tabs>

## 提供访问令牌 {#4-supply-an-access-token}

如果您已经持有 Docker 访问令牌 JWT，将其作为客户端的访问令牌传递。SDK 将其作为 bearer 凭据发送。原始 PAT 不是访问令牌 JWT。

固定令牌没有刷新凭据。一旦过期，使用新令牌创建客户端，或使用下面的提供者选项。示例接受服务 URL 以供需要覆盖的应用程序使用；默认为 `https://connect.docker.com/sandboxes`。

<Tabs :tabs="[{label:'TypeScript',value:'TypeScript'}]">

<TabItem value="TypeScript">

```typescript
return new Sandboxes({
  baseUrl: endpoint,
  auth: bearer(accessToken),
});
```

<details>
<summary>完整 TypeScript 示例：cloudauth/connect.ts</summary>

```typescript
import { bearer, Sandboxes } from '@docker/sandboxes';

export function connectToCloud(endpoint: string, accessToken: string) {
  return new Sandboxes({
    baseUrl: endpoint,
    auth: bearer(accessToken),
  });
}
```

</details>

</TabItem>

</Tabs>

## 提供令牌提供者 {#5-supply-a-token-provider}

传递一个从您的凭据系统获取当前 Docker 访问令牌的回调。回调返回令牌字符串；您的应用程序负责其获取、存储和续期。不要返回过期的令牌。

每个客户端使用一个凭据源。SDK 不会自动读取 Docker 命令行工具保存的环境变量或凭据。

身份验证错误意味着凭据缺失、被拒绝或过期。再次登录或替换凭据。权限错误意味着账户无法执行请求的操作；在重试之前检查其 Cloud Sandboxes 访问权限和资源权限。

当您通过沙箱句柄运行命令或传输文件时，SDK 会获取限定于该沙箱的凭据。您不需要将账户令牌复制到第二个客户端。

Docker 登录与代理的提供商凭据是分开的。要让代理调用其模型提供商，请按照[在沙箱中使用密钥](/ai/sandboxes-api/cookbook/get-a-stored-secret-into-a-sandbox)进行操作。

接下来，[运行完整程序](/ai/sandboxes-api/cookbook/run-a-complete-example)，该程序登录并启动 kit。

<Tabs :tabs="[{label:'TypeScript',value:'TypeScript'}]">

<TabItem value="TypeScript">

```typescript
return new Sandboxes({
  auth: { getAccessToken: tokenProvider },
});
```

<details>
<summary>完整 TypeScript 示例：cloudauth/provider.ts</summary>

```typescript
import { Sandboxes, type Authenticator } from '@docker/sandboxes';

export function connectWithTokenProvider(
  tokenProvider: Authenticator['getAccessToken'],
) {
  return new Sandboxes({
    auth: { getAccessToken: tokenProvider },
  });
}
```

</details>

</TabItem>

</Tabs>
