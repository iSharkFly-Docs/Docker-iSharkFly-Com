---
title: 获取镜像拉取 URL
description: 获取托管镜像的清单详细信息和短期下载 URL，以便仓库工具可以拉取其内容。
---

# 获取镜像拉取 URL

获取使用 OCI 兼容工具拉取托管镜像所需的仓库引用。当您的工作流的另一部分需要沙箱外的镜像内容时，这很有用。

您需要一个[经过身份验证的客户端](/ai/sandboxes-api/cookbook/connect-to-cloud-with-a-bearer-token)和[镜像注册](/ai/sandboxes-api/cookbook/register-and-manage-an-image)返回的镜像名称。

## 获取拉取信息 {#1-get-the-pull-information}

读取镜像的拉取规范。结果标识其清单摘要和镜像引用。

将这些引用传递给您的 OCI 客户端。此示例仅检索拉取信息；它不下载层或验证单独的仓库客户端。将任何返回的访问信息视为敏感信息，不要在日志中发布它。

<Tabs :tabs="[{label:'TypeScript',value:'TypeScript'}]">

<TabItem value="TypeScript">

```typescript
const image = await client.images.get(name);
return image.getPullSpec();
```

<details>
<summary>完整 TypeScript 示例：pullspec/spec.ts</summary>

```typescript
import type { Sandboxes } from '@docker/sandboxes';

export async function getImagePullSpec(client: Sandboxes, name: string) {
  const image = await client.images.get(name);
  return image.getPullSpec();
}
```

</details>

</TabItem>

</Tabs>
