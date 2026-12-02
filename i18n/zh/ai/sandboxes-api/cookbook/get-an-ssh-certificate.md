---
title: 获取 SSH 证书
description: 让服务为一个沙箱签署您的 SSH 公钥，并返回您的 SSH 客户端需要的主机、端口、用户名和主机密钥。
---

# 获取 SSH 证书

请求用于访问沙箱的短期 SSH 证书。将私钥保留在您的机器上；仅将公钥发送给 Docker。

您需要一个[经过身份验证的客户端](/ai/sandboxes-api/cookbook/connect-to-cloud-with-a-bearer-token)、沙箱名称和 SSH 公钥。如果您没有，请使用您的 SSH 工具生成密钥对。

## 请求证书 {#1-request-the-certificate}

传递沙箱名称和公钥。使用您的 SSH 客户端预期的证书文件格式保存返回的证书，与匹配的私钥一起。

响应提供沙箱的连接详细信息。使用它们而不是猜测主机名或端口。示例返回这些详细信息；它不启动 SSH 进程。

证书会过期。需要时请求新的证书，并将私钥和证书排除在您的仓库之外。对于不使用 SSH 客户端的编程命令执行，请使用[进程](/ai/sandboxes-api/cookbook/run-your-first-command)。

<Tabs :tabs="[{label:'TypeScript',value:'TypeScript'}]">

<TabItem value="TypeScript">

```typescript
return sandbox.ssh.issueCertificate({
  publicKey,
  ttlMs: lifeSeconds * 1_000,
});
```

<details>
<summary>完整 TypeScript 示例：ssh/certificate.ts</summary>

```typescript
import type { Sandboxes } from '@docker/sandboxes';

export async function issueSSHCert(
  client: Sandboxes,
  sandboxName: string,
  publicKey: string,
  lifeSeconds: number,
) {
  const sandbox = await client.get(sandboxName);
  return sandbox.ssh.issueCertificate({
    publicKey,
    ttlMs: lifeSeconds * 1_000,
  });
}
```

</details>

</TabItem>

</Tabs>
