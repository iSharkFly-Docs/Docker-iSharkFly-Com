---
title: Docker Verified Publisher API changelog
description: Docker Verified Publisher API changelog
outline:
  - 2
  - 2
---

# Docker Verified Publisher API changelog

Here you can learn about the latest changes, new features, bug fixes, and known
issues for Docker Verified Publisher API.

---

## 2026-12-15

### New

- Rename the API to Docker Verified Publishers API and release version 1.1.0
- Add the `GET /namespaces/{namespace}/reports` and
  `GET /namespaces/{namespace}/reports/{filename}` endpoints
- Add the `POST /v2/auth/token` endpoint

### Deprecated

- Deprecate the discovery and namespace data endpoints. See
  [Deprecated endpoints](/reference/api/dvp/deprecated).
- Deprecate the `POST /v2/users/login` endpoint

### Changed

- Change the base URL to `https://hub.docker.com/api/publisher/proxylytics/v1`

## 2025-06-27

### New

- Create changelog
