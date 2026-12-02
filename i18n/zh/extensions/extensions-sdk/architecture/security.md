---
title: 扩展安全性
description: 扩展安全模型的各个方面
---

# 扩展安全性

## 扩展能力

扩展可以具有以下可选部分：
* Docker Desktop 仪表板中显示的 HTML 或 JavaScript 用户界面
* 作为容器运行的后端部分
* 部署在主机上的可执行文件。

扩展以与 Docker Desktop 用户相同的权限执行。扩展能力包括运行任何 Docker 命令（包括运行容器和挂载文件夹）、运行扩展二进制文件以及访问运行 Docker Desktop 的用户可访问的机器上的文件。
请注意，扩展不限于执行它们在扩展元数据的 [host 部分](/extensions/extensions-sdk/architecture/metadata#host-section)中列出的二进制文件：由于这些二进制文件可以包含作为用户运行的任何代码，因此它们可以依次执行任何其他命令，只要用户有权执行它们。

扩展 SDK 提供了一组 JavaScript API 来从扩展 UI 代码调用命令或调用这些二进制文件。扩展还可以提供后端部分，在后台启动长期运行的容器。

> [!IMPORTANT]
>
> 在安装扩展时，请确保你信任扩展的发布者或作者，因为扩展具有与运行 Docker Desktop 的用户相同的访问权限。
