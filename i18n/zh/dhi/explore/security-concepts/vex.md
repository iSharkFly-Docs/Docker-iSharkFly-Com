---
title: 漏洞可利用性交换 (VEX)
description: 了解 VEX 如何通过识别 Docker Hardened Images 中哪些漏洞实际上是可利用的，来帮助你优先处理真正的风险。
---

# 漏洞可利用性交换 (VEX)

## 什么是 VEX？

漏洞可利用性交换 (VEX) 是一种用于记录软件组件内漏洞可利用性状态的规范。VEX 主要通过行业标准（如 CSAF (OASIS) 和 CycloneDX VEX）定义，美国网络安全和基础设施安全局 (CISA) 鼓励采用它。VEX 通过添加生产者声明的状态信息来补充 CVE（常见漏洞和暴露）标识符，指示漏洞在产品交付时是否可利用。这有助于组织通过识别不影响其特定产品配置的漏洞来优先考虑修复工作。

有关 VEX 如何影响漏洞计数和扫描器选择，请参阅[扫描器集成](/dhi/explore/scanner-integrations)。要使用 VEX 支持扫描 DHI，请参阅[扫描 Docker Hardened Images](/dhi/how-to/scan)。

## VEX 状态参考

每个 VEX 声明都包含一个 `status` 字段，记录 Docker 对给定 CVE 和镜像的可利用性评估。OpenVEX 定义了四个状态值。DHI 使用其中三个：

| 状态                   | 含义                                                                                             |
|------------------------|--------------------------------------------------------------------------------------------------|
| `not_affected`         | CVE 是针对镜像中的软件包报告的，但 Docker 已评估它在交付时不可利用                                |
| `under_investigation`  | Docker 知道该 CVE 并正在积极评估它是否影响镜像                                                    |
| `affected`             | Docker 已确认 CVE 在镜像中可利用，并且尚未提供修复                                                |
| `fixed`                | 漏洞已在此版本中修复。DHI 不使用此状态（见下文）。                                                |

你可以使用 Docker Scout 查看任何 DHI 的 VEX 声明。请参阅[扫描 Docker Hardened Images](/dhi/how-to/scan)。要通过镜像摘要以编程方式查询被抑制的 CVE，请参阅[通过摘要查询 DHI 的被抑制 CVE](/dhi/how-to/vex-api)。

### `not_affected` 理由代码

`not_affected` 声明包含一个机器可读的 `justification` 字段，解释为什么该漏洞不适用：

| 理由                                                | 含义                                                                                             |
|-----------------------------------------------------|--------------------------------------------------------------------------------------------------|
| `component_not_present`                             | 易受攻击的组件不存在于此镜像中；CVE 按名称匹配到了不同的软件包                                   |
| `vulnerable_code_not_present`                       | 易受攻击的代码路径未编译到此构建中                                                               |
| `vulnerable_code_not_in_execute_path`               | 易受攻击的代码存在于软件包中，但在此镜像的运行时配置中未被调用                                   |
| `vulnerable_code_cannot_be_controlled_by_adversary` | 易受攻击的代码存在，但攻击者无法在此配置中触发它                                                 |
| `inline_mitigations_already_exist`                  | Docker 已应用了解决 CVE 的回溯移植或补丁                                                         |

### 为什么 DHI 不使用 `fixed`

DHI 不使用 `fixed`。启用 VEX 的扫描器可能无法一致地处理 `fixed`，因此当 Docker 回溯移植上游补丁且仅凭版本号无法反映修复时，它会使用带有 `inline_mitigations_already_exist` 理由的 `not_affected` 代替。
