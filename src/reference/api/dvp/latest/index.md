---
title: Docker Verified Publishers API 1.1.0
description: Docker Verified Publishers HTTP API reference, version 1.1.0.
---

# Docker Verified Publishers API 1.1.0

The Docker Verified Publishers API lets [Docker Verified Publishers](https://docs.docker.com/docker-hub/publish/) retrieve image pull analytics for their namespaces.

#### Reports

Reports are CSV files, optionally gzip-compressed, that Docker generates for each namespace every week or month. Use the reports endpoints to list the reports available for a namespace and to download them. Report types are:

- `consuming_domains`
- `benchmark`
- `impressions`
- `technographics`
- `technographic_domains`
- `trend`
- `summary`

#### Deprecated endpoints

The discovery and namespace data endpoints are deprecated and should no longer be used. They return the data points listed below as raw or summary data.

Summary data can be requested for a complete week (Monday through Sunday) or for a complete month (available on the first day of the following month). There are two levels of summary data:

- Repository-level, a summary of every namespace and repository
- Tag- or digest-level, a summary of every namespace, repository, and reference
  (tag or digest)

The summary data formats contain the following data points:

- Unique IP address count
- Pulls by tag count
- Pulls by digest count
- Version check count

Raw data can be requested for a complete week (Monday through Sunday) or for a complete month (available on the first day of the following month). Each action is represented as a single row. The raw data contains the following data points:

- Type (industry)
- Host (cloud provider)
- Country (geolocation)
- Timestamp
- Namespace
- Repository
- Reference (digest is always included, tag is provided when available)
- HTTP request method
- Action, one of the following:
  - Pull by tag
  - Pull by digest
  - Version check
- User-Agent

## Servers

- `https://hub.docker.com/api/publisher/proxylytics/v1`

## Operations

Full request and response details are on [docs.docker.com](/reference/api/dvp/latest/).

### discovery

| Method | Path | Summary |
|--------|------|---------|
| `GET` | `/` | [Get namespaces and repos](https://docs.docker.com/reference/api/dvp/latest/operations/getNamespaces/) |
| `GET` | `/namespaces` | [Get user's namespaces](https://docs.docker.com/reference/api/dvp/latest/operations/getUserNamespaces/) |
| `GET` | `/namespaces/{namespace}` | [Get namespace](https://docs.docker.com/reference/api/dvp/latest/operations/getNamespace/) |

### namespaces

| Method | Path | Summary |
|--------|------|---------|
| `GET` | `/namespaces/{namespace}/pulls` | [Get pull data](https://docs.docker.com/reference/api/dvp/latest/operations/getNamespacePulls/) |
| `GET` | `/namespaces/{namespace}/pulls/exports/years` | [Get years with data](https://docs.docker.com/reference/api/dvp/latest/operations/getNamespaceYears/) |
| `GET` | `/namespaces/{namespace}/pulls/exports/years/{year}/{timespantype}` | [Get timespans with data](https://docs.docker.com/reference/api/dvp/latest/operations/getNamespaceTimespans/) |
| `GET` | `/namespaces/{namespace}/pulls/exports/years/{year}/{timespantype}/{timespan}` | [Get namespace metadata for timespan](https://docs.docker.com/reference/api/dvp/latest/operations/getNamespaceTimespanMetadata/) |
| `GET` | `/namespaces/{namespace}/pulls/exports/years/{year}/{timespantype}/{timespan}/{dataview}` | [Get namespace data for timespan](https://docs.docker.com/reference/api/dvp/latest/operations/getNamespaceDataByTimespan/) |
| `GET` | `/namespaces/{namespace}/repos/{repo}/pulls` | [Get pull data](https://docs.docker.com/reference/api/dvp/latest/operations/getRepoPulls/) |
| `GET` | `/repos/pulls` | [Get pull data for multiple repos](https://docs.docker.com/reference/api/dvp/latest/operations/getManyReposPulls/) |

### reports

| Method | Path | Summary |
|--------|------|---------|
| `GET` | `/namespaces/{namespace}/reports` | [Get namespace reports](https://docs.docker.com/reference/api/dvp/latest/operations/getReports/) |
| `GET` | `/namespaces/{namespace}/reports/{filename}` | [Get namespace report](https://docs.docker.com/reference/api/dvp/latest/operations/getReport/) |

### authentication

| Method | Path | Summary |
|--------|------|---------|
| `POST` | `/v2/auth/token` | [Create access token](https://docs.docker.com/reference/api/dvp/latest/operations/AuthCreateAccessToken/) |
| `POST` | `/v2/users/2fa-login` | [Second factor authentication](https://docs.docker.com/reference/api/dvp/latest/operations/PostUsers2FALogin/) |
| `POST` | `/v2/users/login` | [Create an authentication token](https://docs.docker.com/reference/api/dvp/latest/operations/PostUsersLogin/) |
