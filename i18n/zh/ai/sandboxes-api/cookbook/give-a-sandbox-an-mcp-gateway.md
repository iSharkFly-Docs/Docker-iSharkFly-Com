---
title: 为沙箱提供 MCP 网关
description: 在启动 kit 时配置 MCP 工具，然后检查、授权和管理网关。
---

# 为沙箱提供 MCP 网关

通过 MCP（模型上下文协议）让代理访问外部工具。网关通过一个端点呈现多个工具服务器。

使用[经过身份验证的客户端](/ai/sandboxes-api/cookbook/connect-to-cloud-with-a-bearer-token)和您账户可用的服务器 ID。从 [Docker MCP 目录](/ai/mcp-catalog-and-toolkit/catalog)选择服务器并使用其目录 ID，而不是您的应用程序发明的显示名称。可能需要提供商登录和使用每个工具的权限。

## 启动 kit 时配置 MCP {#1-configure-mcp-when-launching-a-kit}

创建沙箱时在 kit 的 MCP 选项中提供服务器 ID。这使网关配置在代理启动时可用。单独附加代理需要的任何模型提供商密钥。

要向现有沙箱添加网关，请使用配置了 MCP 的设置重新创建沙箱。没有单独的网关启动或停止操作。

<Tabs :tabs="[{label:'TypeScript',value:'TypeScript'}]">

<TabItem value="TypeScript">

```typescript
const sandbox = await client.kits.launch(
  kitName,
  {
    resources: { cpus: 2, memoryMib: 4096 },
    mcp: { servers, static: true },
    storage: { secrets },
  },
  { timeoutMs: 300_000 },
);
return sandbox.waitUntilRunning();
```

<details>
<summary>完整 TypeScript 示例：mcp/create.ts</summary>

```typescript
import type { Sandboxes } from '@docker/sandboxes';

export async function launchMcpKit(
  client: Sandboxes,
  kitName: string,
  servers: string[],
  secrets: string[] = [],
) {
  const sandbox = await client.kits.launch(
    kitName,
    {
      resources: { cpus: 2, memoryMib: 4096 },
      mcp: { servers, static: true },
      storage: { secrets },
    },
    { timeoutMs: 300_000 },
  );
  return sandbox.waitUntilRunning();
}
```

</details>

</TabItem>

</Tabs>

## 读取网关地址 {#2-read-the-gateway-address}

通过其 `sandboxes/{sandbox}/mcp-gateway` 名称读取网关。示例使用 SDK 的有界等待器等待配置完成，仅在准备就绪时返回 URL。失败的网关或过期的等待返回错误。提供适合您应用程序的超时。

将网关凭据保密。网关的地址和沙箱内应用程序的已发布 URL 是不同的端点。

<Tabs :tabs="[{label:'TypeScript',value:'TypeScript'}]">

<TabItem value="TypeScript">

```typescript
const deadline = AbortSignal.timeout(options.timeoutMs);
const signal = options.signal
  ? AbortSignal.any([options.signal, deadline])
  : deadline;
options = { ...options, signal };
const observed = await client.getMcpGateway({ name }, options);
const gateway = await client
  .mcpGateway(observed)
  .waitFor(['ready', 'failed'], options);
if (gateway.state !== 'ready')
  throw new Error('MCP gateway is not ready');
if (!gateway.url) throw new Error('The ready MCP gateway has no URL');
return gateway.url;
```

<details>
<summary>完整 TypeScript 示例：mcp/read.ts</summary>

```typescript
import type { Sandboxes, WaitOptions } from '@docker/sandboxes';

export async function readGatewayUrl(
  client: Sandboxes,
  name: string,
  options: WaitOptions = { timeoutMs: 120_000 },
) {
  const deadline = AbortSignal.timeout(options.timeoutMs);
  const signal = options.signal
    ? AbortSignal.any([options.signal, deadline])
    : deadline;
  options = { ...options, signal };
  const observed = await client.getMcpGateway({ name }, options);
  const gateway = await client
    .mcpGateway(observed)
    .waitFor(['ready', 'failed'], options);
  if (gateway.state !== 'ready')
    throw new Error('MCP gateway is not ready');
  if (!gateway.url) throw new Error('The ready MCP gateway has no URL');
  return gateway.url;
}
```

</details>

</TabItem>

</Tabs>

## 添加目录服务器 {#3-add-a-catalog-server}

向就绪的可写网关添加服务器。添加已存在的服务器不会添加第二个副本。通过 URL 附加的共享网关无法通过此沙箱修改。

<Tabs :tabs="[{label:'TypeScript',value:'TypeScript'}]">

<TabItem value="TypeScript">

```typescript
await sandbox.mcp.servers.add({ server });
```

<details>
<summary>完整 TypeScript 示例：mcp/add.ts</summary>

```typescript
import type { Sandboxes } from '@docker/sandboxes';

export async function addMcpGatewayServer(
  client: Sandboxes,
  name: string,
  server: string,
) {
  const sandbox = await client.get(name.replace(/\/mcp-gateway$/, ''));
  await sandbox.mcp.servers.add({ server });
}
```

</details>

</TabItem>

</Tabs>

## 完成服务器的登录 {#4-complete-a-server-s-sign-in}

为需要用户登录的服务器启动授权。将其授权 URL 呈现给用户，然后读取授权资源以检查进度。示例执行启动和读取调用；您的应用程序决定如何显示和轮询流程。

只有授权结果意味着凭据准备就绪。保留授权身份，以便后续尝试不会被误认为是早期尝试的完成。仅当您打算进行新登录时才请求重新授权。

当沙箱不再需要时删除它。其托管网关会与它一起清理；通过 URL 附加的共享网关对其其他用户仍然可用。

<Tabs :tabs="[{label:'TypeScript',value:'TypeScript'}]">

<TabItem value="TypeScript">

```typescript
return client.mcp.authorizations.authorize({
  server: name,
  forceReauth,
});
```

<details>
<summary>完整 TypeScript 示例：mcp/authorize.ts</summary>

```typescript
import type { Sandboxes } from '@docker/sandboxes';

export async function authorizeMcpServer(
  client: Sandboxes,
  name: string,
  forceReauth: boolean,
) {
  return client.mcp.authorizations.authorize({
    server: name,
    forceReauth,
  });
}

export async function getMcpAuthorization(
  client: Sandboxes,
  name: string,
) {
  return client.mcp.authorizations.get(name);
}
```

</details>

</TabItem>

</Tabs>
