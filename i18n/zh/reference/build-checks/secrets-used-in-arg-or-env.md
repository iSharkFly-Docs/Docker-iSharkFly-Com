---
title: SecretsUsedInArgOrEnv
description: 敏感数据不应在 ARG 或 ENV 命令中使用
---

# SecretsUsedInArgOrEnv

## 输出

```text
Potentially sensitive data should not be used in the ARG or ENV commands
```

## 描述

虽然在本地开发期间通过环境变量将密钥传递给运行的进程是常见的做法,但在 Dockerfile 中使用 `ENV` 或 `ARG` 设置密钥是不安全的,因为它们会持久保存在最终镜像中。
此规则报告 `ENV` 和 `ARG` 键表明它们包含敏感数据的违规情况。

您应该使用密钥挂载而不是 `ARG` 或 `ENV`,密钥挂载以安全的方式将密钥公开给您的构建,并且不会持久保存在最终镜像或其元数据中。
请参阅[构建密钥](/build/building/secrets)。

## 示例

❌ 错误: 使用 ARG 传递 AWS 凭证。

```dockerfile
ARG AWS_ACCESS_KEY_ID
ARG AWS_SECRET_ACCESS_KEY
RUN aws s3 cp s3://my-bucket/file .
```

✅ 正确: 使用带有环境变量的密钥挂载。

```dockerfile
RUN --mount=type=secret,id=aws_key_id,env=AWS_ACCESS_KEY_ID \
    --mount=type=secret,id=aws_secret_key,env=AWS_SECRET_ACCESS_KEY \
    aws s3 cp s3://my-bucket/file .
```

要使用这些密钥进行构建:

```console
$ docker buildx build \
    --secret id=aws_key_id,env=AWS_ACCESS_KEY_ID \
    --secret id=aws_secret_key,env=AWS_SECRET_ACCESS_KEY .
```
