---
title: 运行您自己的容器镜像
description: 从您指定的仓库中的容器镜像启动沙箱，而不是从托管镜像启动。
---

# 运行您自己的容器镜像

当[捆绑的 kit](/ai/sandboxes-api/cookbook/add-tools-with-kits) 不适合任务时，从容器镜像运行您自己的工具。您提供镜像引用和机器规格；SDK 在其周围创建一个隔离的沙箱。

您需要一个[经过身份验证的客户端](/ai/sandboxes-api/cookbook/connect-to-cloud-with-a-bearer-token)和一个服务可以拉取的 OCI 镜像。当可重复性很重要时，使用版本化引用或摘要。镜像必须包含 `/bin/sh`。

## 从仓库镜像创建 {#1-create-from-a-registry-image}

传递镜像引用、CPU 数量、内存大小、显示名称和幂等性密钥。SDK 的镜像引用选项避免了组装嵌套请求字段。不要同时提供托管镜像或命名代理。

示例等待沙箱运行。等待超时会停止您的等待；它不会删除已被接受的沙箱。保存错误保留的任何沙箱句柄，以便您可以检查或清理它。

镜像的启动命令在沙箱内运行。读取 `WORKSPACE_DIR` 以找到工作区而不是假设路径。

接下来，[运行命令](/ai/sandboxes-api/cookbook/run-your-first-command)或[复制您的项目文件](/ai/sandboxes-api/cookbook/copy-a-file-into-a-cloud-sandbox)。工作完成后[删除沙箱](/ai/sandboxes-api/cookbook/delete-a-cloud-sandbox)。

<Tabs :tabs="[{label:'TypeScript',value:'TypeScript'}]">

<TabItem value="TypeScript">

```typescript
const sandbox = await client.create(
  { displayName: name, imageRef, resources },
  { timeoutMs: 300_000, idempotencyKey: requestId },
);
return sandbox.waitUntilRunning();
```

<details>
<summary>完整 TypeScript 示例：rawimage/create.ts</summary>

```typescript
import type { ClientCreateOptions, Sandboxes } from '@docker/sandboxes';

export async function createFromImageRef(
  client: Sandboxes,
  name: string,
  imageRef: string,
  resources: ClientCreateOptions['resources'],
  requestId: string,
) {
  const sandbox = await client.create(
    { displayName: name, imageRef, resources },
    { timeoutMs: 300_000, idempotencyKey: requestId },
  );
  return sandbox.waitUntilRunning();
}
```

</details>

</TabItem>

</Tabs>
