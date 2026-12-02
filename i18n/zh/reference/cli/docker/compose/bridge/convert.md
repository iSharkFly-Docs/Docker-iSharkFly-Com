---
title: docker compose bridge convert
description: 将 compose 文件转换为 Kubernetes 清单、Helm 图表或其他模型
---

# docker compose bridge convert

**描述：** 将 compose 文件转换为 Kubernetes 清单、Helm 图表或其他模型


**用法：** `docker compose bridge convert`

## 描述

将 compose 文件转换为 Kubernetes 清单、Helm 图表或其他模型


## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `-o`, `--output` | `out` | Kubernetes 资源的输出目录 |
| `--templates` |  | 包含转换模板的目录 |
| `-t`, `--transformation` |  | 应用到 compose 模型的转换（默认：docker/compose-bridge-kubernetes） |
| `-y`, `--yes` |  | 对输出目录覆盖提示自动回答"是"。用于脚本/CI 中无法进行交互式确认的场景 |
