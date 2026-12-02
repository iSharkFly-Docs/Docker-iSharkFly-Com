---
title: 测试和调试
description: 测试和调试您的扩展。
---

# 测试和调试

为了改善开发者体验，Docker Desktop 提供了一组工具来帮助您测试和调试扩展。

### 打开 Chrome DevTools

为了在选择 **Extensions** 选项卡时为您的扩展打开 Chrome DevTools，请运行：

```console
$ docker extension dev debug <name-of-your-extensions>
```

随后每次点击扩展选项卡也会打开 Chrome DevTools。要停止此行为，请运行：

```console
$ docker extension dev reset <name-of-your-extensions>
```

扩展部署后，还可以使用 [Konami Code](https://en.wikipedia.org/wiki/Konami_Code) 的变体从 UI 扩展部分打开 Chrome DevTools。选择 **Extensions** 选项卡，然后按键序列 `up, up, down, down, left, right, left, right, p, d, t`。

### 在开发 UI 时热重载

在 UI 开发过程中，使用热重载来测试更改而无需重建整个扩展是很有帮助的。为此，您可以配置 Docker Desktop 从开发服务器加载 UI，例如在使用 `npm start` 调用时 [Vite](https://vitejs.dev/) 启动的服务器。

假设您的应用在默认端口上运行，启动您的 UI 应用，然后运行：

```console
$ cd ui
$ npm run dev
```

这将启动一个侦听 3000 端口的开发服务器。

现在您可以告诉 Docker Desktop 将其用作前端源。在另一个终端中运行：

```console
$ docker extension dev ui-source <name-of-your-extensions> http://localhost:3000
```

关闭并重新打开 Docker Desktop 仪表板并转到您的扩展。对前端代码的所有更改都立即可见。

完成后，您可以将扩展配置重置为原始设置。如果您使用了 `docker extension dev debug <name-of-your-extensions>`，这也会重置打开 Chrome DevTools 的设置：

```console
$ docker extension dev reset <name-of-your-extensions>
```

## 显示扩展容器

如果您的扩展由在 Docker Desktop VM 中作为容器运行的一个或多个服务组成，您可以从 Docker Desktop 的仪表板轻松访问它们。

1. 在 Docker Desktop 中，导航到 **Settings**。
2. 在 **Extensions** 选项卡下，选择 **Show Docker Desktop Extensions system containers** 选项。现在您可以查看扩展容器及其日志。

## 清理

要删除扩展，请运行：

```console
$ docker extension rm <name-of-your-extension>
```

## 下一步

- 构建一个[高级前端](/extensions/extensions-sdk/build/frontend-extension-tutorial)扩展。
- 了解有关扩展[架构](/extensions/extensions-sdk/architecture/)的更多信息。
- 探索我们的[设计原则](/extensions/extensions-sdk/design/design-principles)。
- 查看我们的 [UI 样式指南](/extensions/extensions-sdk/design/)。
- 了解如何[为您的扩展设置 CI](/extensions/extensions-sdk/dev/continuous-integration)。
