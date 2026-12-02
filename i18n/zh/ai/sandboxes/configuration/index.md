---
title: 配置 Docker Sandboxes
description: 配置 Docker Sandboxes 设置、凭据、模型、项目环境、GPU 透传、镜像仓库镜像和上游代理。
---

# 配置 Docker Sandboxes

配置凭据以及 Docker Sandboxes 在项目、主机或网络环境中的运行方式。这些设置控制沙箱创建、身份验证和连接。要更改沙箱内的工具和代理配置，请参阅[自定义](/ai/sandboxes/customize/)。

- [设置](/ai/sandboxes/configuration/settings)列出了主机级别的设置、环境变量等效项，以及检查和更改值的命令。
- [凭据](/ai/sandboxes/configuration/credentials)配置沙箱代理的 API 密钥、身份验证凭据和镜像仓库访问权限。
- [模型](/ai/sandboxes/configuration/models)为沙箱代理选择本地模型、托管提供商或自定义推理端点。
- [环境文件](/ai/sandboxes/configuration/environment-files)在 `sbxenv.yaml` 中声明可重用的项目配置，用于本地或云沙箱。
- [GPU 透传](/ai/sandboxes/configuration/gpu-passthrough)配置 Linux 主机和沙箱以支持 NVIDIA GPU 工作负载。
- [镜像仓库镜像](/ai/sandboxes/configuration/registry-mirror)将 Docker Hub 模板、套件和沙箱内 Docker 镜像拉取路由通过组织的镜像仓库镜像。
- [上游代理](/ai/sandboxes/configuration/upstream-proxy)将沙箱和守护进程流量路由通过操作系统或企业代理。
