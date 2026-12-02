---
title: 套件创作模式
description: 构建携带工具所需访问权限的可重用套件，在设置期间准备证书和存储，并为团队提供有用的选项。
---

# 套件创作模式

> **可用性：** 早期访问

当您将工具打包为套件时，目标是让它在任何地方添加时都能工作。这些模式展示如何包含它需要的访问权限，为每个沙箱准备它，并为团队提供有用的选项，而无需要求他们自己组装环境。

## 将运行时访问与工具保持在一起

将工具的网络规则和凭据请求保留在安装它的混入中。例如，Claude Code 混入可以打包可执行文件，允许访问 Anthropic API，并请求 API 密钥。当您将其添加到另一个工作负载时，这些要求会跟随工具。

用户仍然需要提供凭据并批准访问。有关完整示例，请参阅[构建工具混入](/ai/sandboxes/customize/author/tool-mixins)。

## 发布开发服务

对于在本地沙箱中启动开发服务器的套件，请求自动分配的主机端口，以便用户无需批准每次发布即可访问服务。将此授权添加到套件描述符，并在创建沙箱时包含该套件：

```yaml
capabilities:
  - type: com.docker.sandbox/api@1
    config:
      operation: ports.publish
      approval: none
```

服务监听端口 8080 时，在沙箱内运行此请求：

```console
$ curl --noproxy '*' --max-time 60 --fail-with-body \
    -H 'Content-Type: application/json' \
    --data '[{"sandbox_port":8080}]' \
    "${HTTP_PROXY%/}/_sbx/api/ports"
```

响应给出分配的 `host_ip` 和 `host_port`。主机绑定仅限本地回环并使用临时端口，因为省略了 `host_port`。它在沙箱停止时消失，不会在下次启动时恢复。

## 将构建工具排除在混入之外

在一个 Dockerfile 阶段构建工具，然后将可执行文件复制到空阶段。每个沙箱获得工具，而不会同时获得其编译器和源代码：

```yaml [gojq/gojq.yaml]
# syntax=docker/sandbox-kit:3
schemaVersion: "3"
kind: mixin
provides: ["gojq@0.12.17"]

build: |
  FROM golang:1.25 AS build
  RUN CGO_ENABLED=0 go install github.com/itchyny/gojq/cmd/gojq@v0.12.17

  FROM scratch
  COPY --from=build /go/bin/gojq /usr/local/bin/gojq
```

`CGO_ENABLED=0` 构建 gojq 而不依赖工作负载的 C 库。`FROM scratch` 从空开始最终阶段，因此它只包含您复制的二进制文件。`provides` 条目告诉其他套件此混入安装的 gojq 版本。

## 在组合套件后运行设置

某些设置需要来自工作负载的工具或文件。在混入中打包您能打包的，然后使用 install 钩子在所有套件的文件就位后完成设置。例如，在混入中带来内部证书颁发机构 (CA) 证书并在工作负载的信任存储中注册它：

```yaml [internal-ca/internal-ca.yaml]
# syntax=docker/sandbox-kit:3
schemaVersion: "3"
kind: mixin

build: |
  FROM scratch
  COPY internal-ca.crt /usr/local/share/ca-certificates/team-internal-ca.crt

capabilities:
  - type: com.docker.sandbox/lifecycle@1
    config:
      install:
        - command: update-ca-certificates
          user: "0"
```

将您的 PEM 编码 CA 保存为描述符旁边的 `internal-ca.crt`，并将混入与提供 `update-ca-certificates` 的工作负载（如 Docker 的 shell 套件）一起使用。钩子在所有套件文件存在后、代理启动之前，以 root 身份更新工作负载的信任存储。

```console
$ sbx run docker.io/sbx/shell:1.0.0 --kit ./internal-ca
```

## 在存储挂载后填充

在路径挂载存储会隐藏镜像在那里已有的任何文件。要给工具一些初始数据，请将该数据保存在镜像的其他位置，并在 install 钩子中将其复制到挂载的目录。首先检查目标文件是否存在，以便保留用户所做的任何更改：

```yaml [tool-state/tool-state.yaml]
# syntax=docker/sandbox-kit:3
schemaVersion: "3"
kind: mixin

build: |
  FROM scratch
  COPY defaults.json /usr/share/company-cli/defaults.json

capabilities:
  - type: com.docker.sandbox/volume@1
    config:
      path: /home/agent/.company-cli
      size: 1g
  - type: com.docker.sandbox/lifecycle@1
    config:
      install:
        - command: |
            set -eu
            if [ ! -e /home/agent/.company-cli/config.json ]; then
              chown 1000:1000 /home/agent/.company-cli
              install -o 1000 -g 1000 -m 0644 /usr/share/company-cli/defaults.json /home/agent/.company-cli/config.json
            fi
          user: "0"
```

将您工具的初始配置保存为描述符旁边的 `defaults.json`。使用带有 `chown` 和 `install` 的工作负载，如 Docker 的 shell 套件。钩子使目录和配置文件对代理可写。如果卷已有配置文件，钩子保持其内容不变。

### 配置卷

在本地沙箱中，持久卷（`volume@1` 且 `tmpfs: false`）在重启、套件更新和沙箱删除后保留数据。当沙箱名称、套件来源和卷路径匹配时，Docker Sandboxes 重新附加卷。更改卷路径会给它单独的存储，因此当您希望用户保留数据时，请在各套件版本之间保持路径稳定。

对于已发布的套件，更改标签或摘要保留相同的套件来源。对于 Git 来源，仓库和套件子目录必须保持相同；对于本地来源，源目录必须保持相同。Tmpfs 内容在沙箱停止时丢弃。

此示例分配 `1g` 空间。如果您省略 `size`，`sbx` 分配 `512m`。

当您的工具需要特定的所有权或权限时，使用 install 钩子，如此示例。在重用卷时使初始化保留现有文件和权限。有关存储选项，请参阅上游[卷定义](https://github.com/docker/sandbox-kit-spec/blob/main/docs/spec/capabilities/com.docker.sandbox/volume@1.md)。

要将初始文件复制到挂载的工作区，请使用 `WORKSPACE_DIR` 作为目的地并[在钩子环境中声明它](/ai/sandboxes/customize/author/#choose-when-setup-runs)。

## 发布具有可配置选项的固定组件

为您的团队选择兼容的代理和工具版本，然后将它们发布为套件集。为用户可以更改而无需替换这些组件的设置公开参数，如模型或代码检查器模式。将版本选择固定在已发布的镜像中。

有关参数语法和约束，请参阅[配置组件参数](/ai/sandboxes/customize/author/kit-sets#configure-component-arguments)。
