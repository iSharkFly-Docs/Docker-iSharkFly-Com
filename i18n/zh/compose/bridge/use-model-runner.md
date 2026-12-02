---
title: 在 Compose Bridge 中使用 Docker Model Runner
description: 如何在 Compose Bridge 中使用 Docker Model Runner 实现一致的部署
---

# 在 Compose Bridge 中使用 Docker Model Runner

Compose Bridge 支持模型感知部署。它可以部署和配置 Docker Model Runner，这是一个托管和服务机器学习 LLM 的轻量级服务。

这减少了 LLM 启用服务的手动设置，并在 Docker Desktop 和 Kubernetes 环境中保持部署的一致性。

如果你的 `compose.yaml` 文件中有一个 `models` 顶级元素，Compose Bridge 会：

- 自动为每个模型的端点和名称注入环境变量。
- 为 Docker Desktop 和 Kubernetes 配置不同的模型端点。
- 在 Helm 值中启用时，可选地在 Kubernetes 中部署 Docker Model Runner

## 配置 model runner 设置

使用生成的 Helm Charts 部署时，你可以通过 Helm 值控制 model runner 配置。

```yaml
# Model Runner 设置
modelRunner:
    # Docker Desktop 设置为 false（使用主机实例）
    # 独立 Kubernetes 集群设置为 true
    enabled: false
    # enabled=false 时使用的端点（Docker Desktop）
    hostEndpoint: "http://host.docker.internal:12434/engines/v1/"
    # enabled=true 时的部署设置
    image: "docker/model-runner:latest"
    imagePullPolicy: "IfNotPresent"
    # GPU 支持
    gpu:
        enabled: false
        vendor: "nvidia" # nvidia 或 amd
        count: 1
    # 节点调度（根据需要取消注释和自定义）
    # nodeSelector:
    #   accelerator: nvidia-tesla-t4
    # tolerations: []
    # affinity: {}

    # 安全上下文
    securityContext:
        allowPrivilegeEscalation: false
    # 环境变量（根据需要取消注释和添加）
    # env:
    #   DMR_ORIGINS: "http://localhost:31246"
    resources:
        limits:
            cpu: "1000m"
            memory: "2Gi"
        requests:
            cpu: "100m"
            memory: "256Mi"
    # 模型存储
    storage:
        size: "100Gi"
        storageClass: "" # 空值使用默认存储类
    # 预拉取的模型
    models:
        - ai/qwen2.5:latest
        - ai/mxbai-embed-large
```

## 部署 model runner

### Docker Desktop

当 `modelRunner.enabled` 为 `false` 时，Compose Bridge 会配置你的工作负载连接到在主机上运行的 Docker Model Runner：

```text
http://host.docker.internal:12434/engines/v1/
```

端点会自动注入到你的服务容器中。

### Kubernetes

当 `modelRunner.enabled` 为 `true` 时，Compose Bridge 使用生成的清单在集群中部署 Docker Model Runner，包括：

- Deployment：运行 `docker-model-runner` 容器
- Service：公开端口 `80`（映射到容器端口 `12434`）
- `PersistentVolumeClaim`：存储模型文件

`modelRunner.enabled` 设置还决定集群内 `model-runner-deployment` 的副本数：

- 当为 `true` 时，Kubernetes 部署副本计数设置为 1，Docker Model Runner 在集群中部署。
- 当为 `false` 时，Kubernetes 部署副本计数为 0（没有集群内 Model Runner）。在 Docker Desktop 上，工作负载仍然连接到上面描述的主机 Model Runner。
