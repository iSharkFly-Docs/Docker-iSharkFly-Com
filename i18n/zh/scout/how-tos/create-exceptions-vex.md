---
title: 使用 VEX 创建异常
description: 使用 VEX 文档为镜像中的漏洞创建异常。
---

# 使用 VEX 创建异常

漏洞可利用性交换（Vulnerability Exploitability eXchange，VEX）是
一种标准格式，用于在软件包或产品的上下文中记录漏洞。
Docker Scout 支持 VEX 文档，以便为镜像中的漏洞创建
[异常](/scout/explore/exceptions)。

> [!NOTE]
> 您还可以使用 Docker Scout 仪表板或 Docker Desktop 创建异常。
> GUI 提供了一个用户友好的界面来创建异常，
> 并且可以轻松管理多个镜像的异常。它还允许您
> 一次为多个镜像或整个组织创建异常。
> 有关更多信息，请参阅[使用 GUI 创建异常](/scout/how-tos/create-exceptions-gui)。

## 前提条件

要使用 OpenVEX 文档创建异常，您需要：

- 最新版本的 Docker Desktop 或 Docker Scout CLI 插件
- [`vexctl`](https://github.com/openvex/vexctl) 命令行工具。

其他要求取决于您如何附加 VEX 文档：

- 必须启用 [containerd 镜像存储](/desktop/features/containerd)
  才能将文档作为证明附加。
- 需要对存储镜像的注册表仓库具有写权限
  才能将文档作为证明附加。

## VEX 简介

VEX 标准由美国
网络安全和基础设施安全局（CISA）的一个工作组定义。VEX 的核心是
可利用性评估。这些评估描述了给定
CVE 对产品的状态。VEX 中可能的漏洞状态包括：

- 未受影响（Not affected）：关于此漏洞无需采取修复措施。
- 受影响（Affected）：建议采取行动来修复或解决此漏洞。
- 已修复（Fixed）：这些产品版本包含针对该漏洞的修复。
- 正在调查（Under investigation）：尚不清楚这些产品版本是否受该漏洞影响。将在后续版本中提供更新。

VEX 有多种实现和格式。Docker Scout 支持
[OpenVex](https://github.com/openvex/spec) 实现。无论
具体实现如何，核心思想都是相同的：提供一个描述
漏洞影响的框架。无论实现如何，VEX 的关键组件包括：

VEX 文档
: 用于存储 VEX 语句的一种安全公告类型。
  文档的格式取决于具体实现。

VEX 语句
: 描述产品中漏洞的状态，
  是否可利用，以及是否有方法修复该问题。

理由和影响
: 根据漏洞状态，语句包括理由
  或影响声明，描述产品为何受或不受影响。

行动声明
: 描述如何修复或缓解漏洞。

## `vexctl` 示例

以下示例命令创建一个 VEX 文档，说明：

- 此 VEX 文档描述的软件产品是 Docker 镜像
  `example/app:v1`
- 该镜像包含 npm 软件包 `express@4.17.1`
- 该 npm 软件包受已知漏洞影响：`CVE-2022-24999`
- 镜像不受 CVE 影响，因为在运行此镜像的容器中
  永远不会执行易受攻击的代码

```console
$ vexctl create \
  --author="author@example.com" \
  --product="pkg:docker/example/app@v1" \
  --subcomponents="pkg:npm/express@4.17.1" \
  --vuln="CVE-2022-24999" \
  --status="not_affected" \
  --justification="vulnerable_code_not_in_execute_path" \
  --file="CVE-2022-24999.vex.json"
```

以下是此示例中选项的描述：

`--author`
: VEX 文档作者的电子邮件。

`--product`
: Docker 镜像的包 URL（PURL）。PURL 是
  标准化格式的镜像标识符，在 PURL
  [规范](https://github.com/package-url/purl-spec/blob/master/PURL-TYPES.rst#docker)中定义。

  Docker 镜像 PURL 字符串以 `pkg:docker` 类型前缀开头，后跟
  镜像仓库和版本（镜像标签或 SHA256 摘要）。与
  镜像标签不同，镜像标签中版本的指定方式如 `example/app:v1`，在 PURL 中
  镜像仓库和版本由 `@` 分隔。

`--subcomponents`
: 镜像中易受攻击的软件包的 PURL。在此示例中，
  漏洞存在于 npm 软件包中，因此 `--subcomponents` PURL 是
  npm 软件包名称和版本的标识符（`pkg:npm/express@4.17.1`）。
  
  如果同一漏洞存在于多个软件包中，`vexctl` 允许您
  在单个 `create` 命令中多次指定 `--subcomponents` 标志。

  您也可以省略 `--subcomponents`，在这种情况下，VEX 语句适用于
  整个镜像。

`--vuln`
: VEX 语句处理的 CVE 的 ID。

`--status`
: 这是漏洞的状态标签。这描述了
  软件（`--product`）和 CVE（`--vuln`）之间的关系。
  OpenVEX 中状态标签的可能值为：

  - `not_affected`
  - `affected`
  - `fixed`
  - `under_investigation`

  在此示例中，VEX 语句断言 Docker 镜像
  不受漏洞影响（`not_affected`）。`not_affected` 状态是唯一
  导致 CVE 抑制的状态，其中 CVE 会从
  分析结果中过滤掉。其他状态对于文档目的很有用，
  但它们不能用于创建异常。有关所有
  可能的状态标签的更多信息，请参阅 OpenVEX 规范中的
  [状态标签](https://github.com/openvex/spec/blob/main/OPENVEX-SPEC.md#status-labels)。

`--justification`
: 证明 `not_affected` 状态标签的合理性，说明产品为何不
  受漏洞影响。在这种情况下，给出的理由是
  `vulnerable_code_not_in_execute_path`，表示该漏洞
  在产品使用的情况下无法被执行。

  在 OpenVEX 中，状态理由可以有五个可能值之一：

  - `component_not_present`
  - `vulnerable_code_not_present`
  - `vulnerable_code_not_in_execute_path`
  - `vulnerable_code_cannot_be_controlled_by_adversary`
  - `inline_mitigations_already_exist`

  有关这些值及其定义的更多信息，请参阅
  OpenVEX 规范中的
  [状态理由](https://github.com/openvex/spec/blob/main/OPENVEX-SPEC.md#status-justifications)。

`--file`
: VEX 文档输出的文件名

## JSON 文档示例

以下是此命令生成的 OpenVEX JSON：

```json
{
  "@context": "https://openvex.dev/ns/v0.2.0",
  "@id": "https://openvex.dev/docs/public/vex-749f79b50f5f2f0f07747c2de9f1239b37c2bda663579f87a35e5f0fdfc13de5",
  "author": "author@example.com",
  "timestamp": "2024-05-27T13:20:22.395824+02:00",
  "version": 1,
  "statements": [
    {
      "vulnerability": {
        "name": "CVE-2022-24999"
      },
      "timestamp": "2024-05-27T13:20:22.395829+02:00",
      "products": [
        {
          "@id": "pkg:docker/example/app@v1",
          "subcomponents": [
            {
              "@id": "pkg:npm/express@4.17.1"
            }
          ]
        }
      ],
      "status": "not_affected",
      "justification": "vulnerable_code_not_in_execute_path"
    }
  ]
}
```

理解 VEX 文档应该如何构建可能有点复杂。
[OpenVEX 规范](https://github.com/openvex/spec)
描述了文档和语句的格式以及所有可能的属性。
有关完整的详细信息，请参阅规范以了解更多
关于可用字段以及如何创建格式良好的 OpenVEX 文档的信息。

要了解更多关于 `vexctl` CLI 工具的可用标志和语法以及
如何安装它的信息，请参阅 [`vexctl` GitHub 仓库](https://github.com/openvex/vexctl)。

## 验证 VEX 文档

要测试您创建的 VEX 文档是否格式良好并产生
预期结果，请使用带有 `--vex-location` 标志的 `docker scout cves` 命令
将 VEX 文档应用于使用 CLI 的本地镜像分析。

以下命令调用本地镜像分析，该分析使用 `--vex-location` 标志
合并指定位置中的所有 VEX 文档。在此
示例中，CLI 被指示在当前工作目录中查找 VEX 文档。

```console
$ docker scout cves <IMAGE> --vex-location .
```

`docker scout cves` 命令的输出显示结果，并将
在 `--vex-location` 位置下找到的任何 VEX 语句纳入
结果中。例如，状态为 `not_affected` 的 CVE 会从结果中
过滤掉。如果输出似乎没有考虑 VEX 语句，
这表明 VEX 文档可能以某种方式无效。

需要注意的事项包括：

- Docker 镜像的 PURL 必须以 `pkg:docker/` 开头，后跟镜像名称。
- 在 Docker 镜像 PURL 中，镜像名称和版本由 `@` 分隔。
  名为 `example/myapp:1.0` 的镜像具有以下 PURL：`pkg:docker/example/myapp@1.0`。
- 记得指定 `author`（这是 OpenVEX 中的必填字段）
- [OpenVEX 规范](https://github.com/openvex/spec)描述了如何
  以及何时在 VEX 文档中使用 `justification`、`impact_statement` 和其他字段。
  以不正确的方式指定这些会导致无效文档。
  确保您的 VEX 文档符合 OpenVEX 规范。

## 将 VEX 文档附加到镜像

创建 VEX 文档后，
您可以通过以下方式将其附加到镜像：

- 将文档作为[证明](#attestation)附加
- 将文档嵌入[镜像文件系统](#image-filesystem)

一旦添加到镜像中，您就无法从镜像中删除 VEX 文档。对于
作为证明附加的文档，您可以创建一个新的 VEX 文档并
再次将其附加到镜像。这样做会覆盖以前的 VEX 文档
（但不会删除证明）。对于已将 VEX 文档
嵌入镜像文件系统的镜像，您需要重建镜像以
更改 VEX 文档。

### 证明

要将 VEX 文档作为证明附加，您可以使用 `docker scout
attestation add` CLI 命令。使用证明是将
异常附加到镜像的推荐选项。此方法需要
[containerd 镜像存储](/desktop/features/containerd)以及对
存储镜像的注册表仓库的写访问权限。

您可以将证明附加到已推送到
注册表的镜像。您不需要再次构建或推送镜像。此外，将
异常作为证明附加到镜像意味着消费者可以
直接从注册表检查镜像的异常。

要将证明附加到镜像：

1. 构建镜像并将其推送到注册表。

   ```console
   $ docker build --provenance=true --sbom=true --tag <IMAGE> --push .
   ```

2. 将异常作为证明附加到镜像。

   ```console
   $ docker scout attestation add \
     --file <cve-id>.vex.json \
     --predicate-type https://openvex.dev/ns/v0.2.0 \
     <IMAGE>
   ```

   此命令的选项包括：

   - `--file`：VEX 文档的位置和文件名
   - `--predicate-type`：OpenVEX 的 in-toto `predicateType`

### 镜像文件系统

如果您在构建镜像之前提前知道异常，
直接在镜像文件系统上嵌入 VEX 文档是一个不错的选择。
而且相对容易；只需在 Dockerfile 中将 VEX 文档 `COPY` 到镜像即可。
与证明不同，此方法不需要 containerd 镜像存储或
在推送镜像之前对注册表的写访问权限。

这种方法的缺点是以后无法更改或更新
异常。镜像层是不可变的，因此您放入镜像
文件系统的任何内容都会永远存在。将文档作为
[证明](#attestation)附加提供了更好的灵活性。

> [!NOTE]
> 对于具有证明的镜像，不会考虑嵌入在镜像文件系统中的 VEX 文档。
> 如果您的镜像有**任何**证明，Docker Scout
> 将仅在证明中查找异常，而不会在镜像文件系统中查找。
>
> 如果您想使用嵌入在镜像文件系统中的 VEX 文档，
> 您必须从镜像中删除证明。请注意，可能会自动为镜像添加来源证明。
> 要确保不会向镜像添加证明，您可以
> 在构建镜像时使用 `--provenance=false` 和 `--sbom=false` 标志
> 明确禁用 SBOM 和来源证明。

要在镜像文件系统上嵌入 VEX 文档，请在镜像构建过程中
将文件 `COPY` 到镜像中。以下示例展示了如何将构建上下文中
`.vex/` 下的所有 VEX 文档复制到镜像中的 `/var/lib/db`。

```dockerfile
# syntax=docker/dockerfile:1

FROM alpine
COPY .vex/* /var/lib/db/
```

VEX 文档的文件名必须匹配 `*.vex.json` glob 模式。
您在镜像文件系统上存储文件的位置并不重要。

请注意，复制的文件必须是最终镜像文件系统的一部分，
对于多阶段构建，文档必须在最终阶段中保留。
