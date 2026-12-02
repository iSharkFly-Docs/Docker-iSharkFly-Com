---
title: 您的工作负载启动时拥有什么
description: 读取沙箱中每个命令启动时的环境变量，并查看当两个来源设置相同名称时哪个胜出。
---

# 您的工作负载启动时拥有什么

检查进程接收的环境并为一个命令覆盖值。这有助于诊断缺失的工作区路径或配置设置。

使用正在运行的沙箱句柄。环境可能包含凭据，因此不要将完整结果转储到日志或发送给不受信任的客户端。

## 读取进程环境 {#1-read-the-process-environment}

运行 `env` 并解析其输出。读取 `WORKSPACE_DIR` 以定位工作区而不是假设固定路径。

这报告该进程看到的环境。这是一个诊断示例，不是检索存储密钥值的方法。

<Tabs :tabs="[{label:'TypeScript',value:'TypeScript'}]">

<TabItem value="TypeScript">

```typescript
export async function readFloor(sandbox: Sandbox) {
  const result = requireSuccess(
    await sandbox.processes.run({ args: ['env'] }, { timeoutMs: 300_000 }),
  );
  return Object.fromEntries(
    result.stdout
      .split('\n')
      .filter((line) => line.includes('='))
      .map((line) => {
        const delimiter = line.indexOf('=');
        return [line.slice(0, delimiter), line.slice(delimiter + 1)];
      }),
  );
}
```

<details>
<summary>完整 TypeScript 示例：runtime/read.ts</summary>

```typescript
import { requireSuccess, type Sandbox } from '@docker/sandboxes';

export async function readFloor(sandbox: Sandbox) {
  const result = requireSuccess(
    await sandbox.processes.run({ args: ['env'] }, { timeoutMs: 300_000 }),
  );
  return Object.fromEntries(
    result.stdout
      .split('\n')
      .filter((line) => line.includes('='))
      .map((line) => {
        const delimiter = line.indexOf('=');
        return [line.slice(0, delimiter), line.slice(delimiter + 1)];
      }),
  );
}
```

</details>

</TabItem>

</Tabs>

## 为一个命令覆盖变量 {#2-override-a-variable-for-one-command}

在进程请求的环境映射中提供值。第一个命令读取该覆盖。没有覆盖的第二个命令读取沙箱的原始值。

覆盖属于进程请求，不会更改沙箱为后续命令的环境。将其用于特定任务的配置。对于提供商凭据，首选[存储的密钥](/ai/sandboxes-api/cookbook/get-a-stored-secret-into-a-sandbox)。

<Tabs :tabs="[{label:'TypeScript',value:'TypeScript'}]">

<TabItem value="TypeScript">

```typescript
const fromRequest = requireSuccess(
  await sandbox.processes.run(
    {
      args: ['printenv', name],
      env: { [name]: value },
    },
    { timeoutMs: 300_000 },
  ),
);
const fromSandbox = await sandbox.processes.run(
  {
    args: ['printenv', name],
  },
  { timeoutMs: 300_000 },
);
return {
  fromRequest: fromRequest.stdout.trimEnd(),
  fromSandbox: fromSandbox.stdout.trimEnd(),
};
```

<details>
<summary>完整 TypeScript 示例：runtime/precedence.ts</summary>

```typescript
import { requireSuccess, type Sandbox } from '@docker/sandboxes';

export async function overrideVariable(
  sandbox: Sandbox,
  name: string,
  value: string,
) {
  const fromRequest = requireSuccess(
    await sandbox.processes.run(
      {
        args: ['printenv', name],
        env: { [name]: value },
      },
      { timeoutMs: 300_000 },
    ),
  );
  const fromSandbox = await sandbox.processes.run(
    {
      args: ['printenv', name],
    },
    { timeoutMs: 300_000 },
  );
  return {
    fromRequest: fromRequest.stdout.trimEnd(),
    fromSandbox: fromSandbox.stdout.trimEnd(),
  };
}
```

</details>

</TabItem>

</Tabs>
