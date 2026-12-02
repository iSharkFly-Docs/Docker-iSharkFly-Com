---
title: Docker Desktop 允许列表
description: Docker Desktop 在组织内正常运行所需的域名 URL 列表。
---

# Docker Desktop 允许列表

> **面向：**管理员

本页包含您需要添加到防火墙允许列表中的域名 URL，以确保 Docker Desktop 在您的组织内正常工作。

## 需要允许的域名 URL

| 域名                                                                              | 描述                                  |
| ------------------------------------------------------------------------------------ | -------------------------------------------- |
| https://notify.bugsnag.com                                                           | 错误报告                                |
| https://sessions.bugsnag.com                                                         | 错误报告                                |
| https://auth.docker.io                                                               | 身份认证                               |
| https://cdn.auth0.com                                                                | 身份认证                               |
| https://login.docker.com                                                             | 身份认证                               |
| https://auth.docker.com                                                              | 身份认证                               |
| https://desktop.docker.com                                                           | 更新                                       |
| https://hub.docker.com                                                               | Docker Hub                                   |
| https://registry-1.docker.io                                                         | Docker 拉取/推送                             |
| https://production.cloudfront.docker.com                                             | Docker 拉取/推送                             |
| https://docker-pinata-support.s3.amazonaws.com                                       | 故障排除                              |
| https://api.dso.docker.com                                                           | Docker Scout 服务                         |
| https://api.docker.com                                                               | 新 API                                      |
| https://api.offload.docker.com                                                       | Docker Offload                               |
| https://api.sandboxes-cloud.docker.com                                               | Docker Offload                               |
| https://dhi.io                                                                       | Docker 加固镜像                       |
| https://registry.scout.docker.com                                                    | Docker Scout DHI 认证注册表   |
| https://ai-backend-service.docker.com                                                | [Gordon](/ai/gordon/)       |
