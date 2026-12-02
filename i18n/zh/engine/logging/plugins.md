---
title: 使用日志驱动程序插件
description: 了解用于扩展和自定义 Docker 日志记录功能的日志驱动程序插件
---

# 使用日志驱动程序插件

Docker 日志记录插件允许您扩展和自定义 Docker 的日志记录功能，超越[内置日志驱动程序](/engine/logging/configure)的能力。日志服务提供商可以[实现自己的插件](/engine/extend/plugins_logging)并将它们放在 Docker Hub 或私有注册表上。本主题展示该日志服务的用户如何配置 Docker 以使用该插件。

## 安装日志驱动程序插件

要安装日志驱动程序插件，请使用 `docker plugin install <org/image>`，使用插件开发者提供的信息。

您可以使用 `docker plugin ls` 列出所有已安装的插件，并且可以使用 `docker inspect` 检查特定插件。

## 将插件配置为默认日志驱动程序

安装插件后，您可以将 Docker 守护进程配置为默认使用它，方法是在 `daemon.json` 中将插件名称设置为 `log-driver` 键的值，如[日志记录概述](/engine/logging/configure#configure-the-default-logging-driver)中所述。如果日志驱动程序支持其他选项，您可以在同一文件中将它们设置为 `log-opts` 数组的值。

## 将容器配置为使用插件作为日志驱动程序

安装插件后，您可以通过在 `docker run` 中指定 `--log-driver` 标志，将容器配置为使用该插件作为其日志驱动程序，如[日志记录概述](/engine/logging/configure#configure-the-logging-driver-for-a-container)中所述。如果日志驱动程序支持其他选项，您可以使用一个或多个 `--log-opt` 标志指定它们，选项名称作为键，选项值作为值。
