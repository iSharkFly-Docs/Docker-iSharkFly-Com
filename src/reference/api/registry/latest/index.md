---
title: Registry API 2
description: Registry HTTP API reference, version 2.
---

# Registry API 2

Docker Hub is an OCI-compliant registry, which means it adheres to the open
standards defined by the Open Container Initiative (OCI) for distributing
container images. This ensures compatibility with a wide range of tools and
platforms in the container ecosystem.

This reference documents the Docker Hub-supported subset of the Registry HTTP API V2.
It focuses on pulling, pushing, and deleting images. It does not cover the full OCI Distribution Specification.

For the complete OCI specification, see [OCI Distribution Specification](https://github.com/opencontainers/distribution-spec).

## Servers

- `https://registry-1.docker.io`: Docker Hub registry API

## Operations

Full request and response details are on [docs.docker.com](/reference/api/registry/latest/).

### Blobs

| Method | Path | Summary |
|--------|------|---------|
| `POST` | `/v2/{name}/blobs/uploads/` | [Initiate blob upload or attempt cross-repository blob mount](https://docs.docker.com/reference/api/registry/latest/operations/InitiateBlobUpload/) |
| `GET` | `/v2/{name}/blobs/uploads/{uuid}` | [Get blob upload status](https://docs.docker.com/reference/api/registry/latest/operations/GetBlobUploadStatus/) |
| `PUT` | `/v2/{name}/blobs/uploads/{uuid}` | [Complete blob upload](https://docs.docker.com/reference/api/registry/latest/operations/CompleteBlobUpload/) |
| `DELETE` | `/v2/{name}/blobs/uploads/{uuid}` | [Cancel blob upload](https://docs.docker.com/reference/api/registry/latest/operations/CancelBlobUpload/) |
| `PATCH` | `/v2/{name}/blobs/uploads/{uuid}` | [Upload blob chunk](https://docs.docker.com/reference/api/registry/latest/operations/UploadBlobChunk/) |
| `GET` | `/v2/{name}/blobs/{digest}` | [Retrieve blob](https://docs.docker.com/reference/api/registry/latest/operations/GetBlob/) |
| `HEAD` | `/v2/{name}/blobs/{digest}` | [Check existence of blob](https://docs.docker.com/reference/api/registry/latest/operations/CheckBlobExists/) |

### Manifests

| Method | Path | Summary |
|--------|------|---------|
| `GET` | `/v2/{name}/manifests/{reference}` | [Get image manifest](https://docs.docker.com/reference/api/registry/latest/operations/GetImageManifest/) |
| `PUT` | `/v2/{name}/manifests/{reference}` | [Put image manifest](https://docs.docker.com/reference/api/registry/latest/operations/PutImageManifest/) |
| `DELETE` | `/v2/{name}/manifests/{reference}` | [Delete image manifest](https://docs.docker.com/reference/api/registry/latest/operations/DeleteImageManifest/) |
| `HEAD` | `/v2/{name}/manifests/{reference}` | [Check if manifest exists](https://docs.docker.com/reference/api/registry/latest/operations/HeadImageManifest/) |
