---
title: 评估策略
description: 使用 CLI 评估 Docker Scout 策略，包括内置和自定义 Rego 策略
---

# 评估策略

> **可用性：** 实验性

`docker scout policy` 允许你使用 CLI 针对可配置的策略集评估镜像。你可以使用内置默认值，调整阈值以匹配你的要求，或使用 [Rego](https://www.openpolicyagent.org/docs/latest/policy-language/) 编写自定义策略。

## 工作原理

当你运行 `docker scout policy` 时，CLI 会将镜像索引为 SBOM，使用 CVE 和 VEX 数据对其进行丰富，然后在进程内评估每个配置的策略。不会向 Scout 服务发送任何数据，对于大多数用例不需要组织。

策略来自三个来源，可以组合使用：

- 内置默认值：CLI 中嵌入的精选集，在未提供其他来源时使用。
- OCI 策略包：Rego 打包为 OCI 工件，并使用 `--policy-bundle` 从注册表拉取。
- 本地 `.rego` 文件：用于使用 `--policy-file` 或 `--policy-dir` 编写和迭代自定义策略。

## 在 CI 中使用

使用 [Docker Scout GitHub Action](https://github.com/marketplace/actions/docker-scout) 在工作流中评估策略：

```yaml
- name: Evaluate policies
  uses: docker/scout-action@v1
  with:
    command: policy
    image: ${{ env.IMAGE_NAME }}
    organization: <ORG>
```

对于其他 CI 平台，在你的运行器上安装 [Docker Scout CLI 插件](/scout/install)，并运行 `docker scout policy <image> --exit-code`。

要根据策略合规性与环境比较来控制构建，使用带有策略配置的 `compare` 命令：

```yaml
- uses: docker/scout-action@v1
  with:
    command: compare
    image: ${{ env.IMAGE_NAME }}
    to-env: production
    exit-on: policy
    policy-config: policies.json
    organization: <ORG>
```

有关 `policy-config` 文件格式，请参阅[配置内置策略](#configure-built-in-policies)。

## 示例

针对内置策略集评估镜像：

```console
$ docker scout policy myorg/app:latest
```

使用 `--exit-code` 在任何策略未满足时使管道失败：

```console
$ docker scout policy myorg/app:latest --exit-code
```

要自定义运行哪些策略及其阈值，传递策略配置文件：

```console
$ docker scout policy myorg/app:latest --policy-config policies.json
```

策略结果也可由 `docker scout quickview` 和 `docker scout compare` 显示，它们接受相同的 `--policy-file`、`--policy-dir`、`--policy-bundle` 和 `--policy-config` 标志。

其他有用的标志：

```console
# 评估多平台镜像的特定平台
$ docker scout policy myorg/app:latest --platform linux/arm64

# 仅显示特定策略的结果
$ docker scout policy myorg/app:latest --only-policy "No copyleft licenses"

# 将报告写入文件
$ docker scout policy myorg/app:latest --output report.txt
```

## 健康评分

`docker scout policy`、`docker scout quickview` 和 `docker scout compare` 还会在策略结果旁边报告健康评分：一个数字百分比和 A-F 字母等级，完全根据本地策略评估计算。不会向 Scout 服务发送任何数据来计算它。

```console
$ docker scout policy myorg/app:latest
...
Health score  B (83%)
```

`docker scout compare` 显示两个镜像的评分：

```console
Health score  Analyzed B (83%)  Comparison C (65%)
```

### 评分计算方式

评分是加权通过率：

- 每个策略对总分贡献一个权重，取自其 `custom.weight` 元数据注释（参见[元数据注释](#metadata-annotations)）或策略配置文件中的 `weight` 覆盖。没有声明权重的策略默认为 `10`。
- 通过的策略（报告零违规）将其全部权重贡献给得分点数。
- 失败的策略仍将其权重计入总分，但不贡献得分点数，这会降低评分。
- 无数据评估（未知）的策略也计入总分，但不贡献得分点数。
- 权重为 `0` 的策略完全排除在评分之外。

百分比为 `scored / total * 100`，使用严格的大于阈值映射到字母等级：

| 评分 | 等级 |
| --- | --- |
| > 90% | A |
| > 70% | B |
| > 50% | C |
| > 30% | D |
| > 10% | E |
| <= 10% | F |

阈值不包括其下界，因此确切的边界值会降级：恰好 90% 的评分是 B，而不是 A；恰好 70% 是 C，依此类推。

如果每个策略都从评分中排除（例如，所有策略都配置为 `weight: 0`），则根本不显示健康评分。

要更改策略对评分的贡献，在策略的 Rego 元数据中设置 `custom.weight`，或在策略配置文件中按策略覆盖：

```json
{
  "policies": [
    {
      "name": "copyleft-license",
      "weight": 0
    }
  ]
}
```

## 内置策略

默认情况下可用以下策略：

| 策略 | 检查内容 |
| --- | --- |
| 无可修复的关键或高危漏洞 | 有修复可用的关键/高危 CVE |
| 无高知名度漏洞 | 知名 CVE 的精选列表（Log4Shell、XZ 后门等） |
| 无 copyleft 许可证 | AGPL、GPL、LGPL、MPL 和类似许可证下的软件包 |
| 无过期基础镜像 | 基础镜像落后于其标签的最新摘要 |
| 供应链证明 | 附加了出处和 SBOM 证明 |
| 默认非 root 用户 | 镜像配置为以非 root 用户运行 |
| 无未经批准的基础镜像 | 基础镜像与可配置的白名单匹配 |

## 配置内置策略

JSON 策略配置文件控制运行哪些策略及其阈值。使用 `--policy-config` 传递它。

```json
{
  "policies": [
    {
      "name": "fixable-vulnerabilities",
      "config": {
        "severities": ["CRITICAL"],
        "grace_period_days": 14
      }
    },
    {
      "name": "no-stale-base-images",
      "enabled": false
    }
  ]
}
```

- `policies[].name`：策略的稳定 ID（参见下表）。
- `policies[].enabled`：设置为 `false` 以跳过策略。未列出的策略默认启用。
- `policies[].weight`：覆盖策略的 `custom.weight` 元数据注释，该注释确定其对[健康评分](#health-score)的贡献。权重为 `0` 会将策略从评分中排除。省略时，使用策略自己的注释，如果没有则为 `10`。
- `policies[].config`：作为 `data.config` 传递给策略的对象。

### 配置参考

下表列出了每个内置策略的可配置键。

| 策略（稳定 ID） | config 键 | 默认值 | 描述 |
| --- | --- | --- | --- |
| `fixable-vulnerabilities` | `severities` | `["CRITICAL","HIGH"]` | 计为违规的严重性级别 |
| `fixable-vulnerabilities` | `fixable_only` | `true` | 当为 `true` 时，仅计算有已知修复的漏洞 |
| `fixable-vulnerabilities` | `package_types` | `[]` | 要考虑的 PURL 软件包类型白名单；空表示全部 |
| `fixable-vulnerabilities` | `grace_period_days` | `0` | 新披露的 CVE 豁免的天数 |
| `high-profile-vulnerabilities` | `cves` | [默认高知名度 CVE](#default-high-profile-cves) | 被视为高知名度的 CVE ID |
| `high-profile-vulnerabilities` | `ignored_cves` | `[]` | 排除导致失败的 CVE ID |
| `high-profile-vulnerabilities` | `include_cisa_kev` | `true` | 还标记 CISA KEV 目录中的漏洞 |
| `copyleft-license` | `licenses` | AGPL/GPL/LGPL/MPL/… | 被视为 copyleft 的 SPDX 许可证 ID |
| `copyleft-license` | `ignored_packages` | `[]` | 从检查中豁免的软件包 URL |
| `approved-base-images` | `allowed_base_images` | `["*"]` | 允许的基础镜像引用的全局模式 |
| `approved-base-images` | `allowed_distros_only` | `true` | 启用时，基础镜像必须使用允许的操作系统发行版 |
| `approved-base-images` | `allowed_distros` | 精选列表 | 被视为允许的操作系统发行版 |
| `supply-chain-attestations` | `required_attestations` | 出处和 SBOM 谓词类型 | 必须存在的证明谓词类型 |

#### 默认高知名度 CVE

内置的 `cves` 列表包含以下 CVE。Docker 会随着新的高知名度漏洞的披露更新此列表。

| CVE ID | 通用名称 |
| --- | --- |
| CVE-2014-0160 | Heartbleed |
| CVE-2014-6271 | Shellshock |
| CVE-2021-44228 | Log4Shell |
| CVE-2021-45046 | Log4j 后续 |
| CVE-2022-22965 | Spring4Shell |
| CVE-2023-38545 | curl SOCKS5 堆溢出 |
| CVE-2023-44487 | HTTP/2 快速重置 |
| CVE-2024-3094 | XZ Utils 后门 |

要覆盖列表，在你的策略配置文件中设置 `cves`：

```json
{
  "policies": [
    {
      "name": "high-profile-vulnerabilities",
      "config": {
        "cves": ["CVE-2021-44228", "CVE-2024-3094"]
      }
    }
  ]
}
```

## 编写自定义策略

策略是 `docker.scout` 包中的 Rego 模块。策略声明一个布尔 `pass` 规则和一个 `violation` 集合。对单个文件使用 `--policy-file`，或使用 `--policy-dir` 递归加载目录。

```rego
# METADATA
# title: No packages from internal registry
# description: Flags packages sourced from registry.internal.example.com.
# custom:
#   name: no-internal-registry
#   result_type: generic
#   weight: 5
#   not_compliant_title: Packages from internal registry found
#   details_order:
#   - purl
#   - reason
package docker.scout

import rego.v1

default pass := false

pass if {
    count(violation) == 0
}

violation contains v if {
    att := oci.referrer("https://scout.docker.com/sbom/v0.1")
    some pkg in att.statement.predicate.artifacts
    contains(pkg.purl, "registry.internal.example.com")
    v := {
        "message": sprintf("Package %s sourced from internal registry", [pkg.purl]),
        "detail": {
            "purl": pkg.purl,
            "reason": "matches registry.internal.example.com",
        },
    }
}
```

```console
# 单个文件
$ docker scout policy myorg/app:latest --policy-file ./no-internal-registry.rego

# 策略目录
$ docker scout policy myorg/app:latest --policy-dir ./rego

# 自定义策略与配置文件结合
$ docker scout policy myorg/app:latest \
  --policy-dir ./rego \
  --policy-config ./policies.json
```

`--policy-file` 和 `--policy-dir` 都可重复。当提供任一选项时，不会自动加载内置默认值。要同时运行内置和自定义策略，使用 `docker scout policy publish` 将内置集发布到注册表，然后使用 `--policy-bundle` 传递两个包：

```console
$ docker scout policy myorg/app:latest \
  --policy-bundle registry.example.com/default-policies:latest \
  --policy-bundle registry.example.com/dhi-policies:latest \
  --policy-file ./custom.rego
```

`--policy-bundle` 可重复，因此你可以将任意多个包与本地策略文件结合使用。

### 元数据注释

CLI 读取 [OPA 元数据注释](https://www.openpolicyagent.org/docs/latest/annotations/)以渲染结果。将它们放在 `package` 声明正上方的 `# METADATA` 块中。

| 注释 | 目的 |
| --- | --- |
| `title` | 报告中显示的人类可读策略名称 |
| `description` | 更长的解释 |
| `custom.name` | 用于匹配 `--policy-config` 条目的稳定 ID。如果省略则默认为包路径 |
| `custom.result_type` | 违规的渲染方式：`vulnerability`、`license`、`boolean` 或 `generic`（默认） |
| `custom.weight` | 评分权重和显示排序顺序。较高的权重在报告中首先排序，对[健康评分](#health-score)的贡献更多。省略时默认为 `10`；权重为 `0` 会将策略从评分中排除 |
| `custom.not_compliant_title` | 策略失败时显示的状态标签 |
| `custom.details_order` | 要显示为列的 `detail` 键的有序列表 |

### 输出约定

- `pass`：当满足策略时为 `true`。标准形式是 `pass if { count(violation) == 0 }`。
- `violation`：对象的集合。每个对象应该有一个 `message` 字符串和一个 `detail` 对象，其键与 `custom.details_order` 匹配。可选的 `remediation` 字符串显示为修复指导。

### 输入和内置函数

评估输入是丰富的 SBOM。关键入口点：

- `input.source.image`：镜像元数据，包括 `input.source.image.config.config.User`、`input.source.image.name` 和 `input.source.image.digest`。
- `data.config`：策略配置文件中的按策略 `config` 对象。

以下内置函数在策略 Rego 中可用：

| 函数 | 描述 |
| --- | --- |
| `oci.referrer(predicateType)` | 按谓词类型检索证明 |
| `oci.canonical_name(ref)` | 规范化镜像引用，例如 `"node:25"` 到 `"docker.io/library/node"` |
| `oci.image_digest(ref)` | 从其注册表解析标签的当前摘要 |
| `oci.index(ref, digest)` | 获取镜像的 OCI 镜像索引 |
| `oci.referrer_index(ref, digest)` | 获取镜像的 OCI 引用者索引 |
| `oci.referrer_by_digest(ref, digest)` | 按摘要获取镜像的引用者 |
| `scout.parse_purl(purl)` | 将 PURL 解析为其组件 |
| `scout.package_provenance(purl)` | SBOM 中软件包的出处 |
| `scout.vulnerabilities(purls)` | 给定 PURL 的漏洞 |
| `scout.package_recommendation(purl)` | 软件包的推荐（修复）版本 |
| `scout.base_image()` | SBOM 中记录的基础镜像匹配 |
| `cosign.verify_dsse(envelope, opts)` | 验证 in-toto DSSE 信封的 cosign 签名 |
| `cosign.verify_image(ref, opts)` | 验证镜像的 cosign 签名 |
| `gpg.verify_commit(...)` | 验证分离的提交签名 |

`oci.referrer` 的常见谓词类型：

| 谓词类型 | 内容 |
| --- | --- |
| `https://scout.docker.com/vulnerabilities/v0.1` | 每个软件包的 CVE |
| `https://scout.docker.com/sbom/v0.1` | SBOM 工件，包含 `purl` 和 `licenses` |
| `https://scout.docker.com/provenance/v0.1` | 构建出处，包括 `base_image` |
| `https://openvex.dev/ns/v0.2.0` | VEX 声明 |

## 调试策略

在你的 Rego 中添加 `print()` 语句，并通过在策略配置文件中设置 `"debug": true` 启用调试输出：

```rego
violation contains v if {
    att := oci.referrer("https://scout.docker.com/sbom/v0.1")
    some pkg in att.statement.predicate.artifacts
    print("checking", pkg.purl)
    contains(pkg.purl, blocked)
    # ...
}
```

```json
{
  "debug": true,
  "policies": [
    { "name": "no-internal-registry" }
  ]
}
```

输出以策略名称和源行为前缀：

```text
no-internal-registry#28: checking pkg:deb/debian/curl@7.88.1
```

> [!NOTE]
>
> 策略配置中的 `debug` 字段控制你的 Rego 的 `print()` 输出。全局 `--debug` 标志是独立的：它为包加载、注册表解析和类似内部功能启用 CLI 级调试日志。

### 检查原始评估结果

使用 `--result-file` 将每个策略的完整评估结果写入 JSON 文件。这在迭代自定义策略以检查中间值时很有用。

```console
$ docker scout policy myorg/app:latest \
  --policy-file ./no-internal-registry.rego \
  --result-file result.json
```

输出中的每个条目包含：

- `pass`：策略的布尔结果。
- `violations`：每个报告违规的 `detail` 对象。
- `bindings`：原始 `data.docker.scout` 文档，包括 `violation` 集合和任何其他完整规则，用于检查中间值。
- `metrics`：OPA 评估指标（计时器和计数器）。

```json
{
  "no-internal-registry": {
    "pass": false,
    "violations": [
      { "purl": "pkg:deb/debian/curl@7.88.1", "reason": "matches \"registry.internal.example.com\"" }
    ],
    "bindings": {
      "blocked": "registry.internal.example.com",
      "violation": [
        {
          "message": "Package pkg:deb/debian/curl@7.88.1 sourced from internal registry",
          "detail": {
            "purl": "pkg:deb/debian/curl@7.88.1",
            "reason": "matches \"registry.internal.example.com\""
          }
        }
      ]
    },
    "metrics": {
      "timer_rego_query_eval_ns": 1234567
    }
  }
}
```

## 将策略共享为 OCI 包

将 `.rego` 文件打包为 OCI 工件，并通过任何注册表分发它们。

### 发布包

```console
# 发布策略目录
$ docker scout policy publish \
  --policy-dir ./rego \
  registry.example.com/my-policies:latest

# 发布特定文件
$ docker scout policy publish \
  --policy-file fixable.rego \
  --policy-file licenses.rego \
  registry.example.com/my-policies:latest

# 发布内置默认集
$ docker scout policy publish registry.example.com/my-policies:latest
```

在发布之前会验证每个模块的元数据。该命令打印生成的摘要和捆绑策略列表。

### 使用包

```console
$ docker scout policy myorg/app:latest \
  --policy-bundle registry.example.com/my-policies:latest

# 将包与本地文件和配置结合
$ docker scout policy myorg/app:latest \
  --policy-bundle registry.example.com/my-policies:latest \
  --policy-file ./extra.rego \
  --policy-config ./policies.json
```

`--policy-bundle` 可重复。身份验证使用你现有的 Docker 注册表凭据。包按摘要缓存，因此针对同一包重新运行不会重新下载它。新摘要（例如，重新发布 `:latest` 后）会自动获取。
