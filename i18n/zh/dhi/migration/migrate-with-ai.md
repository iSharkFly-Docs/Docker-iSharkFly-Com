---
title: migrate-with-ai
---

# migrate-with-ai

--- 
title: 使用 Gordon 迁移
linktitle: AI 辅助迁移
description: 使用 Gordon 自动将您的 Dockerfile 迁移到 Docker Hardened Images
weight: 15
keywords: ai assistant, migrate Dockerfile, docker hardened images, automated migration
params:
  sidebar:
    badge:
      color: violet
      text: 实验性
---

> **可用性：** 实验性  
> **要求：** Docker Desktop [4.38.0](/desktop/release-notes#4380) 或更高版本

您可以使用 Gordon 自动将 Dockerfile 迁移到使用 Docker Hardened Images (DHI)。

1. 确保 Gordon 已[启用](/ai/gordon/#enable-ask-gordon)。
2. 在终端中，导航到包含 Dockerfile 的目录。
3. 开始与助手对话：
   ```bash
   docker ai
   ```
4. 输入：
   ```console
   "Migrate my dockerfile to DHI"
   ```
5. 跟随与助手的对话。助手将编辑您的 Dockerfile，因此当它请求访问文件系统等权限时，输入 `yes` 以允许助手继续。

当迁移完成时，您会看到成功消息：

```text
The migration to Docker Hardened Images (DHI) is complete. The updated Dockerfile
successfully builds the image, and no vulnerabilities were detected in the final image.
The functionality and optimizations of the original Dockerfile have been preserved.
```

> [!IMPORTANT]
>
> 与任何 AI 工具一样，您必须验证助手的编辑并测试您的镜像。
