---
title: 克隆云沙箱
description: 读取正在运行的沙箱是如何配置的，然后使用相同的镜像和环境创建第二个沙箱。
---

# 克隆云沙箱

使用现有沙箱的选定设置创建另一个沙箱。此示例复制镜像源和环境，而不是沙箱的文件或正在运行的进程。对于已保存的文件系统或内存状态，请使用[快照](/ai/sandboxes-api/cookbook/snapshot-and-fork-a-sandbox)。

您需要一个[经过身份验证的客户端](/ai/sandboxes-api/cookbook/connect-to-cloud-with-a-bearer-token)、源沙箱的资源名称以及新沙箱的显示名称。

## 读取源配置 {#1-read-the-source-configuration}

获取源沙箱并检查其镜像和环境。在复制之前检查环境值；它们可能包含特定于原始作业的凭据或设置。

不要将完整响应视为创建请求。它包含只读状态和连接详细信息。

<Tabs :tabs="[{label:'TypeScript',value:'TypeScript'}]">

<TabItem value="TypeScript">

```typescript
const sandbox = await client.get(name);
return sandbox.core;
```

<details>
<summary>完整 TypeScript 示例：clone/inspect.ts</summary>

```typescript
import type { Sandboxes } from '@docker/sandboxes';

export async function inspectSandbox(client: Sandboxes, name: string) {
  const sandbox = await client.get(name);
  return sandbox.core;
}
```

</details>

</TabItem>

</Tabs>

## 创建新沙箱 {#2-create-a-fresh-sandbox}

示例复制镜像源和环境。对于仓库镜像，它还复制资源设置。它等待新沙箱运行。

调用返回新沙箱的句柄，准备好运行命令或传输文件。

这是有限的配置复制，不是完整的克隆。它不复制 kit、附加的策略、密钥、卷、文件或进程状态。仅复制的镜像可能无法重现 kit 的设置。对于重复的代理环境，使用您的应用程序保存的选项启动相同的[命名 kit](/ai/sandboxes-api/cookbook/add-tools-with-kits)。

在新沙箱中运行工作之前，附加所需的网络策略和凭据。源不变，两个沙箱都需要各自的清理。

<Tabs :tabs="[{label:'TypeScript',value:'TypeScript'}]">

<TabItem value="TypeScript">

```typescript
const copy = await client.create(
  {
    displayName: name,
    ...(core.image
      ? { image: core.image, agent: core.agent }
      : {
          imageRef: core.imageRef!,
          resources: core.resources,
        }),
    environment: core.environment,
  },
  { timeoutMs: 300_000, idempotencyKey: requestId },
);
return copy.waitUntilRunning();
```

<details>
<summary>完整 TypeScript 示例：clone/rebuild.ts</summary>

```typescript
import type { Sandbox, Sandboxes } from '@docker/sandboxes';

export async function rebuildSandbox(
  client: Sandboxes,
  core: Sandbox['core'],
  name: string,
  requestId: string,
) {
  if (!core.image && !core.imageRef)
    throw new TypeError('Source has no image');
  const copy = await client.create(
    {
      displayName: name,
      ...(core.image
        ? { image: core.image, agent: core.agent }
        : {
            imageRef: core.imageRef!,
            resources: core.resources,
          }),
      environment: core.environment,
    },
    { timeoutMs: 300_000, idempotencyKey: requestId },
  );
  return copy.waitUntilRunning();
}
```

</details>

</TabItem>

</Tabs>
