---
title: 自定义 Compose Bridge
description: 了解如何使用 Go 模板和 Compose 扩展来自定义 Compose Bridge 转换
---

# 自定义 Compose Bridge

> **要求：** Docker Desktop 4.43.0 及更高版本

你可以自定义 Compose Bridge 如何将 Docker Compose 文件转换为特定平台的格式。

本页面解释了 Compose Bridge 如何使用模板来生成 Kubernetes 清单，以及如何为你的特定需求自定义这些模板，或者如何构建你自己的转换。

## 工作原理

Compose Bridge 使用转换功能让你将 Compose 模型转换为其他形式。

转换被打包为 Docker 镜像，它接收完全解析的 Compose 模型作为 `/in/compose.yaml`，并可以在 `/out` 目录下生成任何目标格式文件。

Compose Bridge 包含一个默认的 Kubernetes 转换功能，使用 Go 模板，你可以通过替换或扩展模板来自定义它。

### 模板语法

Compose Bridge 使用模板将 Compose 配置文件转换为 Kubernetes 清单。模板是使用 [Go 模板语法](https://pkg.go.dev/text/template)的纯文本文件。这使得可以插入逻辑和数据，使模板根据 Compose 模型变得动态和可适应。

当执行模板时，它必须生成一个 YAML 文件，这是 Kubernetes 清单的标准格式。可以生成多个文件，只要它们用 `---` 分隔。

每个 YAML 输出文件都以自定义头部标记开始，例如：

```yaml
#! manifest.yaml
```

在以下示例中，模板遍历 `compose.yaml` 文件中定义的服务。对于每个服务，都会生成一个专用的 Kubernetes 清单文件，根据服务命名并包含指定的配置。

```yaml
{{ range $name, $service := .services }}
---
#! {{ $name }}-manifest.yaml
# Generated code, do not edit
key: value
## ...
{{ end }}
```

### 输入模型

你可以通过运行 `docker compose config` 来生成输入模型。

这个规范的 YAML 输出作为 Compose Bridge 转换的输入。在模板中，使用点表示法访问 `compose.yaml` 中的数据，允许你导航嵌套的数据结构。例如，要访问服务的部署模式，你可以使用 `service.deploy.mode`：

 ```yaml
# 遍历 yaml 序列
{{ range $name, $service := .services }}
  # 使用点表示法访问嵌套属性
  {{ if eq $service.deploy.mode "global" }}
kind: DaemonSet
  {{ end }}
{{ end }}
```

你可以查看 [Compose 规范 JSON 架构](https://github.com/compose-spec/compose-go/blob/main/schema/compose-spec.json)以全面了解 Compose 模型。这个架构概述了 Compose 模型中所有可能的配置及其数据类型。

### 辅助函数

作为 Go 模板语法的一部分，Compose Bridge 提供了一组 YAML 辅助函数，旨在高效地操作模板中的数据：

| 函数        | 描述                                                                                               |
| ----------- | -------------------------------------------------------------------------------------------------- |
| `seconds`   | 将[持续时间](/reference/compose-file/extension#specifying-durations)转换为整数（秒）。           |
| `uppercase` | 将字符串转换为大写。                                                                               |
| `title`     | 将每个单词的首字母大写。                                                                           |
| `safe`      | 将字符串转换为安全标识符（将非小写字符替换为 `-`）。                                              |
| `truncate`  | 从列表中删除前 N 个元素。                                                                          |
| `join`      | 使用分隔符将列表元素连接成单个字符串。                                                             |
| `base64`    | 将字符串编码为 base64（用于 Kubernetes secrets）。                                                |
| `map`       | 使用 `"value -> newValue"` 语法映射值。                                                           |
| `indent`    | 将字符串内容缩进 N 个空格。                                                                        |
| `helmValue` | 输出 Helm 风格的模板值。                                                                           |

在以下示例中，模板检查服务是否指定了健康检查间隔，应用 `seconds` 函数将此间隔转换为秒，并将值分配给 `periodSeconds` 属性。

```yaml
{{ if $service.healthcheck.interval }}
            periodSeconds: {{ $service.healthcheck.interval | seconds }}{{ end }}
{{ end }}
```

## 自定义默认模板

由于 Kubernetes 是一个多功能平台，有许多方法可以将 Compose 概念映射到 Kubernetes 资源定义。Compose Bridge 允许你自定义转换以匹配你自己的基础设施决策和偏好，具有不同的灵活性和工作量级别。

### 修改默认模板

你可以提取默认转换 `docker/compose-bridge-kubernetes` 使用的模板：

```console
$ docker compose bridge transformations create --from docker/compose-bridge-kubernetes my-template
``` 

模板被提取到以模板名称命名的目录中，在本例中为 `my-template`。它包括：

- 一个 Dockerfile，让你创建自己的镜像来分发模板
- 一个包含模板文件的目录

根据需要编辑、[添加](#add-your-own-templates)或删除模板。

然后，你可以使用生成的 Dockerfile 将更改打包到新的转换镜像中，然后可以在 Compose Bridge 中使用：

```console
$ docker build --tag mycompany/transform --push .
```

使用你的转换作为替换：

```console
$ docker compose bridge convert --transformations mycompany/transform 
```

#### Model Runner 模板

默认转换还包括用于使用 LLM 的应用程序的模板：

- `model-runner-deployment.tmpl`：生成 Docker Model Runner 的 Kubernetes 部署。自定义它以更改副本计数、镜像标签、资源请求和限制、GPU 调度设置、容忍度或其他环境变量。
- `model-runner-service.tmpl`：构建公开 Docker Model Runner 的服务。更新它以在 `ClusterIP`、`NodePort` 或 `LoadBalancer` 类型之间切换，调整端口，或为 Ingress 和服务网格添加注解。
- `model-runner-pvc.tmpl`：定义用于存储下载模型的持久卷声明。编辑它以设置存储大小、存储类、访问模式或存储提供商所需的卷注解。
- `/overlays/model-runner/kustomization.yaml`：当你将 Model Runner 部署到独立的 Kubernetes 集群时应用的 Kustomize 覆盖层。扩展它以添加标签和注解的补丁，附加 `NetworkPolicies`，或包含额外的清单。
- `/overlays/desktop/deployment.tmpl`：特定于桌面的部署模板，它保持集群内 Model Runner 缩减，并将工作负载指向主机端点。如果你更改桌面端点或想在桌面上部署 Model Runner 而不是依赖主机服务，请调整它。

常见的自定义场景：

- 通过在 `model-runner-deployment.tmpl` 中添加供应商特定的资源请求、限制和节点选择器来启用 GPU 支持。
- 通过编辑 `model-runner-pvc.tmpl` 来设置所需的大小、存储类或访问模式，以增加或调整模型工件的存储。
- 通过在 `model-runner-service.tmpl` 中切换服务类型或在 model-runner 覆盖层中添加 Ingress 注解来在集群外公开 Model Runner。
- 通过 `/overlays/model-runner/kustomization.yaml` 添加标签、注解或 NetworkPolicies 来对齐集群策略。

有关更多详细信息，请参阅[使用 Model Runner](/compose/bridge/use-model-runner)。

### 添加你自己的模板

对于 Compose Bridge 的默认转换不管理的资源，你可以构建自己的模板。

`compose.yaml` 模型可能不提供填充目标清单所需的所有配置属性。如果是这种情况，你可以依赖 Compose 自定义扩展来更好地描述应用程序，并提供无关的转换。

例如，如果你在 `compose.yaml` 文件的服务定义中添加 `x-virtual-host` 元数据，你可以使用以下自定义属性来生成 Ingress 规则：

```yaml
{{ $project := .name }}
#! {{ $name }}-ingress.yaml
# Generated code, do not edit
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: virtual-host-ingress
  namespace: {{ $project }}
spec:
  rules:  
{{ range $name, $service := .services }}
{{ range index $service "x-virtual-host" }}
  - host: ${{ . }}
    http:
      paths:
      - path: "/"
        backend:
          service:
            name: ${{ name }}
            port:
              number: 80  
{{ end }}
{{ end }}
```

一旦打包到 Docker 镜像中，你可以在将 Compose 模型转换为 Kubernetes 时使用此自定义模板以及其他转换：

```console
$ docker compose bridge convert \
    --transformation docker/compose-bridge-kubernetes \
    --transformation mycompany/transform 
```

### 构建你自己的转换

虽然 Compose Bridge 模板使得只需最少的更改就可以轻松自定义，但你可能想要进行重大更改，或依赖现有的转换工具。

Compose Bridge 转换是一个 Docker 镜像，旨在从 `/in/compose.yaml` 获取 Compose 模型，并在 `/out` 下生成平台清单。这个简单的契约使得使用 [Kompose](https://kompose.io/) 捆绑替代转换变得容易：

```Dockerfile
FROM alpine

# 从 github 发布页面获取 kompose
RUN apk add --no-cache curl
ARG VERSION=1.32.0
RUN ARCH=$(uname -m | sed 's/armv7l/arm/g' | sed 's/aarch64/arm64/g' | sed 's/x86_64/amd64/g') && \
    curl -fsL \
    "https://github.com/kubernetes/kompose/releases/download/v${VERSION}/kompose-linux-${ARCH}" \
    -o /usr/bin/kompose
RUN chmod +x /usr/bin/kompose

CMD ["/usr/bin/kompose", "convert", "-f", "/in/compose.yaml", "--out", "/out"]
```

这个 Dockerfile 捆绑了 Kompose，并根据 Compose Bridge 转换契约定义了运行此工具的命令。
