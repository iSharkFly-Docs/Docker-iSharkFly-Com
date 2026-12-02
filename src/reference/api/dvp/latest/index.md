---
title: Publisher analytics API 1.0.0
description: Publisher analytics HTTP API reference, version 1.0.0.
---

# Publisher analytics API 1.0.0

The Docker DVP Data API allows [Docker Verified Publishers](https://docs.docker.com/docker-hub/publish/) to view image pull analytics data for their namespaces. Analytics data can be retrieved in a CSV as raw data, or in a summary format.
  
#### Summary data

In your summary data CSV, you will have access to the data points listed below. You can request summary data for a complete week (Monday through Sunday) or for a complete month (available on the first day of the following month). 

There are two levels of summary data:

- Repository-level, a summary of every namespace and repository
- Tag- or digest-level, a summary of every namespace, repository, and reference
  (tag or digest)

The summary data formats contain the following data points:

- Unique IP address count
- Pulls by tag count
- Pulls by digest count
- Version check count

#### Raw data

In your raw data CSV you will have access to the data points listed below. You can request raw data for a complete week (Monday through Sunday) or for a complete month (available on the first day of the following month). **Note:** each action is represented as a single row.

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

- `https://hub.docker.com/api/publisher/analytics/v1`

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

### authentication

| Method | Path | Summary |
|--------|------|---------|
| `POST` | `/v2/users/2fa-login` | [Second factor authentication](https://docs.docker.com/reference/api/dvp/latest/operations/PostUsers2FALogin/) |
| `POST` | `/v2/users/login` | [Create an authentication token](https://docs.docker.com/reference/api/dvp/latest/operations/PostUsersLogin/) |
