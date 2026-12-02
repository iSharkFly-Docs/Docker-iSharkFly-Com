---
title: README
---

# Docker Agent 工作负载 kit（v3）

此源 kit 为 Docker Agent 沙箱镜像添加了 sbx 原生的网络、凭证、共享技能、上下文和会话声明。`version` 是示例 kit 的版本，而不是 Docker Agent 二进制文件的版本。在发布您自己的 kit 时，将基础镜像固定到发布版本或摘要。

从仓库根目录，使用支持 v3 的 sbx：

```console
docker agent run --sandbox \
  --sandbox-kit ./docs/configuration/sandbox/kit default
```

使用重复的 `--kit REF` 添加 v3 混入，使用 `--kit-arg KEY=VALUE` 添加参数。工作负载必须在 PATH 上保留 `docker-agent`：Docker Agent 执行自己的 `run` 命令，而不是工作负载的默认入口点。

对于云执行，使用启用云功能的 sbx 并将 `--sandbox` 更改为 `--cloud`。在使用内置 `default` 代理时还要传递 `--model openai/gpt-5.6`。工作区是远程的，不是当前目录的副本。通过 `sbx --cloud secret` 配置云提供者密钥；对于此示例，使用 `sbx --cloud secret set openai`（从 stdin 读取）存储 OpenAI 密钥。不会转发主机 API 密钥。镜像提供非密钥 `OPENAI_API_KEY=proxy-managed` 哨兵，以便 Docker Agent 可以发现 OpenAI，即使上传的 kit 注入没有从凭证功能派生环境变量。当前 sbx 上传/组装的镜像路径会删除可选的 kit 凭证绑定并拒绝必需的绑定。单独的可选凭证声明**不能**保证经过身份验证的模型访问：配置与您的工作负载和后端配合使用的云密钥/策略。共享技能功能是可选的，因为云沙箱无法挂载主机的技能存储。

此示例允许 OpenAI、models.dev 和 Docker Hub 出口。为其他提供者、工具下载、git 主机或私有注册表扩展策略。代理必须启用本地技能和/或 `add_prompt_files: [AGENTS.md]` 才能使用相应的 sbx 提供的资源。
