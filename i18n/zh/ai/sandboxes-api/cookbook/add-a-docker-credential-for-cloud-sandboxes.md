---
title: 为云沙箱添加 Docker 凭据
description: 将 Docker OIDC 身份令牌交换为服务为您的沙箱存储的凭据。
---

# 为云沙箱添加 Docker 凭据

为需要 Docker 访问的工作负载存储 Docker 凭据。这与[登录您的应用程序](/ai/sandboxes-api/cookbook/connect-to-cloud-with-a-bearer-token)是分开的：应用程序的访问令牌验证 SDK 调用，而此交换为沙箱存储凭据。

您需要一个经过身份验证的客户端和一个用于相同身份的新 Docker OpenID Connect 身份令牌。示例接受该身份令牌；它不执行颁发它的登录。

## 交换令牌 {#1-exchange-the-token}

将身份令牌传递给身份集合。服务将生成的凭据存储为 `secrets/docker`，替换其先前的值。它不返回任何凭据材料。

将身份令牌视为一次性使用。如果您丢失了响应，请在重试之前获取新的身份令牌。永远不要记录任何一个令牌。

对于其他工作负载凭据，使用[存储的密钥](/ai/sandboxes-api/cookbook/get-a-stored-secret-into-a-sandbox)。对于需要调用 SDK 的自动化客户端，使用 [PAT 身份验证](/ai/sandboxes-api/cookbook/connect-to-cloud-with-a-bearer-token)而不是此交换。

<Tabs :tabs="[{label:'TypeScript',value:'TypeScript'}]">

<TabItem value="TypeScript">

```typescript
return client.identity.exchangeDockerCredential({ idToken });
```

<details>
<summary>完整 TypeScript 示例：credentials/exchange.ts</summary>

```typescript
import type { Sandboxes } from '@docker/sandboxes';

export async function exchangeDockerCredential(
  client: Sandboxes,
  idToken: string,
) {
  return client.identity.exchangeDockerCredential({ idToken });
}
```

</details>

</TabItem>

</Tabs>
