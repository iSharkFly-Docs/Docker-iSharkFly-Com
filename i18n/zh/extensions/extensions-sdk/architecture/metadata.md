---
title: 扩展元数据
description: Docker 扩展元数据
---

# 扩展元数据

## metadata.json 文件

`metadata.json` 文件是扩展的入口点。它包含扩展的元数据，例如名称、版本和描述。它还包含构建和运行扩展所需的信息。Docker 扩展的镜像必须在其文件系统的根目录包含一个 `metadata.json` 文件。

`metadata.json` 文件的格式必须为：

```json
{
    "icon": "extension-icon.svg",
    "ui": ...
    "vm": ...
    "host": ...
}
```

`ui`、`vm` 和 `host` 部分是可选的，取决于给定扩展提供的内容。它们描述要安装的扩展内容。

### UI 部分

`ui` 部分定义了添加到 Docker Desktop 仪表板中的新选项卡。它遵循以下形式：

```json
"ui":{
    "dashboard-tab":
    {
        "title":"MyTitle",
        "root":"/ui",
        "src":"index.html"
    }
}
```

`root` 指定扩展镜像文件系统中 UI 代码所在的文件夹。
`src` 指定应在扩展选项卡中加载的入口点。

将来将提供其他 UI 扩展点。

### VM 部分

`vm` 部分定义了在 Desktop 虚拟机内运行的后端服务。它必须定义 `image` 或 `compose.yaml` 文件，以指定在 Desktop 虚拟机中运行哪个服务。

```json
"vm": {
    "image":"${DESKTOP_PLUGIN_IMAGE}"
},
```

当你使用 `image` 时，会为扩展生成默认的 compose 文件。

> `${DESKTOP_PLUGIN_IMAGE}` 是一个特定关键字，提供了一种简单的方式来引用打包扩展的镜像。
> 也可以在此处指定任何其他完整的镜像名称。但是，在许多情况下，使用相同的镜像使扩展开发变得更容易。

```json
"vm": {
    "composefile": "compose.yaml"
},
```

例如，带有卷定义的 Compose 文件如下所示：

```yaml
services:
  myExtension:
    image: ${DESKTOP_PLUGIN_IMAGE}
    volumes:
      - /host/path:/container/path
```

### Host 部分

`host` 部分定义了 Docker Desktop 复制到主机上的可执行文件。

```json
  "host": {
    "binaries": [
      {
        "darwin": [
          {
            "path": "/darwin/myBinary"
          },
        ],
        "windows": [
          {
            "path": "/windows/myBinary.exe"
          },
        ],
        "linux": [
          {
            "path": "/linux/myBinary"
          },
        ]
      }
    ]
  }
```

`binaries` 定义了 Docker Desktop 从扩展镜像复制到主机的二进制文件列表。

`path` 指定镜像文件系统中的二进制文件路径。Docker Desktop 负责将这些文件复制到其自己的位置，JavaScript API 允许调用这些二进制文件。

了解如何[调用可执行文件](/extensions/extensions-sdk/guides/invoke-host-binaries)。
