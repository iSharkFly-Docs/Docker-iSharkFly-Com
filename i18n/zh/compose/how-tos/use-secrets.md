---
title: 在 Docker Compose 中安全管理密钥
description: 了解如何在 Docker Compose 中安全管理运行时和构建时密钥。
---

# 在 Docker Compose 中安全管理密钥

密钥是任何不应通过网络传输或在 Dockerfile 或应用程序源代码中以未加密方式存储的数据，例如密码、证书或 API 密钥。

Docker Compose 提供了一种使用密钥的方法，而无需使用环境变量来存储信息。如果您将密码和 API 密钥作为环境变量注入，则存在无意信息泄露的风险。服务只能在 `services` 顶级元素中通过 `secrets` 属性显式授予时才能访问密钥。

环境变量通常可用于所有进程，并且可能难以跟踪访问。在调试错误时，它们也可能在不知情的情况下被打印在日志中。使用密钥可以降低这些风险。

## 使用密钥

密钥作为文件挂载在容器内的 `/run/secrets/<secret_name>` 中。

> [!NOTE]
>
> 仅 Linux 容器支持密钥。Compose 通过将单个文件绑定挂载到容器中来交付每个密钥，而 Windows 容器仅支持绑定挂载目录。

将密钥放入容器是一个两步过程。首先，使用 [Compose 文件中的顶级 secrets 元素](/reference/compose-file/secrets)定义密钥。接下来，更新您的服务定义以引用它们需要的密钥，使用 [secrets 属性](/reference/compose-file/container-spec#secrets)。Compose 在每个服务的基础上授予对密钥的访问权限。

与其他方法不同，这允许通过标准文件系统权限在服务容器内进行精细的访问控制。

## 示例

### 单服务密钥注入

在以下示例中，frontend 服务被授予对 `my_secret` 密钥的访问权限。在容器中，`/run/secrets/my_secret` 设置为文件 `./my_secret.txt` 的内容。

```yaml
services:
  myapp:
    image: myapp:latest
    secrets:
      - my_secret
secrets:
  my_secret:
    file: ./my_secret.txt
```

### 多服务密钥共享和密码管理

```yaml
services:
   db:
     image: mysql:latest
     volumes:
       - db_data:/var/lib/mysql
     environment:
       MYSQL_ROOT_PASSWORD_FILE: /run/secrets/db_root_password
       MYSQL_DATABASE: wordpress
       MYSQL_USER: wordpress
       MYSQL_PASSWORD_FILE: /run/secrets/db_password
     secrets:
       - db_root_password
       - db_password

   wordpress:
     depends_on:
       - db
     image: wordpress:latest
     ports:
       - "8000:80"
     environment:
       WORDPRESS_DB_HOST: db:3306
       WORDPRESS_DB_USER: wordpress
       WORDPRESS_DB_PASSWORD_FILE: /run/secrets/db_password
     secrets:
       - db_password


secrets:
   db_password:
     file: db_password.txt
   db_root_password:
     file: db_root_password.txt

volumes:
    db_data:
```
在上面的高级示例中：

- 每个服务下的 `secrets` 属性定义要注入到特定容器中的密钥。
- 顶级 `secrets` 部分定义变量 `db_password` 和 `db_root_password`，并提供填充其值的 `file`。
- 每个容器的部署意味着 Docker 在 `/run/secrets/<secret_name>` 下创建绑定挂载，并使用其特定值。

> [!NOTE]
>
> 此处演示的 `_FILE` 环境变量是某些镜像使用的约定，包括 Docker 官方镜像，如 [mysql](https://hub.docker.com/_/mysql) 和 [postgres](https://hub.docker.com/_/postgres)。

### 构建密钥

在以下示例中，`npm_token` 密钥在构建时可用。其值取自 `NPM_TOKEN` 环境变量。

```yaml
services:
  myapp:
    build:
      secrets:
        - npm_token
      context: .

secrets:
  npm_token:
    environment: NPM_TOKEN
```

## 资源

- [熟悉 Compose 的信任模型](/compose/trust-model)
- [Secrets 顶级元素](/reference/compose-file/secrets)
- [服务顶级元素的 Secrets 属性](/reference/compose-file/container-spec#secrets)
- [构建密钥](/build/building/secrets)
