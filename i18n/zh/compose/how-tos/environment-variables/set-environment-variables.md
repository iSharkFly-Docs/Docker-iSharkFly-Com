---
title: 在容器环境中设置环境变量
description: 如何使用 Compose 设置、使用和管理环境变量
---

# 在容器环境中设置环境变量

容器的环境在服务配置中没有显式条目之前不会被设置。使用 Compose，您可以通过两种方式在 Compose 文件中为容器设置环境变量。

>[!TIP]
>
> 不要使用环境变量将敏感信息（如密码）传递给容器。请改用 [secrets](/compose/how-tos/use-secrets)。


## 使用 `environment` 属性

您可以使用 `compose.yaml` 中的 [`environment` 属性](/reference/compose-file/container-spec#environment)直接在容器环境中设置环境变量。

它同时支持列表和映射语法：

```yaml
services:
  webapp:
    environment:
      DEBUG: "true"
```
等同于 
```yaml
services:
  webapp:
    environment:
      - DEBUG=true
```

有关如何使用的更多示例，请参阅 [`environment` 属性](/reference/compose-file/container-spec#environment)。

### 附加信息 

- 您可以选择不设置值，而是将 shell 中的环境变量直接传递给容器。它的工作方式与 `docker run -e VARIABLE ...` 相同：
  ```yaml
  web:
    environment:
      - DEBUG
  ```
容器中 `DEBUG` 变量的值取自运行 Compose 的 shell 中相同变量的值。请注意，在这种情况下，如果 shell 环境中未设置 `DEBUG` 变量，不会发出警告。

- 您还可以利用[插值](/compose/how-tos/environment-variables/variable-interpolation#interpolation-syntax)。在下面的示例中，结果与上面类似，但如果在 shell 环境或项目目录的 `.env` 文件中未设置 `DEBUG` 变量，Compose 会给出警告。

  ```yaml
  web:
    environment:
      - DEBUG=${DEBUG}
  ```

## 使用 `env_file` 属性

也可以使用 [`.env` 文件](/compose/how-tos/environment-variables/variable-interpolation#env-file)和 [`env_file` 属性](/reference/compose-file/container-spec#env_file)来设置容器的环境。

```yaml
services:
  webapp:
    env_file: "webapp.env"
```

使用 `.env` 文件可以让您使用相同的文件供简单的 `docker run --env-file ...` 命令使用，或者在多个服务中共享相同的 `.env` 文件，而无需复制冗长的 `environment` YAML 块。

它还可以帮助您将环境变量与主配置文件分开，提供更有组织且安全的方式来管理敏感信息，因为您不需要将 `.env` 文件放在项目根目录中。

[`env_file` 属性](/reference/compose-file/container-spec#env_file)还允许您在 Compose 应用程序中使用多个 `.env` 文件。

`env_file` 属性中指定的 `.env` 文件路径是相对于 `compose.yaml` 文件的位置。

> [!IMPORTANT]
>
> `.env` 文件中的插值是 Docker Compose CLI 功能。
>
> 运行 `docker run --env-file ...` 时不支持。

### 附加信息 

- 如果指定了多个文件，它们会按顺序求值，并且可以覆盖前面文件中设置的值。
- 从 Docker Compose 2.24.0 版本开始，您可以使用 `required` 字段将 `env_file` 属性定义的 `.env` 文件设置为可选。当 `required` 设置为 `false` 且 `.env` 文件缺失时，Compose 会静默忽略该条目。
  ```yaml
  env_file:
    - path: ./default.env
      required: true # 默认值
    - path: ./override.env
      required: false
  ``` 
- 从 Docker Compose 2.30.0 版本开始，您可以使用 `format` 属性为 `env_file` 使用替代文件格式。有关更多信息，请参阅 [`format`](/reference/compose-file/container-spec#format)。
- `.env` 文件中的值可以通过使用 [`docker compose run -e`](#set-environment-variables-with-docker-compose-run---env) 从命令行覆盖。

## 使用 `docker compose run --env` 设置环境变量

类似于 `docker run --env`，您可以使用 `docker compose run --env` 或其缩写形式 `docker compose run -e` 临时设置环境变量：

```console
$ docker compose run -e DEBUG=1 web python console.py
```

### 附加信息 

- 您还可以通过不给变量赋值来从 shell 或环境文件传递变量：

  ```console
  $ docker compose run -e DEBUG web python console.py
  ```

容器中 `DEBUG` 变量的值取自运行 Compose 的 shell 或环境文件中相同变量的值。

## 更多资源

- [了解环境变量优先级](/compose/how-tos/environment-variables/envvars-precedence)。
- [设置或更改预定义的环境变量](/compose/how-tos/environment-variables/envvars)
- [探索最佳实践](/compose/how-tos/environment-variables/best-practices)
- [了解插值](/compose/how-tos/environment-variables/variable-interpolation)
