---
title: 批量迁移镜像
description: 了解如何使用脚本和自动化在组织之间迁移多个 Docker 镜像和标签。
---

# 批量迁移镜像

本指南向您展示如何在 Docker Hub 组织或命名空间之间批量迁移 Docker 镜像。无论您是整合存储库、更改组织结构，还是将镜像迁移到新帐户，这些技术都能帮助您高效迁移，同时保持镜像完整性。

本主题按规模逐步构建：

1. [迁移单个镜像标签](#migrate-a-single-image-tag)
2. [迁移存储库的所有标签](#migrate-all-tags-for-a-repository)
3. [迁移多个存储库](#migrate-multiple-repositories)

此工作流推荐的工具是 `crane`。同时也展示了使用 `regctl` 的等效替代方案。这两种工具都可以执行注册表到注册表的复制，无需在本地拉取镜像，并保留多架构镜像。

推荐使用 `crane`，因为它简单且专注于镜像复制工作流。`regctl` 也是不错的选择，特别是如果您已经使用它来执行镜像复制之外的更广泛的注册表管理任务。

> [!NOTE]
>
> 本主题中的主要工作流仅操作已标记的镜像。未标记的清单或不再可从标签访问的内容不会被迁移。实际上，这些通常是未使用的工件，但在迁移之前请注意此限制。虽然您可以使用[摘要引用](#migrate-by-digest)迁移特定的未标记清单，但没有 API 可以枚举存储库中的未标记清单。

## 先决条件

在开始之前，请确保您具备：

- 已安装以下工具之一并在您的 `$PATH` 中可用：
  - [`crane`](https://github.com/google/go-containerregistry)
  - [`regctl`](https://regclient.org/usage/regctl/)
- 对源组织和目标组织都具有推送访问权限
- 已为您选择的工具配置注册表身份验证

## 向注册表进行身份验证

这两种工具都直接针对注册表进行身份验证：

- `crane` 使用 Docker 凭据助手和 `~/.docker/config.json`。请参阅 [crane 文档](https://github.com/google/go-containerregistry/tree/main/cmd/crane/doc)。
- `regctl` 使用自己的配置文件，可以导入 Docker 凭据。请参阅 [regctl 文档](https://github.com/regclient/regclient/tree/main/docs)。

请按照您的注册表和所选工具的身份验证说明进行操作。

## 迁移单个镜像标签

这是最简单和最常见的迁移场景。

以下示例脚本直接在注册表之间复制镜像清单，并在存在多架构镜像时保留它们。对要迁移的每个标签重复此过程。将环境变量值替换为您的源组织和目标组织名称、存储库名称和标签。

```bash
#!/usr/bin/env bash
set -euo pipefail

SRC_ORG="oldorg"
DEST_ORG="neworg"
REPO="myapp"
TAG="1.2.3"

SRC_IMAGE="${SRC_ORG}/${REPO}:${TAG}"
DEST_IMAGE="${DEST_ORG}/${REPO}:${TAG}"

# 使用 crane（推荐）
crane cp "${SRC_IMAGE}" "${DEST_IMAGE}"

# 使用 regctl（替代方案）
# regctl image copy "${SRC_IMAGE}" "${DEST_IMAGE}"
```

### 通过摘要迁移

要通过摘要而不是标签迁移特定镜像，请在源引用中使用摘要。这在您需要迁移确切的镜像版本时很有用，即使标签已更新。将环境变量值替换为您的源组织和目标组织名称、存储库名称、摘要和标签。您可以在复制操作中选择使用 `crane` 或 `regctl`。

```bash
#!/usr/bin/env bash
set -euo pipefail

SRC_ORG="oldorg"
DEST_ORG="neworg"
REPO="myapp"
DIGEST="sha256:abcd1234..."
TAG="stable"

SRC_IMAGE="${SRC_ORG}/${REPO}@${DIGEST}"
DEST_IMAGE="${DEST_ORG}/${REPO}:${TAG}"

# 使用 crane
crane cp "${SRC_IMAGE}" "${DEST_IMAGE}"

# 使用 regctl
# regctl image copy "${SRC_IMAGE}" "${DEST_IMAGE}"
```

## 迁移存储库的所有标签

要迁移存储库中的每个已标记镜像，请使用 Docker Hub API 枚举标签并复制每一个。以下示例脚本检索给定存储库的所有标签并在循环中迁移它们。这种方法可扩展到具有多个标签的存储库，而不会耗尽本地资源。请注意，Docker Hub 请求有速率限制，因此对于大型存储库，您可能需要添加延迟或分页处理。

将环境变量值替换为您的源组织和目标组织名称以及存储库名称。如果您的源存储库是私有的，还需使用具有拉取访问权限的凭据设置 `HUB_USER` 和 `HUB_TOKEN`。您还可以在复制操作中选择使用 `crane` 或 `regctl`。

```bash
#!/usr/bin/env bash
set -euo pipefail

# 如果设置了环境变量则使用它们，否则使用默认值
SRC_ORG="${SRC_ORG:-oldorg}"
DEST_ORG="${DEST_ORG:-neworg}"
REPO="${REPO:-myapp}"

# 可选：用于私有存储库
# HUB_USER="your-username"
# HUB_TOKEN="your-access-token"
# AUTH="-u ${HUB_USER}:${HUB_TOKEN}"
AUTH=""

TOOL="crane"   # 或: TOOL="regctl"

TAGS_URL="https://hub.docker.com/v2/repositories/${SRC_ORG}/${REPO}/tags?page_size=100"

while [[ -n "${TAGS_URL}" && "${TAGS_URL}" != "null" ]]; do
  RESP=$(curl -fsSL ${AUTH} "${TAGS_URL}")

  echo "${RESP}" | jq -r '.results[].name' | while read -r TAG; do
    [[ -z "${TAG}" ]] && continue

    SRC_IMAGE="${SRC_ORG}/${REPO}:${TAG}"
    DEST_IMAGE="${DEST_ORG}/${REPO}:${TAG}"

    echo "Migrating ${SRC_IMAGE} → ${DEST_IMAGE}"

    case "${TOOL}" in
      crane)
        crane cp "${SRC_IMAGE}" "${DEST_IMAGE}"
        ;;
      regctl)
        regctl image copy "${SRC_IMAGE}" "${DEST_IMAGE}"
        ;;
    esac
  done

  TAGS_URL=$(echo "${RESP}" | jq -r '.next')
done
```

> [!NOTE]
>
> 如果您的帐户具有权限，Docker Hub 会在首次推送时自动创建目标存储库。

## 迁移多个存储库

要迁移多个存储库，请创建一个列表并为每个存储库运行单存储库脚本。

例如，创建一个包含存储库名称的 `repos.txt` 文件：

```text
api
web
worker
```

将上一节中的脚本保存为 `migrate-single-repo.sh`。然后，运行以下示例脚本来处理文件中的每个存储库。将环境变量值替换为您的源组织和目标组织名称。

```bash
#!/usr/bin/env bash
set -euo pipefail

SRC_ORG="oldorg"
DEST_ORG="neworg"

while read -r REPO; do
  [[ -z "${REPO}" ]] && continue
  echo "==== Migrating repo: ${REPO}"
  SRC_ORG="${SRC_ORG}" DEST_ORG="${DEST_ORG}" REPO="${REPO}" ./migrate-single-repo.sh
done < repos.txt
```

## 验证迁移完整性

复制后，通过比较摘要来验证源和目标是否匹配。

### 基本摘要验证

以下示例脚本从源和目标检索特定标签的镜像摘要并进行比较。如果摘要匹配，则迁移成功。将环境变量值替换为您的源组织和目标组织名称、存储库名称和标签。您可以选择使用 `crane` 或 `regctl` 来检索摘要。

```bash
#!/usr/bin/env bash
set -euo pipefail

SRC_ORG="oldorg"
DEST_ORG="neworg"
REPO="myapp"
TAG="1.2.3"

SRC_IMAGE="${SRC_ORG}/${REPO}:${TAG}"
DEST_IMAGE="${DEST_ORG}/${REPO}:${TAG}"

# 使用 crane
SRC_DIGEST=$(crane digest "${SRC_IMAGE}")
DEST_DIGEST=$(crane digest "${DEST_IMAGE}")

# 使用 regctl（替代方案）
# SRC_DIGEST=$(regctl image digest "${SRC_IMAGE}")
# DEST_DIGEST=$(regctl image digest "${DEST_IMAGE}")

echo "Source:      ${SRC_DIGEST}"
echo "Destination: ${DEST_DIGEST}"

if [[ "${SRC_DIGEST}" == "${DEST_DIGEST}" ]]; then
  echo "✓ Migration verified: digests match"
else
  echo "✗ Migration failed: digests do not match"
  exit 1
fi
```

### 多架构验证

对于多架构镜像，还要验证清单列表以确保所有平台都已正确复制。将环境变量值替换为您的源组织和目标组织名称、存储库名称和标签。您可以选择使用 `crane` 或 `regctl` 来检索清单。

```bash
#!/usr/bin/env bash
set -euo pipefail

SRC_ORG="oldorg"
DEST_ORG="neworg"
REPO="myapp"
TAG="1.2.3"

SRC_IMAGE="${SRC_ORG}/${REPO}:${TAG}"
DEST_IMAGE="${DEST_ORG}/${REPO}:${TAG}"

# 使用 crane
SRC_MANIFEST=$(crane manifest "${SRC_IMAGE}")
DEST_MANIFEST=$(crane manifest "${DEST_IMAGE}")

# 使用 regctl（替代方案）
# SRC_MANIFEST=$(regctl image manifest --format raw-body "${SRC_IMAGE}")
# DEST_MANIFEST=$(regctl image manifest --format raw-body "${DEST_IMAGE}")

# 检查是否是清单列表（多架构）
if echo "${SRC_MANIFEST}" | jq -e '.manifests' > /dev/null 2>&1; then
  echo "Multi-arch image detected"
  
  # 比较平台列表
  SRC_PLATFORMS=$(echo "${SRC_MANIFEST}" | jq -r '.manifests[] | "\(.platform.os)/\(.platform.architecture)"' | sort)
  DEST_PLATFORMS=$(echo "${DEST_MANIFEST}" | jq -r '.manifests[] | "\(.platform.os)/\(.platform.architecture)"' | sort)
  
  if [[ "${SRC_PLATFORMS}" == "${DEST_PLATFORMS}" ]]; then
    echo "✓ Platform list matches:"
    echo "${SRC_PLATFORMS}"
  else
    echo "✗ Platform lists do not match"
    echo "Source platforms:"
    echo "${SRC_PLATFORMS}"
    echo "Destination platforms:"
    echo "${DEST_PLATFORMS}"
    exit 1
  fi
else
  echo "Single-arch image"
fi
```

## 完成迁移

迁移镜像后，请完成以下附加步骤：

1. 在 Docker Hub UI 或通过 API 复制存储库元数据：

   - README 内容
   - 存储库描述
   - 主题和标签

2. 配置存储库设置以匹配源：

   - 可见性（公共或私有）
   - 团队权限和访问控制

3. 在目标组织中重新配置集成：

   - Webhooks
   - 自动构建
   - 安全扫描器

4. 更新项目中的镜像引用：

   - 在 Dockerfile 中将 `FROM oldorg/repo:tag` 更改为 `FROM neworg/repo:tag`
   - 更新部署配置
   - 更新文档

5. 弃用旧位置：
   - 更新源存储库描述以指向新位置
   - 考虑在将旧存储库设为私有或只读之前添加宽限期
