---
title: 查询 Docker 加固镜像的 VEX
description: 使用 DHI GraphQL API 通过摘要为 Docker 加固镜像获取 VEX 声明和已抑制的 CVE。
---

# 查询 Docker 加固镜像的 VEX

这是使用 [DHI API](/dhi/tools/api) 通过摘要为 Docker 加固镜像 (DHI) 获取 VEX 声明和已抑制的 CVE 的指导示例,使用 `imagePackagesForImageCoords` 查询。该查询接受镜像摘要并返回每个包、针对它报告的每个 CVE、Docker 是否抑制该 CVE 以及原因。

> [!NOTE]
> 对于一次性查找或本地扫描工作流,[`docker scout vex get`](/dhi/how-to/scan#export-vex-attestations) 可能更简单。
> 当您需要以编程方式查询许多镜像时,请使用此处描述的 API。

有关 API 端点和身份验证,请参阅[使用 DHI API](/dhi/tools/api)。本页假设您已经有一个有效的令牌。

## 查询已抑制的 CVE

这是本示例中使用的 `imagePackagesForImageCoords` 查询。它获取镜像中的每个包、针对它报告的每个 CVE,以及 Docker 是否抑制该 CVE:

```graphql
query BaseVex($ctx: Context!, $q: IpImagePackagesForImageCoordsQuery!) {
  imagePackagesForImageCoords(context: $ctx, query: $q) {
    imagePackages {
      packages {
        package {
          purl
          name
          version
          vulnerabilities {
            sourceId
            isExcepted
            fixedBy
            cvss {
              severity
            }
            vulnerabilityExceptions {
              id
              sourceType
              type
              justification
              additionalDetails
              isDhiStatement
            }
          }
        }
      }
    }
  }
}
```

使用变量:

```json
{
  "ctx": { "organization": "your-org" },
  "q": {
    "digest": "sha256:<platform-manifest-digest>",
    "hostName": "hub.docker.com",
    "repoName": "your-org/your-repo",
    "includeExcepted": true,
    "includeNodsa": true
  }
}
```

有关完整的参数参考,请参阅 [`imagePackagesForImageCoords`](/dhi/tools/api#imagepackagesforimagecoords)。

### 获取访问令牌

按照[使用 DHI API](/dhi/tools/api#authentication)中的说明,将您的组织访问令牌 (OAT) 或个人访问令牌 (PAT) 交换为访问令牌:

```console
$ DHI_API_TOKEN=$(curl -s -X POST https://hub.docker.com/v2/auth/token \
  -H "Content-Type: application/json" \
  -d "{\"identifier\": \"<identifier>\", \"secret\": \"<token>\"}" \
  | jq -r .access_token)
```

对于 PAT,使用您的 Docker Hub 用户名作为 `identifier`,对于 OAT,使用您的组织名称。

### 发送请求

将查询和变量组合到[使用 DHI API](/dhi/tools/api#request-format)中描述的请求正文中。以下示例使用 `jq` 安全地构建正文,因为查询跨越多行:

```console
$ QUERY='query BaseVex($ctx: Context!, $q: IpImagePackagesForImageCoordsQuery!) {
  imagePackagesForImageCoords(context: $ctx, query: $q) {
    imagePackages {
      packages {
        package {
          purl
          name
          version
          vulnerabilities {
            sourceId
            isExcepted
            fixedBy
            cvss {
              severity
            }
            vulnerabilityExceptions {
              id
              sourceType
              type
              justification
              additionalDetails
              isDhiStatement
            }
          }
        }
      }
    }
  }
}'

$ curl https://api.dso.docker.com/v1/graphql \
  -H "Authorization: Bearer $DHI_API_TOKEN" \
  -H "Content-Type: application/json" \
  -d "$(jq -n --arg query "$QUERY" '{
    query: $query,
    variables: {
      ctx: { organization: "your-org" },
      q: {
        digest: "sha256:<platform-manifest-digest>",
        hostName: "hub.docker.com",
        repoName: "your-org/your-repo",
        includeExcepted: true,
        includeNodsa: true
      }
    }
  }')"
```

替换您的组织、摘要、主机和仓库。

## 示例响应

以下示例已修剪为单个包:

```json
{
  "package": {
    "purl": "pkg:deb/debian/tar@1.35%2Bdfsg-3.1%2Bdhi1?os_distro=trixie&os_name=debian&os_version=13",
    "name": "tar",
    "version": "1.35+dfsg-3.1+dhi1",
    "vulnerabilities": [
      {
        "sourceId": "CVE-2025-45582",
        "cvss": { "severity": "MEDIUM" },
        "fixedBy": null,
        "isExcepted": false,
        "vulnerabilityExceptions": []
      },
      {
        "sourceId": "CVE-2026-18477",
        "cvss": { "severity": "MEDIUM" },
        "fixedBy": null,
        "isExcepted": true,
        "vulnerabilityExceptions": [
          {
            "id": "debian-nodsa-CVE-2026-18477",
            "sourceType": "EXTERNAL",
            "type": "FALSE_POSITIVE",
            "justification": null,
            "additionalDetails": "Debian NODSA",
            "isDhiStatement": false
          }
        ]
      }
    ]
  }
}
```

使用 `isExcepted` 来判断 CVE 是否被抑制。有关完整的响应字段参考和 OpenVEX 映射,请参阅 [`imagePackagesForImageCoords`](/dhi/tools/api#imagepackagesforimagecoords)。

## 查询自定义镜像

DHI VEX 声明直接应用于使用[自定义功能](/dhi/how-to/customize)构建的镜像。查询自定义镜像自己的摘要,以在单个调用中获取其包、CVE 和抑制。您不需要单独查询基础镜像。

## 注意事项

给定摘要的抑制集可能会随着新公告和评估的发布而更改。按摘要缓存结果并使用较短的 TTL,而不是将响应视为永久性的。
