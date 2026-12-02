---
title: Secrets
description: 探索 secrets 顶级元素可以具有的所有属性。
---

# Secrets

Secrets 是 [Configs](/reference/compose-file/configs) 的一种变体,专注于敏感数据,并针对这种使用场景有特定的约束。

服务只能在 `services` 顶级元素内通过 [`secrets` 属性](/reference/compose-file/container-spec#secrets)明确授权时才能访问 secrets。

顶级 `secrets` 声明定义或引用授予 Compose 应用程序中服务的敏感数据。secret 的来源可以是 `file` 或 `environment`。

- `file`: 使用指定路径上的文件内容创建 secret。
- `environment`: 使用主机上环境变量的值创建 secret。这仅由 Docker Compose 支持。使用 [`docker stack deploy`](/engine/swarm/stack-deploy) 部署时不支持此功能。
 

## 示例 1

当部署应用程序时,通过将 `server.cert` 的内容注册为平台 secret,创建 `server-certificate` secret 为 `<project_name>_server-certificate`。

```yml
secrets:
  server-certificate:
    file: ./server.cert
```

## 示例 2

当部署应用程序时,通过将 `OAUTH_TOKEN` 环境变量的内容注册为平台 secret,创建 `token` secret 为 `<project_name>_token`。

```yml
secrets:
  token:
    environment: "OAUTH_TOKEN"
```

> [!NOTE]
> 使用 `docker stack deploy` 部署时不支持 `environment` secrets。
> 请改用 `file` 或 `external` 作为 secret 来源。

## 其他资源

有关更多信息,请参阅[如何在 Compose 中使用 secrets](/compose/how-tos/use-secrets)。
