---
title: Docker
description: Docker 扩展 API
---

# Docker

## Docker 对象

▸ **listContainers**(`options?`): `Promise`<`unknown`\>

获取容器列表：

```typescript
const containers = await ddClient.docker.listContainers();
```

▸ **listImages**(`options?`): `Promise`<`unknown`\>

获取本地容器镜像列表：

```typescript
const images = await ddClient.docker.listImages();
```

有关这些方法的详细信息，请参阅 [Docker API 参考](/reference/api/extensions-sdk/Docker)。

> 已弃用的 Docker 对象访问
>
> 下面的方法已被弃用，将在未来版本中删除。请使用上面指定的方法。

```typescript
const containers = await window.ddClient.listContainers();

const images = await window.ddClient.listImages();
```

## Docker 命令

扩展还可以直接执行 `docker` 命令行。

▸ **exec**(`cmd`, `args`): `Promise`<[`ExecResult`](/reference/api/extensions-sdk/ExecResult)\>

```typescript
const result = await ddClient.docker.cli.exec("info", [
  "--format",
  '"{{ json . }}"',
]);
```

结果包含已执行命令的标准输出和标准错误：

```json
{
  "stderr": "...",
  "stdout": "..."
}
```

在此示例中，命令输出为 JSON 格式。为方便起见，命令结果对象还提供了轻松解析它的方法：

- `result.lines(): string[]` 分割输出行。
- `result.parseJsonObject(): any` 解析格式良好的 JSON 输出。
- `result.parseJsonLines(): any[]` 将每个输出行解析为 JSON 对象。

▸ **exec**(`cmd`, `args`, `options`): `void`

上面的命令将 Docker 命令执行结果的输出作为流传输。如果您需要将输出作为流获取或命令的输出太长，这将很有用。

```typescript
await ddClient.docker.cli.exec("logs", ["-f", "..."], {
  stream: {
    onOutput(data) {
      if (data.stdout) {
        console.error(data.stdout);
      } else {
        console.log(data.stderr);
      }
    },
    onError(error) {
      console.error(error);
    },
    onClose(exitCode) {
      console.log("onClose with exit code " + exitCode);
    },
    splitOutputLines: true,
  },
});
```

当您关闭 Docker Desktop 中的仪表板或退出扩展 UI 时，扩展创建的子进程会自动被终止 (`SIGTERM`)。如果需要，您还可以使用 `exec(streamOptions)` 调用的结果来终止 (`SIGTERM`) 进程。

```typescript
const logListener = await ddClient.docker.cli.exec("logs", ["-f", "..."], {
  stream: {
    // ...
  },
});

// 完成监听日志或在开始新的监听之前，终止进程
logListener.close();
```

此 `exec(streamOptions)` API 还可用于监听 Docker 事件：

```typescript
await ddClient.docker.cli.exec(
  "events",
  ["--format", "{{ json . }}", "--filter", "container=my-container"],
  {
    stream: {
      onOutput(data) {
        if (data.stdout) {
          const event = JSON.parse(data.stdout);
          console.log(event);
        } else {
          console.log(data.stderr);
        }
      },
      onClose(exitCode) {
        console.log("onClose with exit code " + exitCode);
      },
      splitOutputLines: true,
    },
  }
);
```

> [!NOTE]
>
> 您不能使用此方法在单个 `exec()` 调用中链接命令（如 `docker kill $(docker ps -q)` 或在命令之间使用管道）。
>
> 您需要为每个命令调用 `exec()`，并解析结果以在需要时将参数传递给下一个命令。

有关这些方法的详细信息，请参阅 [Exec API 参考](/reference/api/extensions-sdk/Exec)。

> 已弃用的 Docker 命令执行
>
> 此方法已被弃用，将在未来版本中删除。请使用下面刚刚指定的方法。

```typescript
const output = await window.ddClient.execDockerCmd(
  "info",
  "--format",
  '"{{ json . }}"'
);

window.ddClient.spawnDockerCmd("logs", ["-f", "..."], (data, error) => {
  console.log(data.stdout);
});
```
