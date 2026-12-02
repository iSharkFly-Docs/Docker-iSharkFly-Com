---
title: 通过 CLI 使用 Gordon
description: 通过 docker ai 命令访问和使用 Gordon
---

# 通过 CLI 使用 Gordon

> **要求：** Docker Desktop [4.74.0](/desktop/release-notes#4740) 或更高版本

`docker ai` 命令为 Gordon 提供终端用户界面（TUI），
将 AI 辅助功能直接集成到您的终端中。

## 基本用法

启动交互式 TUI：

```console
$ docker ai
```

这将打开 Gordon 的终端界面，您可以在其中输入提示、批准操作，
并继续具有完整上下文的对话。

&lt;script src="https://asciinema.org/a/9kvZFH9LO9ZVDpwS.js" id="asciicast-9kvZFH9LO9ZVDpwS" async="true">&lt;/script>

直接传递提示作为参数：

```console
$ docker ai "列出我正在运行的容器"
```

使用 `/exit` 或 <kbd>Ctrl+C</kbd> 退出 TUI。

## 工作目录

工作目录设置 Gordon 文件操作的默认上下文。

Gordon 使用您当前的 shell 目录作为工作目录：

```console
$ cd ~/my-project
$ docker ai
```

使用 `-C` 或 `--working-dir` 覆盖：

```console
$ docker ai -C ~/different-project
```

## 禁用 Gordon

Gordon CLI 是 Docker Desktop 的一部分。要禁用它，请在 Docker Desktop
设置中禁用 Gordon：

1. 打开 Docker Desktop 设置。
2. 导航到 **AI** 部分。
3. 取消选中**启用 Gordon**选项。
4. 选择**应用**。

## 命令

`docker ai` 命令包含多个子命令：

交互模式（默认）：

```console
$ docker ai
```

打开 TUI 进行对话交互。

版本：

```console
$ docker ai version
```

显示 Gordon 版本。

反馈：

```console
$ docker ai feedback
```

在浏览器中打开反馈表单。
