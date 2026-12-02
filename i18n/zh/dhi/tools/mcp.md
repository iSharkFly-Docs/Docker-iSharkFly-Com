---
title: 使用 DHI MCP 服务器
description: 使用 DHI MCP 服务器将 AI 助手连接到 Docker 加固镜像目录，以搜索仓库、检查镜像、查看 SBOM 和检查 CVE。
---

# 使用 DHI MCP 服务器

Docker 加固镜像 (DHI) MCP 服务器通过
模型上下文协议 (MCP) 公开 DHI 目录，让您可以直接从 AI 助手使用
自然语言查询仓库、检查镜像
元数据、检索 SBOM 和检查 CVE。

MCP 服务器具有以下特点：

- 远程。无需安装本地二进制文件。您的 AI 助手直接连接到
  `https://dhi.io/mcp`。
- 与任何支持 MCP 的 AI 助手兼容，包括 Claude、
  Cursor 等。

大多数工具是公共的，不需要凭据。镜像管理工具
（`dhi_list_mirrors`、`dhi_create_mirror`、`dhi_remove_mirror`）需要 Docker
Hub 用户名和对目标组织具有所有者访问权限的个人访问令牌 (PAT)。凭据作为 HTTP 基本身份验证标头在 MCP
客户端配置中传递——它们永远不会作为工具参数传递。

## 连接您的 AI 助手

配置因客户端而异。为您的 AI 助手选择选项卡。

<Tabs :tabs="[{label:'Claude Desktop',value:'Claude Desktop'},{label:'Cursor',value:'Cursor'},{label:'Claude Code',value:'Claude Code'},{label:'Docker Agent',value:'Docker Agent'}]">

<TabItem value="Claude Desktop">

将以下内容添加到您的 Claude Desktop 配置文件：

```json
{
  "mcpServers": {
    "dhi": {
      "url": "https://dhi.io/mcp"
    }
  }
}
```

配置文件位于：
- macOS：`~/Library/Application Support/Claude/claude_desktop_config.json`
- Windows：`%APPDATA%\Claude\claude_desktop_config.json`

</TabItem>

<TabItem value="Cursor">

将以下内容添加到项目中的 `.cursor/mcp.json`，或
全局添加到 `~/.cursor/mcp.json`：

```json
{
  "mcpServers": {
    "dhi": {
      "url": "https://dhi.io/mcp"
    }
  }
}
```

</TabItem>

<TabItem value="Claude Code">

运行以下命令添加 DHI MCP 服务器：

```console
$ claude mcp add dhi --url https://dhi.io/mcp
```

或将其手动添加到项目中的 `.claude/mcp.json`：

```json
{
  "mcpServers": {
    "dhi": {
      "url": "https://dhi.io/mcp"
    }
  }
}
```

</TabItem>

<TabItem value="Docker Agent">

在您的 [Docker Agent](/ai/docker-agent/) YAML 配置中，添加
DHI MCP 服务器作为远程工具集：

```yaml
toolsets:
  - type: mcp
    remote:
      url: "https://dhi.io/mcp"
      transport_type: streamable
```

例如，要创建一个可以回答有关 DHI 目录问题的代理：

```yaml
agents:
  root:
    model: anthropic/claude-sonnet-4-5
    description: DHI catalog assistant
    instruction: |
      Help me find and evaluate Docker Hardened Images.
      Search the DHI catalog, inspect image details, check CVEs,
      and retrieve SBOMs and attestations as needed.
    toolsets:
      - type: mcp
        remote:
          url: "https://dhi.io/mcp"
          transport_type: streamable
```

使用以下命令运行代理：

```console
$ docker agent run dhi-agent.yaml
```

</TabItem>

</Tabs>

## 可用工具

DHI MCP 服务器提供十个工具，您的 AI 助手根据您的要求自动调用：

| 工具 | 功能 |
|------|-------------|
| `dhi_list_repositories` | 按名称、类型、类别、FIPS 或 STIG 合规性搜索和过滤 DHI 目录 |
| `dhi_get_repository` | 获取仓库的完整详细信息：标签定义、构建配置、平台和每个清单的漏洞计数 |
| `dhi_get_tag_definition` | 获取单个标签定义的深度视图 |
| `dhi_get_image_details` | 获取每个摘要的详细信息：标签、平台、大小、层和包计数、漏洞严重性计数和证明类型 |
| `dhi_get_image_packages` | 检索完整的软件物料清单 (SBOM)：包名称、版本、类型、purl、许可证和文件位置 |
| `dhi_get_image_cves` | 列出带有严重性、CVSS 分数、修复版本、EPSS 分数和 CISA 被利用标志的 CVE；按最低严重性或仅可修复进行过滤 |
| `dhi_get_image_attestations` | 列出特定镜像摘要的 SBOM、来源、签名和其他证明 |
| `dhi_list_mirrors` | 列出 Docker Hub 组织的镜像 DHI 仓库——需要身份验证 |
| `dhi_create_mirror` | 开始将 DHI 仓库镜像到 Docker Hub 组织——需要身份验证 |
| `dhi_remove_mirror` | 按镜像 ID 停止镜像仓库——需要身份验证 |

## 对镜像工具进行身份验证

镜像工具需要 Docker Hub 用户名和对目标组织具有所有者访问权限的[个人访问令牌
(PAT)](/security/access-tokens/personal-access-tokens)，
作为 HTTP 基本身份验证标头传递。使用以下命令生成值：

```console
$ printf 'USERNAME:dckr_pat_...' | base64 | tr -d '\n'
```

然后将其添加到您的 MCP 客户端配置：

> [!WARNING]
> Base64 编码不是加密。配置文件中的值
> 实际上是明文密码。不要将此文件提交到版本
> 控制或共享它。

```json
{
  "mcpServers": {
    "dhi": {
      "url": "https://dhi.io/mcp",
      "headers": {
        "Authorization": "Basic <base64-value>"
      }
    }
  }
}
```

如果没有凭据，只读目录工具可以正常工作，镜像
工具会返回身份验证错误。

## 工具返回的内容

每个工具返回结构化数据，您的 AI 助手可以对其进行总结、
比较或操作：

- `dhi_list_repositories` 返回带有显示
  名称、发行版、平台、FIPS/STIG 标志、包含的工具和类别的仓库列表。
- `dhi_get_repository` 返回完整的仓库记录，包括所有标签
  定义及其标签、构建配置、镜像索引和
  每个平台清单摘要的漏洞计数。
- `dhi_get_tag_definition` 返回单个标签定义的标签、构建参数、入口点、
  环境变量、运行身份用户和每个平台清单。
- `dhi_get_image_details` 返回镜像平台、压缩大小、层
  计数、包计数、按级别划分的漏洞严重性计数、标签和
  证明谓词类型列表。
- `dhi_get_image_packages` 返回镜像中的每个包及其名称、
  版本、类型（`deb`、`rpm`、`apk` 等）、purl、许可证和
  找到它的文件路径。
- `dhi_get_image_cves` 返回影响镜像的每个 CVE 及其
  严重性、CVSS 分数和向量、受影响的包、修复版本（如果有）、EPSS
  概率分数以及指示 CISA 是否将其列为
  主动利用的标志。
- `dhi_get_image_attestations` 返回附加到镜像摘要的每个证明的谓词类型和 OCI 引用。
- `dhi_list_mirrors` 返回给定组织的每个镜像的 ID、源 DHI 仓库、
  目标仓库和镜像状态。
- `dhi_create_mirror` 开始将 DHI 源仓库镜像到
  指定的组织和目标仓库名称。
- `dhi_remove_mirror` 停止给定镜像 ID 的镜像。它不会
  删除目标仓库——只停止同步新镜像。
