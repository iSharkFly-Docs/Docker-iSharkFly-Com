---
title: 从云沙箱暴露端口
description: 发布云沙箱内程序监听的 TCP 端口，读取到达它的 URL，列出沙箱发布的端口，并撤回发布。
---

# 从云沙箱暴露端口

通过 HTTPS URL 访问在沙箱内运行的 Web 应用程序。发布创建到应用程序的路由；它不启动应用程序。

您需要一个[经过身份验证的客户端](/ai/sandboxes-api/cookbook/connect-to-cloud-with-a-bearer-token)、沙箱名称和一个在您将发布的端口上监听的 HTTP 应用程序。将应用程序绑定到沙箱内可访问的地址，例如 `0.0.0.0`。

## 发布应用程序的端口 {#1-publish-the-application-s-port}

提供沙箱名称和应用程序的端口号。示例使用 TCP。使用服务返回的 URL 而不是构造主机名。

这是 HTTP 应用程序访问，不是通用 TCP 隧道。Docker 账户身份验证不保护应用程序 URL。在暴露敏感数据之前在您的应用程序中配置身份验证，永远不要将您的 Docker 账户令牌发送到该 URL。

<Tabs :tabs="[{label:'TypeScript',value:'TypeScript'}]">

<TabItem value="TypeScript">

```typescript
return sandbox.ports.create(
  { number, protocol: 'tcp' },
  { idempotencyKey: requestId },
);
```

<details>
<summary>完整 TypeScript 示例：ports/publish.ts</summary>

```typescript
import type { Sandboxes } from '@docker/sandboxes';

export async function createPort(
  client: Sandboxes,
  sandboxName: string,
  number: number,
  requestId: string,
) {
  const sandbox = await client.get(sandboxName);
  return sandbox.ports.create(
    { number, protocol: 'tcp' },
    { idempotencyKey: requestId },
  );
}
```

</details>

</TabItem>

</Tabs>

## 列出已发布的端口 {#2-list-published-ports}

读取沙箱的端口集合以查找现有发布及其 URL。单独检查应用程序的就绪状态：已发布的路由不能证明应用程序已启动。

<Tabs :tabs="[{label:'TypeScript',value:'TypeScript'}]">

<TabItem value="TypeScript">

```typescript
return (await sandbox.ports.list()).published ?? [];
```

<details>
<summary>完整 TypeScript 示例：ports/list.ts</summary>

```typescript
import type { Sandbox } from '@docker/sandboxes';

export async function listPorts(sandbox: Sandbox) {
  return (await sandbox.ports.list()).published ?? [];
}
```

</details>

</TabItem>

</Tabs>

## 撤回发布 {#3-withdraw-a-publication}

当不再需要访问时删除已发布的端口。这会删除路由但保留应用程序进程运行。

停止沙箱不会删除其端口发布。删除沙箱会删除。

<Tabs :tabs="[{label:'TypeScript',value:'TypeScript'}]">

<TabItem value="TypeScript">

```typescript
await port.delete();
```

<details>
<summary>完整 TypeScript 示例：ports/unpublish.ts</summary>

```typescript
import type { Port } from '@docker/sandboxes';

export async function deletePort(port: Port) {
  await port.delete();
}
```

</details>

</TabItem>

</Tabs>
