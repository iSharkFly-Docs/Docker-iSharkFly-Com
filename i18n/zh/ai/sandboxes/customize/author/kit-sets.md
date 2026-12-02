---
title: 组合套件集
description: 将已发布的工作负载和混入组合成套件集，配置共享设置和参数，并为团队发布它。
---

# 组合套件集

> **可用性：** 早期访问

套件集为您的团队提供一个可运行的套件，包含您选择的工具和版本。您列出要包含的套件，添加组合环境需要的任何设置，然后发布结果。套件集还可以运行设置命令、提供代理说明，并提供选择，如使用哪个模型。

当您想要共享套件组合并在一个地方管理其设置时，请使用套件集。组件可以是您团队发布的套件或其他发布者的套件。发布套件集时，您需要 Docker Buildx 和可以推送的注册表命名空间。

## 选择组件

套件集可以包含一个工作负载和任意数量的混入。它们一起提供完整的沙箱环境。您还可以制作仅包含混入的套件集，共享用户使用 `--kit` 添加到工作负载的工具和设置。

选择可以一起工作的 v3 套件。例如，您可以将代理工作负载与代码检查器混入和添加团队配置的混入组合。要打包您自己的工具，请参阅[构建工具混入](/ai/sandboxes/customize/author/tool-mixins)。

在组合套件集之前，您可以使用 `sbx run` 和 `--kit` 一起尝试工作负载和混入。请参阅[添加混入](/ai/sandboxes/customize/use-kits#add-mixins)。如果一个套件依赖另一个，Docker Sandboxes 首先应用依赖项。更改 `--kit` 标志或套件集中条目的顺序不会更改该顺序。

## 编写套件集描述符

套件集描述符使用 `kind: set` 并在 `kits:` 下列出其组件。例如，此描述符将 Docker 的 Codex 工作负载与混入组合：

```yaml [codex-tools/codex-tools.yaml]
# syntax=docker/sandbox-kit:3
schemaVersion: "3"
kind: set
displayName: Codex with tools
version: "1.0.0"

kits:
  - ref: docker.io/sbx/codex:0.155.1
  - ref: <MIXIN_REFERENCE>
```

将 `<MIXIN_REFERENCE>` 替换为已发布的 v3 混入的完整镜像引用。选择不同的工作负载引用以使用另一个代理或环境。组件提供自己的网络规则和凭据请求，因此套件集不需要重复它们。

套件集从 `kits:` 列表获取其软件和文件。它没有 Dockerfile、`dockerfile:` 字段或 `build:` 块。要包含更多软件或静态文件，请将它们打包在工作负载或混入中，发布该套件，然后将其添加到列表中。

每个 `ref` 必须是已发布的注册表引用。本地路径和 Git URL 不被接受作为组件，即使从本地源构建套件集也是如此。

## 向套件集添加运行时访问

您可以让组合环境访问超出其组件请求的服务。例如，要让代理从内部注册表下载包，请将此网络功能添加到套件集的描述符：

```yaml
capabilities:
  - type: com.docker.sandbox/network-policy@1
    config:
      runtime:
        allow:
          - packages.company.example:443
```

将示例域名替换为您的注册表主机。只要沙箱的策略允许，该规则就允许访问。如果注册表还需要身份验证，请添加凭据请求。请参阅[套件声明的服务](/ai/sandboxes/configuration/credentials#services-declared-by-kits)。

将工具所需的访问保留在该工具的套件中，这样它的访问规则在与另一个工作负载一起使用时会跟随它。将组合环境共享的设置放在套件集上，如访问团队的包注册表。您还可以在套件集上添加设置命令、生成配置文件、提供说明和定义参数。

## 构建和发布套件集

在发布之前，[检查组件之间的文件冲突](#检查文件冲突)。

通过将其描述符传递给 Docker Buildx 来构建和发布套件集。对于 `codex-tools/codex-tools.yaml` 的描述符：

```console
$ docker login
$ docker buildx build ./codex-tools -f ./codex-tools/codex-tools.yaml \
    -t docker.io/<NAMESPACE>/codex-tools:1.0.0 --push
```

将路径替换为您的套件集的源目录和描述符，`<NAMESPACE>` 替换为您可以推送的 Docker Hub 命名空间。

构建拉取列出的套件，检查它们声明的要求，并组合它们的文件和设置。如果缺少依赖项、两个套件在 `provides` 中声明相同的功能，或多个套件是工作负载，则失败。

包含工作负载的套件集发布为 `kind: workload`。仅包含混入的套件集发布为 `kind: mixin`。您的团队可以像使用任何其他工作负载或混入一样使用结果。已发布的套件在 `kits:` 中记录每个组件的确切镜像摘要。只有源描述符使用 `kind: set`。

## 运行套件集

通过将其镜像引用传递给 `sbx run` 来运行包含工作负载的已发布套件集，就像对单个工作负载一样：

```console
$ sbx run <SET_REFERENCE> --name my-project
```

沙箱包含套件集中打包的工作负载和所有混入。您不需要使用 `--kit` 单独列出这些混入。

对于仅包含混入的套件集，使用 `--kit` 将其添加到工作负载：

```console
$ sbx run <WORKLOAD_REFERENCE> --kit <SET_REFERENCE> --name my-project
```

身份验证取决于套件集中的套件。检查它们的文档了解所需的凭据，将这些凭据存储在主机上，并在提示时批准访问。有关身份验证选项和准备无人值守运行，请参阅[凭据配置](/ai/sandboxes/configuration/credentials)。

要控制代理的基础镜像或启动命令，请参阅[构建代理工作负载](/ai/sandboxes/customize/author/build-an-agent)。

## 配置组件参数

您可以让团队更改设置，而无需更改包含的套件。例如，他们可能需要选择代码检查器是检查还是修复文件，同时使用您选择的代码检查器版本。

套件集控制用户可以更改哪些组件参数。您可以在发布套件集时固定参数值，或将其公开为套件集上的参数，以便用户在创建沙箱时选择值。

更改描述符中的参数定义后，重建并发布套件集。

### 固定参数值

假设您有一个带有 `mode` 参数的代码检查器套件，用户通常在创建沙箱时设置它。将其添加到套件集中，固定值为 `check`：

```yaml
kits:
  - ref: docker.io/my-org/linter-kit:1.0.0
    args:
      mode: check
```

此摘录在您发布套件集时将代码检查器的 `mode` 固定为 `check`。使用您的代码检查器的镜像引用和参数名称。套件集中的其他组件可以有自己的参数值。

### 让用户选择值

要让用户在创建沙箱时选择模式，请在套件集上定义参数并将其值传递给代码检查器：

```yaml
args:
  lint_mode:
    default: check
    enum: [check, fix]

kits:
  - ref: docker.io/my-org/linter-kit:1.0.0
    args:
      mode: ${{ kit.args.lint_mode }}
```

此示例假设代码检查器使用相同的默认值和允许的值定义 `mode`。套件集必须保留这些约束。用户然后可以在运行已发布的套件集时传递 `--kit-arg lint_mode=fix`。他们只能更改套件集上定义的参数，而不能更改其组件上的其他参数。有关参数规则，请参阅[套件集合并规则](https://github.com/docker/sandbox-kit-spec/blob/main/docs/spec/SPEC-v3.md#95-merging-a-set)。

### 更改构建参数

用于构建组件的参数，如要安装的工具版本，在其已发布的镜像中固定。要更改一个，请重建并发布组件，然后更新套件集中的引用。

## 审查和更新组合

### 检查文件冲突

在共享套件集之前，检查其组件是否可以一起工作。给每个组件的文件单独的路径：如果两个组件包含相同的路径，来自后面镜像层的文件会替换前面的文件。构建按套件依赖关系排序层，因此重新排序 `kits:` 不会选择哪个文件获胜。检查构建的镜像是否有意外替换。当您使用 `--kit` 组合套件时，Docker Sandboxes 在创建沙箱时拒绝冲突的文件。

### 检查组合设置

套件集包含每个组件的网络规则和代理说明。生命周期钩子按依赖顺序运行，但启动钩子与代理一起运行。代理可能在这些钩子完成之前启动。

对必须在沙箱创建期间完成的设置使用 install 钩子。对必须在每次代理启动之前完成的设置，使用工作负载的入口点。

工作负载选择说明文件名。如果您在套件集上使用 `agent-context` 功能添加说明，请省略文件名。

### 更新组件

更改组件的引用，重建套件集，并发布另一个版本。创建另一个沙箱以尝试更新的套件集。现有沙箱保留它们创建时的套件配置。

已发布的套件集保留它构建时的文件和设置，即使组件的标签后来指向不同的镜像。要在重建时使用相同的镜像，请在源中的每个 `ref` 旁边添加 `digest`。

有关签名和多平台构建，请参阅[构建和分发套件](/ai/sandboxes/customize/author/distribute)。
