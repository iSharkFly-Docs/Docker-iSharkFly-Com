---
title: 将存储的密钥放入沙箱
description: 存储一次凭据，然后在创建沙箱时传递其资源名称，以便沙箱以附加该密钥启动。
---

# 将存储的密钥放入沙箱

让代理访问其提供商，而无需将真实凭据放在其命令参数或源文件中。存储一次凭据，然后在创建每个沙箱时附加其密钥名称。

从[经过身份验证的客户端](/ai/sandboxes-api/cookbook/connect-to-cloud-with-a-bearer-token)开始。从该提供商获取提供商凭据，并从您的应用程序的密钥管理器中读取它。对于 Claude Code，使用 Anthropic API 密钥和服务类型 `anthropic`；Docker 登录令牌不是 Anthropic 密钥。

## 存储提供商凭据 {#1-store-the-provider-credential}

提供显示名称、服务类型、令牌值和幂等性密钥。保存返回的密钥名称。响应包含元数据，永远不会包含存储的令牌。

选择与工作负载提供商匹配的服务类型。一个提供商的令牌不会验证另一个代理。

<Tabs :tabs="[{label:'TypeScript',value:'TypeScript'}]">

<TabItem value="TypeScript">

```typescript
return client.secrets.create(
  { displayName: name, serviceType, token: { value: token } },
  { idempotencyKey: requestId },
);
```

<details>
<summary>完整 TypeScript 示例：credinject/store.ts</summary>

```typescript
import type { Sandboxes } from '@docker/sandboxes';

export async function storeSecret(
  client: Sandboxes,
  name: string,
  serviceType: string,
  token: string,
  requestId: string,
) {
  return client.secrets.create(
    { displayName: name, serviceType, token: { value: token } },
    { idempotencyKey: requestId },
  );
}
```

</details>

</TabItem>

</Tabs>

## 在创建时附加密钥 {#2-attach-the-secret-at-creation}

将密钥名称放在沙箱的存储选项中。此示例使用托管镜像；[启动命名 kit](/ai/sandboxes-api/cookbook/add-tools-with-kits) 时可以传递相同的存储选项。

在创建沙箱时附加密钥，在启动代理之前。传递密钥的显示名称而不是其资源名称将不会选择它。将真实令牌保留在存储步骤的客户端而不是在环境变量中复制它。

示例等待沙箱运行后 SDK 返回一个句柄。使用该句柄运行代理。要稍后替换或删除凭据，请按照[管理云密钥](/ai/sandboxes-api/cookbook/manage-cloud-secrets)进行操作。

<Tabs :tabs="[{label:'TypeScript',value:'TypeScript'}]">

<TabItem value="TypeScript">

```typescript
const sandbox = await client.create(
  { displayName: name, image, storage: { secrets: secretNames } },
  { timeoutMs: 300_000, idempotencyKey: requestId },
);
return sandbox.waitUntilRunning();
```

<details>
<summary>完整 TypeScript 示例：credinject/attach.ts</summary>

```typescript
import type { Sandboxes } from '@docker/sandboxes';

export async function createWithSecrets(
  client: Sandboxes,
  name: string,
  image: string,
  secretNames: string[],
  requestId: string,
) {
  const sandbox = await client.create(
    { displayName: name, image, storage: { secrets: secretNames } },
    { timeoutMs: 300_000, idempotencyKey: requestId },
  );
  return sandbox.waitUntilRunning();
}
```

</details>

</TabItem>

</Tabs>
