---
title: 注册和管理镜像
description: 向 Cloud Sandboxes 注册镜像，获取推送其内容的目标，检查何时准备就绪，列出您的镜像，并删除不再需要的镜像。
---

# 注册和管理镜像

通过向 Docker Cloud Sandboxes 注册镜像来跨沙箱重用它。注册创建镜像记录和临时上传目标。您必须使用 OCI 兼容的仓库客户端单独推送镜像内容。

从[经过身份验证的客户端](/ai/sandboxes-api/cookbook/connect-to-cloud-with-a-bearer-token)和已构建的镜像开始。如果您已经在仓库中有镜像，请[直接运行它](/ai/sandboxes-api/cookbook/run-your-own-container-image)。

## 注册上传目标 {#1-register-an-upload-destination}

选择显示名称、启动命令、CPU 和内存首选项以及幂等性密钥。返回的镜像包括其资源名称和推送目标。

使用目标的仓库引用和临时凭据来推送您的镜像。将该凭据保密并在过期之前完成。保存初始响应中的目标：后续镜像读取不会颁发替换上传凭据。

此示例注册目标。它不构建或推送镜像内容。

<Tabs :tabs="[{label:'TypeScript',value:'TypeScript'}]">

<TabItem value="TypeScript">

```typescript
return client.images.create(
  { displayName: name, fromImage: { resources }, startCmd },
  { idempotencyKey: requestId },
);
```

<details>
<summary>完整 TypeScript 示例：images/create.ts</summary>

```typescript
import type {
  ClientImagesCreateOptions,
  Sandboxes,
} from '@docker/sandboxes';

export async function createImage(
  client: Sandboxes,
  name: string,
  startCmd: string[],
  resources: Extract<
    ClientImagesCreateOptions,
    { fromImage: unknown }
  >['fromImage']['resources'],
  requestId: string,
) {
  return client.images.create(
    { displayName: name, fromImage: { resources }, startCmd },
    { idempotencyKey: requestId },
  );
}
```

</details>

</TabItem>

</Tabs>

## 检查准备状态 {#2-check-preparation-status}

推送完成后，通过其资源名称读取镜像。`COMPLETED` 状态意味着它可以使用了。`WAITING_FOR_PUSH` 意味着内容尚未到达，`PREPARING` 意味着准备正在进行中，`FAILED` 包括失败详细信息。

示例执行一次读取。如果准备仍在进行中，请使用延迟和截止日期重复读取。重复创建会注册另一个镜像而不是推进这个。

<Tabs :tabs="[{label:'TypeScript',value:'TypeScript'}]">

<TabItem value="TypeScript">

```typescript
return client.images.get(name);
```

<details>
<summary>完整 TypeScript 示例：images/ready.ts</summary>

```typescript
import type { Sandboxes } from '@docker/sandboxes';

export async function getImage(client: Sandboxes, name: string) {
  return client.images.get(name);
}
```

</details>

</TabItem>

</Tabs>

## 查找已注册的镜像 {#3-find-registered-images}

使用可选过滤器列出镜像，例如 `status=completed`。示例跟随所有页面。列表条目是摘要；当您需要其完整记录时，通过名称获取镜像。

<Tabs :tabs="[{label:'TypeScript',value:'TypeScript'}]">

<TabItem value="TypeScript">

```typescript
return client.images.all({ filter }).collect();
```

<details>
<summary>完整 TypeScript 示例：images/list.ts</summary>

```typescript
import type { Sandboxes } from '@docker/sandboxes';

export async function listImages(client: Sandboxes, filter: string) {
  return client.images.all({ filter }).collect();
}
```

</details>

</TabItem>

</Tabs>

## 删除镜像 {#4-remove-an-image}

读取镜像并通过其句柄删除。SDK 提供其名称和版本以防止删除您尚未读取的较新记录。

保留未来沙箱创建仍然依赖的镜像。删除已不存在的镜像对于清理是安全的。

<Tabs :tabs="[{label:'TypeScript',value:'TypeScript'}]">

<TabItem value="TypeScript">

```typescript
await image.delete();
```

<details>
<summary>完整 TypeScript 示例：images/delete.ts</summary>

```typescript
import type { Image } from '@docker/sandboxes';

export async function deleteImage(image: Image) {
  await image.delete();
}
```

</details>

</TabItem>

</Tabs>
