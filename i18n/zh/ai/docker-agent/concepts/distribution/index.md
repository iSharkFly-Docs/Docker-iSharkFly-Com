---
title: 代理分发
description: 通过 OCI 兼容的注册表打包、共享和运行代理 — 就像容器镜像一样。
---

# 代理分发

_通过 OCI 兼容的注册表打包、共享和运行代理 — 就像容器镜像一样。_

## 概述

Docker Agent 代理可以推送到任何 OCI 兼容的注册表（Docker Hub、GitHub Container Registry 等），并在任何地方拉取/运行。这使得共享代理就像共享 Docker 镜像一样简单。

> [!TIP]
> 有关与分发相关的 CLI 命令，请参阅 [CLI 参考](/ai/docker-agent/features/cli/)（`docker agent share push`、`docker agent share pull`、`docker agent alias`）。

## 推送代理

```bash
# 推送到 Docker Hub
$ docker agent share push ./agent.yaml docker.io/username/my-agent:latest

# 推送到 GitHub Container Registry
$ docker agent share push ./agent.yaml ghcr.io/username/my-agent:v1.0
```

## 拉取代理

```bash
# 拉取代理
$ docker agent share pull docker.io/username/my-agent:latest

# 从 Docker Hub 简写形式拉取
$ docker agent share pull myorg/agent:tag
```

## 签名和加密代理

`share push --key <key>` 保护代理，使持有匹配密钥的拉取者可以检查它是由您发布的且未被更改。YAML **始终以明文形式推送**；只有证明会进入 OCI 清单注释。`share pull --key <key>` 执行检查，如果检查失败则拒绝该工件。

密钥以内联方式提供，或作为以 `file://` 为前缀的路径（一个简单的前缀，不是 URL：`file://./agent.key`、`file:///etc/agent.key`、`file://~/.ssh/id_ed25519` 和 `file://C:\keys\agent.key` 都可以；没有百分号解码）。本身以 `file://` 开头的内联材料无法内联传递 — 请改用文件形式。`DOCKER_AGENT_ENCRYPT_KEY` 接受相同的形式，当未设置 `--key` 时使用。

```bash
# 非对称：使用私钥签名，使用公钥验证
$ docker agent share push ./agent.yaml myorg/agent:v1 --key file://~/.ssh/id_ed25519
$ docker agent share pull myorg/agent:v1 --key file://~/.ssh/id_ed25519.pub

# 对称：双方使用相同的密钥
$ openssl rand -hex 32 > agent.key
$ docker agent share push ./agent.yaml myorg/agent:v1 --key file://agent.key
$ docker agent share pull myorg/agent:v1 --key file://agent.key

# 对称，内联
$ docker agent share push ./agent.yaml myorg/agent:v1 --key "$(openssl rand -hex 32)"
```

### 密钥格式

密钥类型从其内容中检测：

| 密钥内容                                                   | 类型       | 签名 | 验证 | `--encrypt` |
| ---------------------------------------------------------- | ---------- | ---- | ---- | ----------- |
| PEM / OpenSSH **Ed25519** 私钥                             | 非对称     | ✓    | ✓    | ✗           |
| PEM / OpenSSH **ECDSA** 或 **RSA** 私钥                    | 非对称     | ✓    | ✓    | ✓           |
| PEM / OpenSSH 公钥（`.pub`）                               | 非对称     | ✗    | ✓    | ✗           |
| 其他任何内容：至少 16 字节的原始**密钥**                     | 对称       | ✓    | ✓    | ✓           |

不支持受密码保护的密钥。任何包含 PEM 边界（`-----BEGIN`）或 OpenSSH 密钥类型标记（`ssh-`、`ecdsa-sha2-`、`sk-ssh-`、`sk-ecdsa-`）的内容都被视为密钥，如果无法解析则被拒绝 — 损坏的公钥永远不会被静默用作密钥。对称密钥可以针对公共 YAML 进行离线猜测，因此请使用随机材料（`openssl rand -hex 32`），而不是密码。

### 模式

- **签名**（默认）：记录私钥上的签名或密钥上的 HMAC，覆盖描述工件的 in-toto 声明。任何拥有公钥或密钥的人都可以验证完整性、来源以及工件是否从其发布的引用提供。
- **加密**（`--encrypt`）：另外记录整个 YAML 的经过身份验证的加密副本。密钥或私钥的持有者可以仅从注释中恢复 YAML，而无需层。使用非对称密钥时，这需要私钥，并且仍会记录签名 — 加密到公钥的副本可能是由任何人生成的，因此它本身不能证明任何东西。

拉取端永远不需要选择：注释描述了记录的内容，验证会检查存在的任何内容。使用非对称密钥时，工件必须携带签名，这也可以防止将已签名的工件降级为仅加密的工件。

### 签名元数据（DSSE + in-toto）

签名不直接覆盖 YAML：它覆盖 [DSSE 信封](https://github.com/secure-systems-lab/dsse)（`application/vnd.dsse.envelope.v1+json`）中携带的 [in-toto Statement v1](https://github.com/in-toto/attestation/blob/main/spec/v1/statement.md)，以明文形式记录在 `io.docker.agent.attestation` 注释中。该格式是 cosign 和 in-toto 工具使用的格式，因此可以在没有 Docker Agent 的情况下读取和验证认证。

清单为其携带两个注释：

| 注释                           | 内容                                                                  |
| ------------------------------ | --------------------------------------------------------------------- |
| `io.docker.agent.attestation`  | DSSE 信封的 base64 编码（`application/vnd.dsse.envelope.v1+json`）     |
| `in-toto.io/predicate-type`    | 声明的 `predicateType`，以便消费者无需解码即可过滤                     |

`in-toto.io/predicate-type` 是 BuildKit 在其 in-toto 认证层上放置的相同密钥。它是签名之外的便利提示：验证始终使用签名声明内的 `predicateType` 并忽略注释。

```json
{
  "_type": "https://in-toto.io/Statement/v1",
  "subject": [
    {
      "name": "index.docker.io/myorg/agent:v1",
      "digest": { "sha256": "889871ef7773a7f535b04b7c79c456ce7f0f70983a3f073d33b2cee07f9939dc" }
    }
  ],
  "predicateType": "https://docker.com/docker-agent/share/publication/v1",
  "predicate": {
    "registry": "index.docker.io",
    "repository": "myorg/agent",
    "tag": "v1",
    "created": "2026-09-11T08:30:00Z"
  }
}
```

`subject` 是安全关键部分：`name` 是工件发布时的完全限定引用，`digest`（裸十六进制，如 in-toto 所要求的）覆盖存储在层中的代理 YAML。摘要将声明绑定到 YAML，因此与不同层配对的有效声明将被拒绝。名称将其绑定到位置，这使得可以检测到复制到另一个仓库或标签的已签名工件。`predicate` 携带发布元数据。

因为信封以明文形式存储，任何人都可以读取元数据；因为它已签名，只有密钥持有者才能生成它。签名覆盖 DSSE 预认证编码 `PAE("application/vnd.in-toto+json", <statement bytes>)`，验证始终使用完全接收的字节 — 从不使用重新序列化的副本。信封中的 `keyid` 是未经身份验证的提示，永远不会驱动验证决策。

在拉取时，验证成功后会打印元数据：

```console
$ docker agent share pull myorg/agent:v1 --key file://~/.ssh/id_ed25519.pub
Pulling agent myorg/agent:v1
Verified signature (ed25519)
  image:   index.docker.io/myorg/agent:v1
  digest:  sha256:889871ef7773a7f535b04b7c79c456ce7f0f70983a3f073d33b2cee07f9939dc
  created: 2026-09-11T08:30:00Z
Agent saved to myorg_agent:v1.yaml
```

无需密钥也可以读取元数据，但只有签名检查才能使其可信：

```bash
$ docker buildx imagetools inspect docker.io/myorg/agent:v1 --raw \
    | jq -r '.annotations["io.docker.agent.attestation"]' | base64 -d \
    | jq -r .payload | base64 -d | jq .
```

使用对称密钥的加密模式仅记录加密副本 — 它本身就是证明 — 因此此类工件不携带签名、认证（也没有 predicate-type 注释）。

#### 稍后添加元数据

声明的两个部分有意以不同方式处理：

- **声明**是严格的。`_type`、`subject`（及其设置的摘要）和 `predicateType` 是将工件绑定到其字节和位置的内容，因此验证者会拒绝其中的未知字段。
- **谓词**是宽松的。未来版本添加的字段将作为不透明值浮现，而不是被拒绝，未知的 `predicateType` 会产生"签名有效，谓词不理解"而不是失败。

因此，可以在不破坏已部署的验证者的情况下添加新的发布元数据。`predicateType` URI 是版本：对谓词形状的破坏性更改会获得新的 URI，旧的验证者在仍然检查签名和主题绑定的同时，会将谓词报告为不理解。

### 运行时验证

嵌入 Docker Agent 的程序可以将 `ocisource.WithVerificationKey(key)` 传递给 `sources.Resolve` 或 `ocisource.New`，以便在每次读取时验证来自 OCI 的代理，包括认证是否命名正在读取的引用。从 `github.com/docker/docker-agent` 导入 `pkg/config/sources` 和 `pkg/config/ocisource`。

### 签名覆盖和不覆盖的内容

认证对代理 YAML 和发布位置进行身份验证 — 清单中的其他内容都不进行身份验证。

| 已认证（在签名声明中）                                      | 未认证                                                                                                                                                                         |
| ----------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 通过主题 `digest` 的代理 YAML 字节                          | `org.opencontainers.image.authors`、`.licenses`、`.revision`、`.description`                                                                                                    |
| 通过主题 `name` 的已发布引用                                | `io.docker.agent.tags`、`io.docker.agent.version`、`io.docker.cagent.version`                                                                                                   |
| `predicateType` 和谓词（注册表、仓库、标签、创建日期）       | `in-toto.io/predicate-type`（提示；签名值在信封内）和 `org.opencontainers.image.created` 注释 — 签名副本在谓词中                                                               |

主题摘要覆盖代理 YAML 层，而不是清单：注释是清单的一部分，因此清单摘要无法在不产生循环依赖的情况下记录在其中。

实际后果是，任何可以推送到仓库的人都可以重写已签名工件的未认证注释，签名仍然会验证 — 他们描述的代理 YAML 无法更改，但围绕它的元数据可以更改。**不要基于这些注释构建策略。** 使用拉取端在验证后打印的值，这些值来自签名声明，并将清单中的其他所有内容视为建议。请注意，`created` 出现在两个地方：`share pull --key` 报告已签名的值，因此重写的注释不会更改验证客户端看到的内容。

认证整个清单意味着将信封发布为引用工件（OCI Referrers API），以便主题可以是清单摘要，该摘要也覆盖每个注释。这也是使认证可由 `cosign verify-attestation` 发现的方法：这里的信封是符合 DSSE/in-toto 的对象，但期望认证作为引用工件的工具不会在注释中找到它。

### 其他限制

谓词中的元数据是发布者声明的内容，而不是经过验证的身份：有效的签名证明密钥持有者发布了声称该元数据的工件，而不是声称是真实的。

在同一标签下提供较旧的签名版本不会被检测到：认证记录标签，而不是哪个版本是当前版本。当回滚保护重要时，请固定摘要（`myorg/agent@sha256:…`）。

## 从注册表运行

直接从注册表运行代理，而无需先拉取：

```bash
# 直接从 Docker Hub 运行
$ docker agent run docker.io/username/my-agent:latest

# Docker Hub 简写形式（隐含 docker.io）
$ docker agent run myorg/agent:tag

# 从多代理配置中运行特定代理
$ docker agent run docker.io/username/dev-team:latest -a developer
```

## 用作子代理

注册表代理可以直接用作多代理配置中的子代理 — 无需在本地定义它们：

```yaml
agents:
  root:
    model: openai/gpt-5
    description: 协调者
    instruction: 将任务委派给正确的子代理。
    sub_agents:
      - myorg/agent:tag             # 自动命名为 "agent"
      - my_reviewer:myorg/reviewer  # 显式命名为 "my_reviewer"
```

外部子代理会根据其最后一个路径段自动命名。使用 `name:reference` 语法为它们提供自定义名称。

每次 `docker agent run` 时都会针对注册表检查标签引用，这会在启动时为每个子代理添加一次网络往返。将它们固定到摘要（`myorg/agent@sha256:…`）以从缓存提供它们。

有关详细信息，请参阅[将外部子代理固定到摘要](/ai/docker-agent/concepts/multi-agent/#pin-external-sub-agents-to-a-digest)和[外部子代理](/ai/docker-agent/concepts/multi-agent/#external-sub-agents-from-registries)。

## 与别名一起使用

将 OCI 引用与别名组合以方便访问：

```bash
# 为注册表代理创建别名
$ docker agent alias add coder myorg/coder --yolo

# 现在只需运行
$ docker agent run coder
```

## 与 API 服务器一起使用

API 服务器支持具有自动刷新功能的 OCI 引用：

```bash
# 从注册表启动 API，每 10 分钟自动拉取
$ docker agent serve api docker.io/username/agent:latest --pull-interval 10
```

## 私有仓库

Docker Agent 支持从需要身份验证的私有 GitHub 仓库和注册表拉取。使用标准 Docker 登录或 GitHub 身份验证：

```bash
# 登录注册表
$ docker login docker.io

# 现在推送/拉取可用于私有仓库
$ docker agent share push ./agent.yaml docker.io/myorg/private-agent:latest
$ docker agent run docker.io/myorg/private-agent:latest
```

> [!NOTE]
> **Docker 身份验证**
>
> 从 `docker.com` 或 `*.docker.com` HTTPS URL（例如 `desktop.docker.com`）拉取或运行代理时，Docker Agent 会自动转发 Docker 令牌进行身份验证。如果 Docker Desktop 正在运行并已登录，则使用其令牌；否则，Docker Agent 会将 `docker login` 存储的访问令牌交换为新的 Docker 令牌。无论哪种方式，除了 `docker login`（或登录 Docker Desktop）之外，都不需要显式登录步骤。
>
> 注意：`docker.io`（标准 Docker Hub 注册表域）是一个单独的域，**不**被自动令牌转发覆盖。从 `docker.io` 或 `registry-1.docker.io` 拉取的代理仍需要 `docker login docker.io` 用于私有仓库。

> [!NOTE]
> **故障排除**
>
> 推送/拉取遇到问题？请参阅[故障排除](/ai/docker-agent/guides/troubleshooting/)以了解常见的注册表问题。

## 本地开发

对于本地开发和测试，您可以直接从本地 HTTP 服务器运行代理，而无需注册表：

```bash
# 在本地提供代理配置
$ python3 -m http.server 8080

# 直接通过 HTTP 运行
$ docker agent run http://localhost:8080/agent.yaml
$ docker agent run http://127.0.0.1:8080/agent.yaml
```

这对于在推送到注册表之前迭代从本地开发服务器提供的代理配置非常有用。同时支持 `localhost` 和 `127.0.0.1` 地址的纯 `http://` URL。

从 HTTP(S) URL 或 OCI 工件加载的代理配置在解压缩后限制为 32 MiB。
