---
title: 管理云密钥
description: 将令牌存储为存储的密钥，列出您密钥的元数据，替换令牌，并删除密钥。
---

# 管理云密钥

将工作负载凭据与应用程序代码分开存储。密钥读取仅返回元数据，因此如果您在其他地方需要原始凭据，请将其保留在您的密钥管理器中。

使用[经过身份验证的客户端](/ai/sandboxes-api/cookbook/connect-to-cloud-with-a-bearer-token)。这些示例为命名服务存储令牌。有关让 kit 访问该令牌的说明，请参阅[将存储的密钥放入沙箱](/ai/sandboxes-api/cookbook/get-a-stored-secret-into-a-sandbox)。

## 创建密钥 {#1-create-a-secret}

传递显示名称、服务类型、令牌值和幂等性密钥。保存返回的资源名称以供附加和将来的更新。不要记录请求或令牌。

<Tabs :tabs="[{label:'TypeScript',value:'TypeScript'}]">

<TabItem value="TypeScript">

```typescript
return client.secrets.create(
  { displayName: name, serviceType, token: { value: token } },
  { idempotencyKey: requestId },
);
```

<details>
<summary>完整 TypeScript 示例：secrets/create.ts</summary>

```typescript
import type { Sandboxes } from '@docker/sandboxes';

export async function createSecret(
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

## 列出存储的凭据 {#2-list-stored-credentials}

列出密钥元数据以按名称或标签查找凭据。示例跟随每一页。列表不会泄露密钥值。

将密钥附加到沙箱时使用资源名称，而不是显示名称。

<Tabs :tabs="[{label:'TypeScript',value:'TypeScript'}]">

<TabItem value="TypeScript">

```typescript
return client.secrets.all().collect();
```

<details>
<summary>完整 TypeScript 示例：secrets/list.ts</summary>

```typescript
import type { Sandboxes } from '@docker/sandboxes';

export async function listSecrets(client: Sandboxes) {
  return client.secrets.all().collect();
}
```

</details>

</TabItem>

</Tabs>

## 轮换凭据 {#3-rotate-the-credential}

读取现有密钥，然后通过句柄使用替换值和服务类型更新它。句柄携带它读取的版本，以便检测到中间的更改。

更新替换记录的可写内容。再次发送服务类型而不是假设省略的值被保留。保留返回的元数据以供后续操作。

如果另一个写入者更改了密钥，请再次读取它并决定是否应用您的替换。不要静默覆盖另一个轮换。

<Tabs :tabs="[{label:'TypeScript',value:'TypeScript'}]">

<TabItem value="TypeScript">

```typescript
return secret.update(
  { serviceType, token: { value: token } },
  { idempotencyKey: requestId },
);
```

<details>
<summary>完整 TypeScript 示例：secrets/update.ts</summary>

```typescript
import type { Secret } from '@docker/sandboxes';

export async function updateSecret(
  secret: Secret,
  serviceType: string,
  token: string,
  requestId: string,
) {
  return secret.update(
    { serviceType, token: { value: token } },
    { idempotencyKey: requestId },
  );
}
```

</details>

</TabItem>

</Tabs>

## 删除密钥 {#4-delete-a-secret}

当没有工作负载需要该凭据时，通过密钥句柄删除。删除已不存在的密钥对于重复清理是安全的。

删除存储的密钥不能替代向其提供商撤销泄露的凭据。在启动新工作负载之前撤销受损的凭据并替换它们。

<Tabs :tabs="[{label:'TypeScript',value:'TypeScript'}]">

<TabItem value="TypeScript">

```typescript
await secret.delete();
```

<details>
<summary>完整 TypeScript 示例：secrets/delete.ts</summary>

```typescript
import type { Secret } from '@docker/sandboxes';

export async function deleteSecret(secret: Secret) {
  await secret.delete();
}
```

</details>

</TabItem>

</Tabs>
