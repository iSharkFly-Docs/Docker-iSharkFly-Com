---
title: Docker Compose 中使用环境变量的最佳实践
description: 有关在 Compose 中设置、使用和管理环境变量的最佳方式的说明
---

# Docker Compose 中使用环境变量的最佳实践

#### 安全处理敏感信息

谨慎对待在环境变量中包含敏感数据。考虑使用 [Secrets](/compose/how-tos/use-secrets) 来管理敏感信息。

#### 了解环境变量优先级

注意 Docker Compose 如何处理来自不同源（`.env` 文件、shell 变量、Dockerfile）的[环境变量优先级](/compose/how-tos/environment-variables/envvars-precedence)。

#### 使用特定的环境文件

考虑应用程序如何适应不同的环境。例如开发、测试、生产环境，并根据需要使用不同的 `.env` 文件。

#### 了解插值
   
理解 compose 文件中[插值](/compose/how-tos/environment-variables/variable-interpolation)的工作原理，以实现动态配置。

#### 命令行覆盖
    
请注意，在启动容器时，可以从命令行[覆盖环境变量](/compose/how-tos/environment-variables/set-environment-variables#cli)。这对于测试或临时更改很有用。
