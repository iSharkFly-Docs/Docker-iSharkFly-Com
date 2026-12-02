---
title: 从扩展与 Kubernetes 交互
description: 如何从扩展连接到 Kubernetes 集群
---

# 从扩展与 Kubernetes 交互

Extensions SDK 不提供任何 API 方法来直接与 Docker Desktop 管理的 Kubernetes 集群或使用 KinD 等其他工具创建的任何其他集群进行交互。但是，本页提供了一种使用其他 SDK API 从你的扩展间接与 Kubernetes 集群交互的方法。

要请求直接与 Docker Desktop 管理的 Kubernetes 交互的 API，你可以在 Extensions SDK GitHub 仓库中为[此问题](https://github.com/docker/extensions-sdk/issues/181)投票。

## 先决条件

### 启用 Kubernetes

你可以使用 Docker Desktop 中内置的 Kubernetes 来启动 Kubernetes 单节点集群。
`kubeconfig` 文件用于配置对 Kubernetes 的访问，当与 `kubectl` 命令行工具或其他客户端结合使用时。
Docker Desktop 方便地为用户在用户主目录区域提供了本地预配置的 `kubeconfig` 文件和 `kubectl` 命令。这是为那些希望从 Docker Desktop 利用 Kubernetes 的用户快速访问的便捷方式。

## 将 `kubectl` 作为扩展的一部分发布

如果你的扩展需要与 Kubernetes 集群交互，建议你将 `kubectl` 命令行工具作为扩展的一部分包含进来。这样做，安装你的扩展的用户可以在他们的主机上安装 `kubectl`。

要了解如何将多平台的 `kubectl` 命令行工具作为 Docker Extension 镜像的一部分发布，请参见[构建多架构扩展](/extensions/extensions-sdk/extensions/multi-arch#adding-multi-arch-binaries)。

## 示例

以下代码片段已经在 [Kubernetes Sample Extension](https://github.com/docker/extensions-sdk/tree/main/samples/kubernetes-sample-extension) 中组合在一起。它展示了如何通过发布 `kubectl` 命令行工具与 Kubernetes 集群交互。

### 检查 Kubernetes API 服务器是否可达

一旦 `kubectl` 命令行工具在 `Dockerfile` 中添加到扩展镜像，并在 `metadata.json` 中定义，Extensions 框架会在安装扩展时将 `kubectl` 部署到用户的主机。

你可以使用 JS API `ddClient.extension.host?.cli.exec` 来发出 `kubectl` 命令，例如，检查给定特定上下文的 Kubernetes API 服务器是否可达：

```typescript
const output = await ddClient.extension.host?.cli.exec("kubectl", [
  "cluster-info",
  "--request-timeout",
  "2s",
  "--context",
  "docker-desktop",
]);
```

### 列出 Kubernetes 上下文

```typescript
const output = await ddClient.extension.host?.cli.exec("kubectl", [
  "config",
  "view",
  "-o",
  "jsonpath='{.contexts}'",
]);
```

### 列出 Kubernetes 命名空间

```typescript
const output = await ddClient.extension.host?.cli.exec("kubectl", [
  "get",
  "namespaces",
  "--no-headers",
  "-o",
  'custom-columns=":metadata.name"',
  "--context",
  "docker-desktop",
]);
```

## 持久化 kubeconfig 文件

以下是持久化和从主机文件系统读取 `kubeconfig` 文件的不同方法。用户可以随时向 `kubeconfig` 文件添加、编辑或删除 Kubernetes 上下文。

> Warning
>
> `kubeconfig` 文件非常敏感，如果被发现，可能会给攻击者提供对 Kubernetes 集群的管理访问权限。

### 扩展的后端容器

如果你需要在读取 `kubeconfig` 文件后持久化它，你可以拥有一个后端容器，该容器公开一个 HTTP POST 端点来将文件内容存储在内存中或容器文件系统的某个位置。这样，如果用户导航离开扩展到 Docker Desktop 的另一部分然后再回来，你不需要再次读取 `kubeconfig` 文件。

```typescript
export const updateKubeconfig = async () => {
  const kubeConfig = await ddClient.extension.host?.cli.exec("kubectl", [
    "config",
    "view",
    "--raw",
    "--minify",
    "--context",
    "docker-desktop",
  ]);
  if (kubeConfig?.stderr) {
    console.log("error", kubeConfig?.stderr);
    return false;
  }

  // call backend container to store the kubeconfig retrieved into the container's memory or filesystem
  try {
    await ddClient.extension.vm?.service?.post("/store-kube-config", {
      data: kubeConfig?.stdout,
    });
  } catch (err) {
    console.log("error", JSON.stringify(err));
  }
};
```

### Docker 卷

卷是持久化由 Docker 容器生成和使用的数据的首选机制。你可以利用它们来持久化 `kubeconfig` 文件。
通过在卷中持久化 `kubeconfig`，当扩展面板关闭时你不需要再次读取 `kubeconfig` 文件。这使得在导航离开扩展到 Docker Desktop 的其他部分时持久化数据变得理想。

```typescript
const kubeConfig = await ddClient.extension.host?.cli.exec("kubectl", [
  "config",
  "view",
  "--raw",
  "--minify",
  "--context",
  "docker-desktop",
]);
if (kubeConfig?.stderr) {
  console.log("error", kubeConfig?.stderr);
  return false;
}

await ddClient.docker.cli.exec("run", [
  "--rm",
  "-v",
  "my-vol:/tmp",
  "alpine",
  "/bin/sh",
  "-c",
  `"touch /tmp/.kube/config && echo '${kubeConfig?.stdout}' > /tmp/.kube/config"`,
]);
```

### 扩展的 `localStorage`

`localStorage` 是浏览器 Web 存储的机制之一。它允许用户将数据作为键值对保存在浏览器中以供以后使用。
当浏览器（扩展面板）关闭时，`localStorage` 不会清除数据。这使得在导航离开扩展到 Docker Desktop 的其他部分时持久化数据变得理想。

```typescript
localStorage.setItem("kubeconfig", kubeConfig);
```

```typescript
localStorage.getItem("kubeconfig");
```
