---
title: 验证您的扩展
description: 扩展创建过程的第三步
---

# 验证您的扩展

在分享或发布扩展之前，请验证您的扩展。验证扩展可以确保扩展：

- 使用所需的[镜像标签](/extensions/extensions-sdk/extensions/labels)构建，以便在市场中正确显示
- 安装和运行没有问题

Extensions CLI 允许您在本地安装和运行扩展之前对其进行验证。

验证检查扩展的 `Dockerfile` 是否指定了所有必需的标签，以及元数据文件是否对 JSON 架构文件有效。

要验证，请运行：

```console
$ docker extension validate <name-of-your-extension>
```

如果您的扩展有效，将显示以下消息：

```console
The extension image "name-of-your-extension" is valid
```

在构建镜像之前，也可以仅验证 `metadata.json` 文件：

```console
$ docker extension validate /path/to/metadata.json
```

用于验证 `metadata.json` 文件的 JSON 架构可以在[发布页面](https://github.com/docker/extensions-sdk/releases/latest)下找到。
