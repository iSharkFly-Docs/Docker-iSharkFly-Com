---
title: 构建策略介绍
description: 开始编写和评估构建策略
---

# 构建策略介绍

构建策略允许您在 Docker 构建运行之前验证其输入。本教程将引导您创建第一个策略,并在此过程中教授您需要的 Rego 基础知识。

## 您将学到什么

在本教程结束时,您将了解:

- 如何创建和组织策略文件
- 基本的 Rego 语法和模式
- 如何编写验证 URL、校验和和镜像的策略
- 策略如何在构建期间评估

## 先决条件

- Buildx 0.31 或更高版本
- 对 Dockerfile 和构建镜像有基本了解

## 策略如何工作

当您构建镜像时,Buildx 会解析 Dockerfile 引用的所有输入: `FROM` 指令中的基础镜像、来自 `ADD` 或 `COPY` 或构建上下文的文件,以及 Git 仓库。在运行构建之前,Buildx 会针对这些输入评估您的策略。如果任何输入违反策略,构建将在执行任何指令之前失败。

策略使用 Rego 编写,这是一种专为表达规则和约束而设计的声明性语言。您不需要了解 Rego 即可开始 - 本教程会教您所需的内容。

## 创建您的第一个策略

为本教程创建一个新目录并添加 Dockerfile:

```console
$ mkdir policy-tutorial
$ cd policy-tutorial
```

创建一个使用 `ADD` 下载文件的 `Dockerfile`:

```dockerfile
FROM scratch
ADD https://example.com/index.html /index.html
```

现在创建一个策略文件。策略使用 `.rego` 扩展名并与您的 Dockerfile 放在一起。创建 `Dockerfile.rego`:

```rego [Dockerfile.rego]
package docker

default allow := false

allow if input.local
allow if {
  input.http.host == "example.com"
}

decision := {"allow": allow}
```

将此文件保存为 `Dockerfile.rego`,与您的 Dockerfile 放在同一目录中。

让我们分解一下这个策略的作用:

- `package docker` - 所有构建策略都必须以此包声明开头
- `default allow := false` - 此示例使用默认拒绝规则: 如果输入与 `allow` 规则不匹配,则策略检查失败
- `allow if input.local` - 第一条规则允许任何本地文件（您的构建上下文）
- `allow if { input.http.host == "example.com" }` - 第二条规则允许来自 `example.com` 的 HTTP 下载
- `decision := {"allow": allow}` - 最终的决策对象告诉 Buildx 是否允许或拒绝输入

此策略说: "仅允许本地文件和来自 `example.com` 的 HTTP 下载"。Rego 评估所有策略规则以确定每个构建输入的 `decision` 变量的返回值。评估是并行和按需进行的;策略规则的顺序没有意义。

### 关于 `input.local`

您几乎会在每个策略中看到 `allow if input.local`。此规则允许本地文件访问,包括您的构建上下文（通常是 `.` 目录）以及重要的是 Dockerfile 本身。如果没有此规则,Buildx 无法读取您的 Dockerfile 来启动构建。

即使不引用构建上下文中的任何文件的构建通常也需要 `input.local`,因为 Dockerfile 是本地文件。策略在构建开始之前评估,拒绝本地访问意味着拒绝访问 Dockerfile。

在极少数情况下,您可能需要更严格的本地文件策略 - 例如,在 CI 构建中,构建上下文直接使用 Git URL 作为上下文。在这些情况下,您可能希望拒绝本地源以防止未跟踪的文件或更改进入您的构建。

## 自动策略加载

Buildx 自动加载与您的 Dockerfile 名称匹配的策略。当您使用 `Dockerfile` 构建时,Buildx 会在同一目录中查找 `Dockerfile.rego`。对于名为 `app.Dockerfile` 的文件,它会查找 `app.Dockerfile.rego`。

这种自动加载意味着在大多数情况下您不需要任何命令行标志 - 创建策略文件并构建即可。

策略文件必须与 Dockerfile 位于同一目录中。如果 Buildx 找不到匹配的策略,构建将在没有策略评估的情况下继续（除非您使用 `--policy strict=true`）。

有关策略加载的更多控制,请参阅[使用指南](/build/policies/usage)。

## 使用您的策略运行构建

在启用策略评估的情况下构建镜像:

```console
$ docker build .
```

构建成功,因为 Dockerfile 中的 URL 与策略匹配。现在尝试将 Dockerfile 中的 URL 更改为其他内容:

```dockerfile
FROM scratch
ADD https://api.github.com/users/octocat /user.json
```

再次构建:

```console
$ docker build .
```

这次构建失败并出现策略违规。`api.github.com` 主机名与策略中的规则不匹配,因此 Buildx 在运行任何构建步骤之前拒绝它。

## 调试策略失败

如果您的构建因策略违规而失败,请使用 `--progress=plain` 查看究竟出了什么问题:

```console
$ docker buildx build --progress=plain .
```

这会显示所有策略检查、每个源的输入数据以及允许/拒绝决策。有关完整的调试指南,请参阅[调试](/build/policies/debugging)。

## 添加有用的错误消息

当策略拒绝输入时,用户会看到通用错误消息。您可以提供自定义消息来解释为什么构建被拒绝:

```rego [Dockerfile.rego]
package docker

default allow := false

allow if input.local
allow if {
  input.http.host == "example.com"
  input.http.schema == "https"
}

deny_msg contains msg if {
  not allow
  input.http
  msg := "only HTTPS downloads from example.com are allowed"
}

decision := {"allow": allow, "deny_msg": deny_msg}
```

现在当构建被拒绝时,用户会看到您的自定义消息,解释出了什么问题:

```console
$ docker buildx build .
Policy: only HTTPS downloads from example.com are allowed
ERROR: failed to build: ... source not allowed by policy
```

`deny_msg` 规则使用 `contains` 将消息添加到集合中。您可以为不同的失败条件添加多个拒绝消息,以帮助用户准确了解需要更改的内容。

## 理解 Rego 规则

Rego 策略由规则构建。规则定义何时允许某事。基本模式是:

```rego
allow if {
    condition_one
    condition_two
    condition_three
}
```

所有条件都必须为真才能匹配规则。将其视为 AND 操作 - URL 必须匹配 AND 校验和必须匹配 AND 您指定的任何其他条件。

您可以在一个策略中拥有多个 `allow` 规则。如果任何规则匹配,则允许输入:

```rego
# 允许来自 example.com 的下载
allow if {
    input.http.host == "example.com"
}

# 也允许来自 api.github.com 的下载
allow if {
    input.http.host == "api.github.com"
}
```

这就像 OR 一样工作 - 输入可以匹配第一条规则或第二条规则。

## 访问输入字段

`input` 对象使您能够访问有关构建输入的信息。结构取决于输入类型:

- `input.http` - 使用 `ADD https://...` 下载的文件
- `input.image` - 来自 `FROM` 或 `COPY --from` 的容器镜像
- `input.git` - 来自 `ADD git://...` 或构建上下文的 Git 仓库
- `input.local` - 本地文件上下文

有关所有可用输入字段,请参阅[输入参考](/build/policies/inputs)。

对于 HTTP 下载,您可以访问:

| 键                      | 描述                       | 示例                             |
| ----------------------- | -------------------------- | -------------------------------- |
| `input.http.url`        | 完整 URL                   | `https://example.com/index.html` |
| `input.http.schema`     | 协议（HTTP/HTTPS）         | `https`                          |
| `input.http.host`       | 主机名                     | `example.com`                    |
| `input.http.path`       | URL 路径,包括参数          | `/index.html`                    |

更新您的策略以要求 HTTPS:

```rego
package docker

default allow := false

allow if {
    input.http.host == "example.com"
    input.http.schema == "https"
}

decision := {"allow": allow}
```

现在策略要求主机名为 `example.com` 且协议为 HTTPS。HTTP URL（没有 TLS）将无法通过策略检查。

## 模式匹配和字符串

Rego 提供[内置函数]用于模式匹配。使用 `startswith()` 匹配 URL 前缀:

[内置函数]: https://www.openpolicyagent.org/docs/policy-language#built-in-functions

```rego
allow if {
    startswith(input.http.url, "https://example.com/")
}
```

这允许任何以 `https://example.com/` 开头的 URL。

使用 `regex.match()` 进行复杂模式:

```rego
allow if {
    regex.match(`^https://example\.com/.+\.json$`, input.http.url)
}
```

这匹配以下 URL:

- 以 `https://example.com/` 开头
- 以 `.json` 结尾
- 在域名和扩展名之间至少有一个字符

## 策略文件位置

策略文件与它们验证的 Dockerfile 相邻,使用命名模式 `<dockerfile-name>.rego`:

```text
project/
├── Dockerfile           # 主 Dockerfile
├── Dockerfile.rego      # Dockerfile 的策略
├── lint.Dockerfile      # Lint Dockerfile
└── lint.Dockerfile.rego # lint.Dockerfile 的策略
```

当您构建时,Buildx 会自动加载相应的策略文件:

```console
$ docker buildx build -f Dockerfile .        # 加载 Dockerfile.rego
$ docker buildx build -f lint.Dockerfile .   # 加载 lint.Dockerfile.rego
```

## 下一步

您现在了解如何为 HTTP 资源编写基本构建策略。要继续学习:

- 应用和测试策略: [使用构建策略](/build/policies/usage)
- 学习[镜像验证](/build/policies/validate-images)以验证来自 `FROM` 指令的容器镜像
- 学习 [Git 验证](/build/policies/validate-git)以验证构建中使用的 Git 仓库
- 查看[示例策略](/build/policies/examples)以获取涵盖常见场景的可复制粘贴策略
- 为您的策略编写单元测试: [测试构建策略](/build/policies/testing)
- 调试策略失败: [调试](/build/policies/debugging)
- 阅读[输入参考](/build/policies/inputs)以获取所有可用输入字段
- 查看[内置函数](/build/policies/built-ins)以进行签名验证、证明和其他安全检查
