---
title: 附加持久存储
description: 创建卷，将其挂载到新沙箱中以便其数据比沙箱存在更久，并在不再需要时删除卷。
---

# 附加持久存储

通过挂载持久卷来在沙箱删除后保留项目数据。卷是独立资源：删除沙箱不会删除卷。

从[经过身份验证的客户端](/ai/sandboxes-api/cookbook/connect-to-cloud-with-a-bearer-token)、来自[注册和管理镜像](/ai/sandboxes-api/cookbook/register-and-manage-an-image)的托管镜像以及绝对挂载路径（如 `/workspace/data`）开始。

## 创建卷 {#1-create-a-volume}

选择显示名称和创建请求的幂等性密钥。保存返回的卷名称，如 `volumes/…`。该名称在后续请求中标识卷；其显示名称只是一个标签。

<Tabs :tabs="[{label:'TypeScript',value:'TypeScript'}]">

<TabItem value="TypeScript">

```typescript
return client.volumes.create(
  { displayName: name },
  { idempotencyKey: requestId },
);
```

<details>
<summary>完整 TypeScript 示例：volumes/create.ts</summary>

```typescript
import type { Sandboxes } from '@docker/sandboxes';

export async function createVolume(
  client: Sandboxes,
  name: string,
  requestId: string,
) {
  return client.volumes.create(
    { displayName: name },
    { idempotencyKey: requestId },
  );
}
```

</details>

</TabItem>

</Tabs>

## 在新沙箱中挂载它 {#2-mount-it-in-a-new-sandbox}

创建沙箱时提供卷名称和目标路径。示例接受卷名称到挂载路径的映射并等待沙箱运行。对于 Cloud Sandboxes，提供一个条目并使用独占附加。必须为您的账户启用卷访问；内存快照镜像不支持卷附加。

附加属于沙箱的创建设置。要将卷挂载到其他位置，请使用附加创建另一个沙箱。使用独占附加时，在将卷附加到另一个沙箱之前释放第一个沙箱。避免重叠的挂载路径。

在挂载路径下写入文件，删除沙箱，然后将卷附加到新沙箱以再次读取它。挂载之外的文件保留在沙箱自己的磁盘上。

<Tabs :tabs="[{label:'TypeScript',value:'TypeScript'}]">

<TabItem value="TypeScript">

```typescript
const sandbox = await client.create(
  {
    displayName: name,
    image,
    storage: {
      volumes: [...mountPaths].map(([volume, target]) => ({
        volume,
        target,
      })),
    },
  },
  { timeoutMs: 300_000, idempotencyKey: requestId },
);
return sandbox.waitUntilRunning();
```

<details>
<summary>完整 TypeScript 示例：volumes/attach.ts</summary>

```typescript
import type { Sandboxes } from '@docker/sandboxes';

export async function createWithVolumes(
  client: Sandboxes,
  name: string,
  image: string,
  mountPaths: Map<string, string>,
  requestId: string,
) {
  const sandbox = await client.create(
    {
      displayName: name,
      image,
      storage: {
        volumes: [...mountPaths].map(([volume, target]) => ({
          volume,
          target,
        })),
      },
    },
    { timeoutMs: 300_000, idempotencyKey: requestId },
  );
  return sandbox.waitUntilRunning();
}
```

</details>

</TabItem>

</Tabs>

## 删除卷 {#3-delete-the-volume}

首先删除使用该卷的沙箱，然后通过其句柄删除卷。如果服务报告它仍在使用中，请等待沙箱删除完成后再重试。

删除卷会永久删除其内容。复制出您需要保留的任何内容。

<Tabs :tabs="[{label:'TypeScript',value:'TypeScript'}]">

<TabItem value="TypeScript">

```typescript
await volume.delete();
```

<details>
<summary>完整 TypeScript 示例：volumes/delete.ts</summary>

```typescript
import type { Volume } from '@docker/sandboxes';

export async function deleteVolume(volume: Volume) {
  await volume.delete();
}
```

</details>

</TabItem>

</Tabs>
