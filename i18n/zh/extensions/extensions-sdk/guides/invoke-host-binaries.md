---
title: 调用主机二进制文件
description: 使用扩展 SDK 从前端添加对主机二进制文件的调用。
---

# 调用主机二进制文件

在某些情况下，你的扩展可能需要从主机调用某些命令。例如，你可能想要调用云提供商的 CLI 来创建新资源，或者调用你的扩展提供的工具的 CLI，甚至是你想要在主机上运行的 shell 脚本。

你可以通过使用扩展 SDK 从容器中执行 CLI 来实现这一点。但是这个 CLI 需要访问主机的文件系统，如果它在容器中运行，这既不容易也不快速。

本页描述了如何运行作为扩展一部分发布并部署到主机上的可执行文件（二进制文件、shell 脚本）。由于扩展可以在多个平台上运行，这意味着你需要为所有你想要支持的平台发布可执行文件。

了解更多关于扩展[架构](/extensions/extensions-sdk/architecture/)的信息。

> [!NOTE]
>
> 请注意，扩展使用用户访问权限运行，此 API 不限于扩展元数据的 [host 部分](/extensions/extensions-sdk/architecture/metadata#host-section)中列出的二进制文件（某些扩展可能在用户交互期间安装软件，并调用新安装的二进制文件，即使未在扩展元数据中列出）。

在本示例中，CLI 是一个简单的 `Hello world` 脚本，必须使用参数调用并返回一个字符串。

## 将可执行文件添加到扩展

<Tabs :tabs="[{label:'Mac and Linux',value:'Mac and Linux'},{label:'Windows',value:'Windows'}]">

<TabItem value="Mac and Linux">

为 macOS 和 Linux 创建一个 `bash` 脚本，在文件 `binaries/unix/hello.sh` 中包含以下内容：

```bash
#!/bin/sh
echo "Hello, $1!"
```

</TabItem>

<TabItem value="Windows">

为 Windows 在另一个文件 `binaries/windows/hello.cmd` 中创建一个 `batch script`，包含以下内容：

```bash
@echo off
echo "Hello, %1!"
```

</TabItem>

</Tabs>

然后更新 `Dockerfile`，将 `binaries` 文件夹复制到扩展的容器文件系统中，并使文件可执行。

```dockerfile
# Copy the binaries into the right folder
COPY --chmod=0755 binaries/windows/hello.cmd /windows/hello.cmd
COPY --chmod=0755 binaries/unix/hello.sh /linux/hello.sh
COPY --chmod=0755 binaries/unix/hello.sh /darwin/hello.sh
```

## 从 UI 调用可执行文件

在你的扩展中，使用 Docker Desktop Client 对象[调用 shell 脚本](/extensions/extensions-sdk/dev/api/backend#invoke-an-extension-binary-on-the-host)，该脚本由扩展通过 `ddClient.extension.host.cli.exec()` 函数提供。
在本示例中，二进制文件返回一个字符串作为结果，通过 `result?.stdout` 获得，在扩展视图渲染后立即执行。

<Tabs :tabs="[{label:'React',value:'React'},{label:'Vue',value:'Vue'},{label:'Angular',value:'Angular'},{label:'Svelte',value:'Svelte'}]" group-id="framework">

<TabItem value="React">

```typescript
export function App() {
  const ddClient = createDockerDesktopClient();
  const [hello, setHello] = useState("");

  useEffect(() => {
    const run = async () => {
      let binary = "hello.sh";
      if (ddClient.host.platform === 'win32') {
        binary = "hello.cmd";
      }

      const result = await ddClient.extension.host?.cli.exec(binary, ["world"]);
      setHello(result?.stdout);

    };
    run();
  }, [ddClient]);
    
  return (
    <div>
      {hello}
    </div>
  );
}
```

</TabItem>

<TabItem value="Vue">

> [!IMPORTANT]
>
> 我们还没有 Vue 的示例。[填写表单](https://docs.google.com/forms/d/e/1FAIpQLSdxJDGFJl5oJ06rG7uqtw1rsSBZpUhv_s9HHtw80cytkh2X-Q/viewform?usp=pp_url&entry.1333218187=Vue)
> 让我们知道你是否想要一个 Vue 的示例。

</TabItem>

<TabItem value="Angular">

> [!IMPORTANT]
>
> 我们还没有 Angular 的示例。[填写表单](https://docs.google.com/forms/d/e/1FAIpQLSdxJDGFJl5oJ06rG7uqtw1rsSBZpUhv_s9HHtw80cytkh2X-Q/viewform?usp=pp_url&entry.1333218187=Angular)
> 让我们知道你是否想要一个 Angular 的示例。

</TabItem>

<TabItem value="Svelte">

> [!IMPORTANT]
>
> 我们还没有 Svelte 的示例。[填写表单](https://docs.google.com/forms/d/e/1FAIpQLSdxJDGFJl5oJ06rG7uqtw1rsSBZpUhv_s9HHtw80cytkh2X-Q/viewform?usp=pp_url&entry.1333218187=Svelte)
> 让我们知道你是否想要一个 Svelte 的示例。

</TabItem>

</Tabs>

## 配置元数据文件

主机二进制文件必须在 `metadata.json` 文件中指定，以便 Docker Desktop 在安装扩展时将它们复制到主机上。一旦卸载扩展，复制的二进制文件也会被删除。

```json
{
  "vm": {
    ...
  },
  "ui": {
    ...
  },
  "host": {
    "binaries": [
      {
        "darwin": [
          {
            "path": "/darwin/hello.sh"
          }
        ],
        "linux": [
          {
            "path": "/linux/hello.sh"
          }
        ],
        "windows": [
          {
            "path": "/windows/hello.cmd"
          }
        ]
      }
    ]
  }
}
```

`path` 必须引用容器内二进制文件的路径。
