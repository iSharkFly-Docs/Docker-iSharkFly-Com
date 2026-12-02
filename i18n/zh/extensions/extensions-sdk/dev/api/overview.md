---
title: 扩展 UI API
description: Docker 扩展开发概述
---

# 扩展 UI API

扩展 UI 运行在沙箱环境中，不能访问任何 Electron 或 Node.js API。

扩展 UI API 为前端提供了一种执行不同操作并与 Docker Desktop 仪表板或底层系统通信的方式。

提供了带有 TypeScript 支持的 JavaScript API 库，以便将所有 API 定义引入到您的扩展代码中。

- [@docker/extension-api-client](https://www.npmjs.com/package/@docker/extension-api-client) 提供对扩展 API 入口点 `DockerDesktopClient` 的访问。
- [@docker/extension-api-client-types](https://www.npmjs.com/package/@docker/extension-api-client-types) 可以作为开发依赖项添加，以便在您的 IDE 中获得类型自动补全。

```Typescript
import { createDockerDesktopClient } from '@docker/extension-api-client';

export function App() {
  // 获取 Docker Desktop 客户端
  const ddClient = createDockerDesktopClient();
  // 使用 ddClient 执行扩展操作
}
```

`ddClient` 对象提供对各种 API 的访问：

- [扩展后端](/extensions/extensions-sdk/dev/api/backend)
- [Docker](/extensions/extensions-sdk/dev/api/docker)
- [仪表板](/extensions/extensions-sdk/dev/api/dashboard)
- [导航](/extensions/extensions-sdk/dev/api/dashboard-routes-navigation)

另请参阅 [扩展 API 参考](/reference/api/extensions-sdk/)。
