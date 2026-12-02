---
title: Registry API 2
description: Registry HTTP API 参考，版本 2。
---

# Registry API 2

Docker Hub 是一个符合 OCI 标准的注册表，这意味着它遵循开放容器倡议（OCI）定义的开放标准来分发容器镜像。这确保了与容器生态系统中广泛的工具和平台的兼容性。

本参考文档记录了 Docker Hub 支持的 Registry HTTP API V2 子集。它专注于拉取、推送和删除镜像。它不涵盖完整的 OCI 分发规范。

有关完整的 OCI 规范，请参阅 [OCI 分发规范](https://github.com/opencontainers/distribution-spec)。

## 服务器

- `https://registry-1.docker.io`：Docker Hub 注册表 API

## 操作

完整的请求和响应详情见 [docs.docker.com](/reference/api/registry/latest/)。

### Blob（二进制大对象）

| 方法 | 路径 | 摘要 |
|--------|------|---------|
| `POST` | `/v2/{name}/blobs/uploads/` | [启动 blob 上传或尝试跨仓库 blob 挂载](https://docs.docker.com/reference/api/registry/latest/operations/InitiateBlobUpload/) |
| `GET` | `/v2/{name}/blobs/uploads/{uuid}` | [获取 blob 上传状态](https://docs.docker.com/reference/api/registry/latest/operations/GetBlobUploadStatus/) |
| `PUT` | `/v2/{name}/blobs/uploads/{uuid}` | [完成 blob 上传](https://docs.docker.com/reference/api/registry/latest/operations/CompleteBlobUpload/) |
| `DELETE` | `/v2/{name}/blobs/uploads/{uuid}` | [取消 blob 上传](https://docs.docker.com/reference/api/registry/latest/operations/CancelBlobUpload/) |
| `PATCH` | `/v2/{name}/blobs/uploads/{uuid}` | [上传 blob 块](https://docs.docker.com/reference/api/registry/latest/operations/UploadBlobChunk/) |
| `GET` | `/v2/{name}/blobs/{digest}` | [检索 blob](https://docs.docker.com/reference/api/registry/latest/operations/GetBlob/) |
| `HEAD` | `/v2/{name}/blobs/{digest}` | [检查 blob 是否存在](https://docs.docker.com/reference/api/registry/latest/operations/CheckBlobExists/) |

### 清单（Manifests）

| 方法 | 路径 | 摘要 |
|--------|------|---------|
| `GET` | `/v2/{name}/manifests/{reference}` | [获取镜像清单](https://docs.docker.com/reference/api/registry/latest/operations/GetImageManifest/) |
| `PUT` | `/v2/{name}/manifests/{reference}` | [推送镜像清单](https://docs.docker.com/reference/api/registry/latest/operations/PutImageManifest/) |
| `DELETE` | `/v2/{name}/manifests/{reference}` | [删除镜像清单](https://docs.docker.com/reference/api/registry/latest/operations/DeleteImageManifest/) |
| `HEAD` | `/v2/{name}/manifests/{reference}` | [检查清单是否存在](https://docs.docker.com/reference/api/registry/latest/operations/HeadImageManifest/) |
