---
title: 使用 kit 运行代理
description: 发现可用的 kit，启动代理沙箱，并在其中运行工作。
---

# 使用 kit 运行代理

Kit 提供代理的镜像和配置，包括工具和它们需要的设置。启动 kit 为您提供可重复的起点，而无需在每个应用程序中组装这些设置。

从[经过身份验证的客户端](/ai/sandboxes-api/cookbook/connect-to-cloud-with-a-bearer-token)开始。代理工作负载还需要其模型提供商的凭据。Docker 身份验证授予对沙箱的访问权限；它不会让您登录 Anthropic、OpenAI 或其他代理提供商。

## 发现可用的 kit {#1-discover-available-kits}

列出与您安装的 SDK 捆绑的 kit。启动时使用条目的名称。列出目录不会创建沙箱。

SDK 的按名称启动助手包括以下起点：

| Kit 名称 | 环境 |
| --- | --- |
| `claude` | Claude Code |
| `codex` | Codex |
| `cursor` | Cursor |
| `devin` | Devin |
| `docker-agent` | Docker Agent |
| `gemini` | Gemini CLI |
| `opencode` | OpenCode |
| `shell` | 用于您自己命令的 shell 环境 |

使用目录结果作为您安装版本的列表。升级 SDK 可能会更新捆绑的 kit。

<Tabs :tabs="[{label:'TypeScript',value:'TypeScript'}]">

<TabItem value="TypeScript">

```typescript
return client.kits.list();
```

<details>
<summary>完整 TypeScript 示例：kits/catalog.ts</summary>

```typescript
import type { Sandboxes } from '@docker/sandboxes';

export function listKits(client: Sandboxes) {
  return client.kits.list();
}
```

</details>

</TabItem>

</Tabs>

## 启动 kit {#2-launch-a-kit}

要运行 Claude Code，选择 `claude` 并附加一个包含您的 Anthropic API 密钥的存储 `anthropic` 密钥。先[存储提供商凭据](/ai/sandboxes-api/cookbook/get-a-stored-secret-into-a-sandbox)，然后将存储密钥的资源名称传递给启动示例。将凭据排除在命令参数和普通环境值之外。

传递目录名称、显示名称和代理需要的任何存储密钥名称。示例选择 Small（2 个 vCPU，4 GiB）并使用 launch-and-wait 助手在一个截止日期下返回正在运行的沙箱。当您省略 kit 资源时，Small 也是默认值。有关其他选择，请参阅[计算规格](/ai/sandboxes-api/cookbook/work-within-the-limits)。

当您想立即获得已接受的句柄并单独等待时，使用 `launch`。如果等待失败，在启动另一个沙箱之前检查错误保留的已接受沙箱。

`launchAndWait()` 等待沙箱达到运行状态。Kit 可能仍在安装工具或克隆仓库。SDK 没有等待所有 kit 设置完成的助手。

如果您的工作依赖于该设置，请在开始之前检查它需要的结果。例如，kit 可以在克隆仓库后写入完成标记，或者服务可以公开健康检查。在检查之间添加延迟和超时进行轮询，以便失败的设置不会让您的应用程序无限等待。

启动助手仅接受捆绑目录返回的名称，而不是社区仓库 URL 或仓库引用。账户网络策略仍然适用于 kit 沙箱。

当您需要用于脚本、构建或您自己可执行文件的环境时，使用 `shell`。要直接使用容器镜像，请参阅[运行您自己的容器镜像](/ai/sandboxes-api/cookbook/run-your-own-container-image)。

<Tabs :tabs="[{label:'TypeScript',value:'TypeScript'}]">

<TabItem value="TypeScript">

```typescript
return client.kits.launchAndWait(kitName, {
  displayName,
  resources: 'small',
  storage: { secrets },
});
```

<details>
<summary>完整 TypeScript 示例：kits/launch.ts</summary>

```typescript
import type { Sandboxes } from '@docker/sandboxes';

export async function launchKit(
  client: Sandboxes,
  kitName: string,
  displayName: string,
  secrets: string[] = [],
) {
  return client.kits.launchAndWait(kitName, {
    displayName,
    resources: 'small',
    storage: { secrets },
  });
}
```

</details>

</TabItem>

</Tabs>

## 运行代理 {#3-run-the-agent}

将启动示例返回的沙箱句柄和您的提示传递给 run 助手。它运行 `claude -p` 并等待响应。仅启动 kit 不会提交代理任务。

示例返回捕获的输出和退出代码。在诊断代理失败时检查两者。对于长任务，[流式输出](/ai/sandboxes-api/cookbook/run-something-that-produces-real-output)；对于终端中的对话，[打开交互式会话](/ai/sandboxes-api/cookbook/run-an-interactive-shell-in-a-cloud-sandbox)。

如果您以后要恢复工作，请保存沙箱名称。当您不再需要其文件或正在运行的进程时[删除沙箱](/ai/sandboxes-api/cookbook/delete-a-cloud-sandbox)。

<Tabs :tabs="[{label:'TypeScript',value:'TypeScript'}]">

<TabItem value="TypeScript">

```typescript
return sandbox.processes.run(
  { args: ['claude', '-p', prompt] },
  { timeoutMs: 300_000 },
);
```

<details>
<summary>完整 TypeScript 示例：kits/run.ts</summary>

```typescript
import type { Sandbox } from '@docker/sandboxes';

export async function runKitAgent(sandbox: Sandbox, prompt: string) {
  return sandbox.processes.run(
    { args: ['claude', '-p', prompt] },
    { timeoutMs: 300_000 },
  );
}
```

</details>

</TabItem>

</Tabs>

## 探索更广泛的 kit 目录 {#4-explore-the-wider-kit-catalog}

[社区 kit 目录](https://github.com/docker/sbx-kits-contrib)包括 Aider、Amp、Copilot、Kiro 和 OpenHands 等代理，以及开发工具、浏览器自动化、源代码控制和安全扫描。例如，Code Server 添加了基于浏览器的编辑器，Playwright 添加了浏览器自动化。

一些 kit 定义了完整的沙箱环境；其他的向现有代理环境添加工具或配置。这些并非都是捆绑的 SDK 启动目标。有关目录的使用说明，请参阅 [Docker kit 指南](https://docs.docker.com/ai/sandboxes/customize/kits/)。
