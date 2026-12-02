---
title: 处理错误和降级
description: 区分 API 拒绝、失败的沙箱转换和非零命令退出，并读取每个携带的代码和详细信息。
---

# 处理错误和降级

区分被拒绝的请求和后来失败的已接受操作。这可以防止重试隐藏无效输入或重复工作。

SDK 公开类型化的请求和等待错误。命令的非零退出代码是第三种结果：SDK 可以成功观察到失败的命令。

## 对失败进行分类 {#1-classify-the-failure}

使用错误类型和结构化代码，而不是其消息的文本。示例对常见的请求失败进行分组，并为调用者保留其详细信息。

- 无效参数需要更正的请求。
- 身份验证失败需要有效凭据；权限失败需要适当的账户访问权限。
- 错误状态错误需要在另一次尝试之前进行状态检查。
- 容量或配额拒绝可能需要等待或减少使用量。
- 临时可用性故障如果操作可以安全重复可能是可重试的。

等待错误保留在等待停止之前观察到的状态或资源。检查该信息并在必要时再次读取资源。失败的创建、中断的等待和过期的客户端截止日期没有相同的清理结果。

进程助手可能在获取沙箱凭据或在进程启动后读取输出时失败。错误保留已接受的进程及其原因。该进程可能仍在运行：在决定是否重试命令之前检查它。检查原因链中的类型化凭据服务速率限制错误，包括服务提供的任何请求标识符和重试延迟。

未知错误在示例中保持未知。它们可能是在任何响应到达之前的连接失败。不要假设写入从未被接受。

将凭据和包含密钥的请求正文排除在诊断之外。记录资源名称、错误代码和请求标识符。在重复变更之前，请参阅[安全重试](/ai/sandboxes-api/cookbook/retry-without-creating-duplicates)。

<Tabs :tabs="[{label:'TypeScript',value:'TypeScript'}]">

<TabItem value="TypeScript">

```typescript
if (!(error instanceof RequestError)) {
  return { kind: 'other', code: undefined, details: [] };
}
const { code, details } = error.raw;
const known = KINDS.get(code);
return { kind: known ?? 'other', code, details: details ?? [] };
```

<details>
<summary>完整 TypeScript 示例：failures/classify.ts</summary>

```typescript
import { RequestError, ResourceWaitError } from '@docker/sandboxes';

type Status = RequestError['raw'];
type Detail = NonNullable<Status['details']>[number];

export type FailureKind =
  | 'invalid-request'
  | 'not-served'
  | 'wrong-state'
  | 'exhausted'
  | 'access-or-missing'
  | 'unavailable'
  | 'other';

export interface Failure {
  kind: FailureKind;
  code: string | undefined;
  details: Detail[];
}

const KINDS = new Map<string, FailureKind>([
  ['invalidArgument', 'invalid-request'],
  ['unimplemented', 'not-served'],
  ['failedPrecondition', 'wrong-state'],
  ['resourceExhausted', 'exhausted'],
  ['unauthenticated', 'access-or-missing'],
  ['permissionDenied', 'access-or-missing'],
  ['notFound', 'access-or-missing'],
  ['unavailable', 'unavailable'],
]);

export function readFailure(error: unknown): Failure {
  if (!(error instanceof RequestError)) {
    return { kind: 'other', code: undefined, details: [] };
  }
  const { code, details } = error.raw;
  const known = KINDS.get(code);
  return { kind: known ?? 'other', code, details: details ?? [] };
}

export function readSandboxWait(
  error: unknown,
): 'degraded' | 'failed' | 'other' {
  if (error instanceof ResourceWaitError) {
    if (error.kind === 'interrupted' && error.state === 'degraded')
      return 'degraded';
    if (error.kind === 'failure' && error.state === 'failed')
      return 'failed';
  }
  return 'other';
}
```

</details>

</TabItem>

</Tabs>
