---
title: 运行完整示例
description: 登录、启动 shell kit、打印问候语，并使用一个可运行的程序进行清理。
---

# 运行完整示例

运行一个小程序，登录 Docker，从 `shell` kit 创建沙箱，打印问候语，并删除沙箱。此示例不需要模型提供商密钥。

首先[安装您的 SDK](/ai/sandboxes-api/install)。您的 Docker 账户必须有 Cloud Sandboxes 访问权限并设置了计费。此程序创建一个具有 2 个 CPU 和 4096 MiB 内存的真实沙箱；计算使用受您的 Docker 计费条款约束。

## 运行程序 {#1-run-the-program}

展开完整示例并将整个程序复制到文件中。将其保存为 `example.mts`，然后运行 `npx tsx example.mts`。

程序打印验证 URL 和代码。打开 URL，输入代码，并批准登录。然后您的终端显示沙箱的名称和 `Hello from Docker Sandboxes`。程序检查命令的退出状态并在关闭客户端之前尝试删除其沙箱。

程序等待登录完成或验证码过期。登录后，创建沙箱和运行命令共享五分钟的时间限制。一旦程序收到新沙箱的详细信息，即使后续步骤失败，它也允许另外 30 秒来删除该沙箱。

如果登录失败，请按照[向 Docker 进行身份验证](/ai/sandboxes-api/cookbook/connect-to-cloud-with-a-bearer-token)中的步骤操作。如果沙箱创建失败，请检查账户访问权限和[资源限制](/ai/sandboxes-api/cookbook/work-within-the-limits)。

创建超时可能发生在 Docker 创建沙箱之后但在程序收到其详细信息之前。在这种情况下，程序无法删除它。[列出您的沙箱](/ai/sandboxes-api/cookbook/page-through-and-filter-lists)以检查此运行创建的沙箱，并在需要时[删除它](/ai/sandboxes-api/cookbook/delete-a-cloud-sandbox)。如果删除失败或超时，请使用终端中打印的沙箱名称检查它是否仍然存在。

此示例删除其沙箱因为它是一次性演示。接下来，[保留沙箱供以后工作](/ai/sandboxes-api/cookbook/create-your-first-sandbox)或[运行代理 kit](/ai/sandboxes-api/cookbook/add-tools-with-kits)。

<Tabs :tabs="[{label:'TypeScript',value:'TypeScript'}]">

<TabItem value="TypeScript">

```typescript
const result = await sandbox.processes.run(
  {
    args: ['echo', 'Hello from Docker Sandboxes'],
  },
  operation,
);
console.log(result.stdout);
```

<details>
<summary>完整 TypeScript 示例：hello/main.ts</summary>

```typescript
import { pathToFileURL } from 'node:url';
import { oauth, Sandboxes, type Sandbox } from '@docker/sandboxes';

export async function main() {
  const auth = oauth({
    onVerification: ({ verificationUri, userCode }) => {
      console.log(`Open ${verificationUri} and enter ${userCode}`);
    },
  });
  const client = new Sandboxes({ auth });
  let sandbox: Sandbox | undefined;
  try {
    await auth.getAccessToken();
    const operation = {
      signal: AbortSignal.timeout(300_000),
      timeoutMs: 300_000,
    };
    sandbox = await client.kits.launch(
      'shell',
      {
        resources: { cpus: 2, memoryMib: 4096 },
      },
      operation,
    );
    console.log(`Sandbox: ${sandbox.name}`);
    sandbox = await sandbox.waitUntilRunning(operation);
    const result = await sandbox.processes.run(
      {
        args: ['echo', 'Hello from Docker Sandboxes'],
      },
      operation,
    );
    console.log(result.stdout);
    if (result.exitCode !== 0)
      throw new Error(`Command exited with status ${result.exitCode}`);
  } finally {
    try {
      if (sandbox) {
        const cleanup = { signal: AbortSignal.timeout(30_000) };
        const deleting = await sandbox.delete({ force: true }, cleanup);
        await deleting?.waitUntilDeleted(cleanup);
      }
    } finally {
      await client.close();
    }
  }
}

if (
  process.argv[1] &&
  import.meta.url === pathToFileURL(process.argv[1]).href
) {
  main().catch((error: unknown) => {
    console.error(error);
    process.exitCode = 1;
  });
}
```

</details>

</TabItem>

</Tabs>
