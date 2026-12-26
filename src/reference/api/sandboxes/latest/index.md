---
title: Docker Sandboxes API v0
description: Docker Sandboxes HTTP API reference, version v0.
---

# Docker Sandboxes API v0

The `/v0` API for sandboxes and orchestration is experimental and may introduce breaking changes.

Cloud requests require a bearer token (`Authorization: Bearer <token>`). Local requests use the daemon socket and its Docker sign-in. See [Connect to a local or Cloud sandbox](/sandboxes-api/connect).

Every response carries an `X-Request-Id` header; a well-formed inbound `X-Request-Id` is echoed, otherwise one is generated. Responses with status 503 carry `Retry-After`; a 429 carries it only for a known rate limit, whose `details.reason` is `RATE_LIMITED`.

JSON responses, including errors, carry an advisory `_info` string for humans and agents. Do not parse it. The OpenAPI document returned by `GET /v0/openapi` is the exception.

Only documented query parameters and conditional or idempotency headers are accepted; unsupported ones return 400 `unsupported`. Query parameters may appear only once unless documented otherwise. Invalid parameter values return 400.

JSON request bodies reject unknown fields, duplicate keys and field names with incorrect casing, except within maps and opaque payloads declared by the schema. The default request body limit is 1 MiB; operations with other limits document them.

Every error uses the one `Error` envelope. Error responses are sent with `Cache-Control: no-store`; 401 responses add `WWW-Authenticate: Bearer realm="public-api"`.

Every `GET` route also answers `HEAD` through the HTTP server's implicit handling; `HEAD` operations are not listed.

## Servers

- `https://public-api.docker.com`: Docker Sandboxes Cloud API

## Operations

Full request and response details are on [docs.docker.com](/reference/api/sandboxes/latest/).

### Features

| Method | Path | Summary |
|--------|------|---------|
| `GET` | `/v0/features` | [Describe the behaviour and limits of every operation.](https://docs.docker.com/reference/api/sandboxes/latest/operations/getFeatures/) |
| `GET` | `/v0/openapi` | [Return the OpenAPI document of this API.](https://docs.docker.com/reference/api/sandboxes/latest/operations/getOpenAPIDocument/) |

### Identity

| Method | Path | Summary |
|--------|------|---------|
| `POST` | `/v0/identity/exchange` | [Exchange a Docker identity token](https://docs.docker.com/reference/api/sandboxes/latest/operations/exchangeIdentity/) |

### Images

| Method | Path | Summary |
|--------|------|---------|
| `GET` | `/v0/images` | [List images](https://docs.docker.com/reference/api/sandboxes/latest/operations/listImages/) |
| `POST` | `/v0/images` | [Create an image](https://docs.docker.com/reference/api/sandboxes/latest/operations/createImage/) |
| `GET` | `/v0/images/{image_id}` | [Get an image](https://docs.docker.com/reference/api/sandboxes/latest/operations/getImage/) |
| `DELETE` | `/v0/images/{image_id}` | [Delete an image](https://docs.docker.com/reference/api/sandboxes/latest/operations/deleteImage/) |
| `PATCH` | `/v0/images/{image_id}` | [Update an image](https://docs.docker.com/reference/api/sandboxes/latest/operations/updateImage/) |
| `GET` | `/v0/images/{image_id}/export` | [Download an image archive](https://docs.docker.com/reference/api/sandboxes/latest/operations/exportImage/) |
| `GET` | `/v0/images/{image_id}/pull-spec` | [Get the material needed to pull an image](https://docs.docker.com/reference/api/sandboxes/latest/operations/getImagePullSpec/) |

### Kits

| Method | Path | Summary |
|--------|------|---------|
| `POST` | `/v0/kits/resolve` | [Resolve kits and preview their composition](https://docs.docker.com/reference/api/sandboxes/latest/operations/resolveKits/) |

### Operations

| Method | Path | Summary |
|--------|------|---------|
| `GET` | `/v0/operations/{operation_id}` | [Get an operation](https://docs.docker.com/reference/api/sandboxes/latest/operations/getOperation/) |
| `GET` | `/v0/operations/{operation_id}/events` | [Follow an operation as an event stream](https://docs.docker.com/reference/api/sandboxes/latest/operations/getOperationEvents/) |

### Policies

| Method | Path | Summary |
|--------|------|---------|
| `GET` | `/v0/policies` | [List policies](https://docs.docker.com/reference/api/sandboxes/latest/operations/listPolicies/) |
| `POST` | `/v0/policies` | [Create a policy](https://docs.docker.com/reference/api/sandboxes/latest/operations/createPolicy/) |
| `GET` | `/v0/policies/{policy_id}` | [Get a policy](https://docs.docker.com/reference/api/sandboxes/latest/operations/getPolicy/) |
| `DELETE` | `/v0/policies/{policy_id}` | [Delete a policy](https://docs.docker.com/reference/api/sandboxes/latest/operations/deletePolicy/) |
| `PATCH` | `/v0/policies/{policy_id}` | [Update a policy](https://docs.docker.com/reference/api/sandboxes/latest/operations/updatePolicy/) |

### Network policies

| Method | Path | Summary |
|--------|------|---------|
| `GET` | `/v0/policy-logs` | [List policy log entries](https://docs.docker.com/reference/api/sandboxes/latest/operations/listPolicyLogs/) |
| `GET` | `/v0/sandboxes/{sandbox_id}/network-policy` | [Get the network policy of a sandbox](https://docs.docker.com/reference/api/sandboxes/latest/operations/getNetworkPolicy/) |
| `GET` | `/v0/sandboxes/{sandbox_id}/policy-logs` | [List policy log entries of a sandbox](https://docs.docker.com/reference/api/sandboxes/latest/operations/listSandboxPolicyLogs/) |

### Sandboxes

| Method | Path | Summary |
|--------|------|---------|
| `GET` | `/v0/sandboxes` | [List sandboxes.](https://docs.docker.com/reference/api/sandboxes/latest/operations/listSandboxes/) |
| `POST` | `/v0/sandboxes` | [Create a sandbox.](https://docs.docker.com/reference/api/sandboxes/latest/operations/createSandbox/) |
| `GET` | `/v0/sandboxes/{sandbox_id}` | [Get a sandbox.](https://docs.docker.com/reference/api/sandboxes/latest/operations/getSandbox/) |
| `DELETE` | `/v0/sandboxes/{sandbox_id}` | [Delete a sandbox.](https://docs.docker.com/reference/api/sandboxes/latest/operations/deleteSandbox/) |
| `PATCH` | `/v0/sandboxes/{sandbox_id}` | [Update a sandbox.](https://docs.docker.com/reference/api/sandboxes/latest/operations/updateSandbox/) |
| `POST` | `/v0/sandboxes/{sandbox_id}/endpoint-tokens` | [Issue a short-lived token for the sandbox endpoint](https://docs.docker.com/reference/api/sandboxes/latest/operations/createEndpointToken/) |
| `POST` | `/v0/sandboxes/{sandbox_id}/renew-timeout` | [Reset the absolute deadline of a sandbox to now plus the timeout.](https://docs.docker.com/reference/api/sandboxes/latest/operations/renewSandboxTimeout/) |
| `POST` | `/v0/sandboxes/{sandbox_id}/ssh-certificates` | [Issue an SSH certificate for the sandbox](https://docs.docker.com/reference/api/sandboxes/latest/operations/createSshCertificate/) |
| `POST` | `/v0/sandboxes/{sandbox_id}/start` | [Start a stopped sandbox.](https://docs.docker.com/reference/api/sandboxes/latest/operations/startSandbox/) |
| `POST` | `/v0/sandboxes/{sandbox_id}/stop` | [Stop a running sandbox.](https://docs.docker.com/reference/api/sandboxes/latest/operations/stopSandbox/) |

### Processes

| Method | Path | Summary |
|--------|------|---------|
| `POST` | `/v0/sandboxes/{sandbox_id}/exec` | [Run a command to completion and return its output.](https://docs.docker.com/reference/api/sandboxes/latest/operations/execProcess/) |
| `GET` | `/v0/sandboxes/{sandbox_id}/processes` | [List the processes of a sandbox.](https://docs.docker.com/reference/api/sandboxes/latest/operations/listProcesses/) |
| `POST` | `/v0/sandboxes/{sandbox_id}/processes` | [Start a process in a sandbox.](https://docs.docker.com/reference/api/sandboxes/latest/operations/startProcess/) |
| `GET` | `/v0/sandboxes/{sandbox_id}/processes/{process_id}` | [Get a process.](https://docs.docker.com/reference/api/sandboxes/latest/operations/getProcess/) |
| `GET` | `/v0/sandboxes/{sandbox_id}/processes/{process_id}/interact` | [Attach to a process over a WebSocket.](https://docs.docker.com/reference/api/sandboxes/latest/operations/interactProcess/) |
| `GET` | `/v0/sandboxes/{sandbox_id}/processes/{process_id}/output` | [Read the output of a process from a cursor.](https://docs.docker.com/reference/api/sandboxes/latest/operations/getProcessOutput/) |
| `POST` | `/v0/sandboxes/{sandbox_id}/processes/{process_id}/signal` | [Send a signal to a process.](https://docs.docker.com/reference/api/sandboxes/latest/operations/signalProcess/) |

### Files

| Method | Path | Summary |
|--------|------|---------|
| `GET` | `/v0/sandboxes/{sandbox_id}/files/content` | [Download a file from a sandbox](https://docs.docker.com/reference/api/sandboxes/latest/operations/getSandboxFileContent/) |
| `PUT` | `/v0/sandboxes/{sandbox_id}/files/content` | [Upload a file to a sandbox](https://docs.docker.com/reference/api/sandboxes/latest/operations/replaceSandboxFileContent/) |
| `GET` | `/v0/sandboxes/{sandbox_id}/files/export` | [Download a file or directory tree from a sandbox as a tar archive](https://docs.docker.com/reference/api/sandboxes/latest/operations/exportSandboxFiles/) |
| `POST` | `/v0/sandboxes/{sandbox_id}/files/import` | [Upload a tar archive into a sandbox directory](https://docs.docker.com/reference/api/sandboxes/latest/operations/importSandboxFiles/) |

### Ports

| Method | Path | Summary |
|--------|------|---------|
| `GET` | `/v0/sandboxes/{sandbox_id}/ports` | [List the published ports of a sandbox](https://docs.docker.com/reference/api/sandboxes/latest/operations/listPorts/) |
| `POST` | `/v0/sandboxes/{sandbox_id}/ports` | [Publish a sandbox port](https://docs.docker.com/reference/api/sandboxes/latest/operations/createPort/) |
| `GET` | `/v0/sandboxes/{sandbox_id}/ports/{port_number}` | [Get a published port](https://docs.docker.com/reference/api/sandboxes/latest/operations/getPort/) |
| `DELETE` | `/v0/sandboxes/{sandbox_id}/ports/{port_number}` | [Unpublish a sandbox port](https://docs.docker.com/reference/api/sandboxes/latest/operations/deletePort/) |

### Snapshots

| Method | Path | Summary |
|--------|------|---------|
| `POST` | `/v0/sandboxes/{sandbox_id}/snapshots` | [Snapshot a sandbox](https://docs.docker.com/reference/api/sandboxes/latest/operations/createSnapshot/) |
| `GET` | `/v0/snapshots` | [List snapshots](https://docs.docker.com/reference/api/sandboxes/latest/operations/listSnapshots/) |
| `GET` | `/v0/snapshots/{snapshot_id}` | [Get a snapshot](https://docs.docker.com/reference/api/sandboxes/latest/operations/getSnapshot/) |
| `DELETE` | `/v0/snapshots/{snapshot_id}` | [Delete a snapshot](https://docs.docker.com/reference/api/sandboxes/latest/operations/deleteSnapshot/) |
| `POST` | `/v0/snapshots/{snapshot_id}/restore` | [Restore a snapshot into a new sandbox](https://docs.docker.com/reference/api/sandboxes/latest/operations/restoreSnapshot/) |

### Schedules

| Method | Path | Summary |
|--------|------|---------|
| `GET` | `/v0/schedules` | [List schedules](https://docs.docker.com/reference/api/sandboxes/latest/operations/listSchedules/) |
| `POST` | `/v0/schedules` | [Create a schedule](https://docs.docker.com/reference/api/sandboxes/latest/operations/createSchedule/) |
| `GET` | `/v0/schedules/{schedule_id}` | [Get a schedule](https://docs.docker.com/reference/api/sandboxes/latest/operations/getSchedule/) |
| `PUT` | `/v0/schedules/{schedule_id}` | [Replace a schedule](https://docs.docker.com/reference/api/sandboxes/latest/operations/replaceSchedule/) |
| `DELETE` | `/v0/schedules/{schedule_id}` | [Delete a schedule](https://docs.docker.com/reference/api/sandboxes/latest/operations/deleteSchedule/) |
| `GET` | `/v0/schedules/{schedule_id}/runs` | [List runs of a schedule](https://docs.docker.com/reference/api/sandboxes/latest/operations/listScheduleRuns/) |
| `POST` | `/v0/schedules/{schedule_id}/runs` | [Run a schedule now](https://docs.docker.com/reference/api/sandboxes/latest/operations/createScheduleRun/) |
| `GET` | `/v0/schedules/{schedule_id}/runs/{run_id}` | [Get a run](https://docs.docker.com/reference/api/sandboxes/latest/operations/getScheduleRun/) |

### Secrets

| Method | Path | Summary |
|--------|------|---------|
| `GET` | `/v0/secrets` | [List secrets](https://docs.docker.com/reference/api/sandboxes/latest/operations/listSecrets/) |
| `POST` | `/v0/secrets` | [Create a secret](https://docs.docker.com/reference/api/sandboxes/latest/operations/createSecret/) |
| `GET` | `/v0/secrets/{secret_id}` | [Get a secret](https://docs.docker.com/reference/api/sandboxes/latest/operations/getSecret/) |
| `PUT` | `/v0/secrets/{secret_id}` | [Replace the secret material](https://docs.docker.com/reference/api/sandboxes/latest/operations/replaceSecret/) |
| `DELETE` | `/v0/secrets/{secret_id}` | [Delete a secret](https://docs.docker.com/reference/api/sandboxes/latest/operations/deleteSecret/) |

### Secret approved domains

| Method | Path | Summary |
|--------|------|---------|
| `GET` | `/v0/secrets/{secret_id}/approved-domains` | [Get the approved domains of a secret](https://docs.docker.com/reference/api/sandboxes/latest/operations/getSecretApprovedDomains/) |
| `PUT` | `/v0/secrets/{secret_id}/approved-domains` | [Replace the approved domains of a secret](https://docs.docker.com/reference/api/sandboxes/latest/operations/replaceSecretApprovedDomains/) |

### Volumes

| Method | Path | Summary |
|--------|------|---------|
| `GET` | `/v0/volumes` | [List volumes](https://docs.docker.com/reference/api/sandboxes/latest/operations/listVolumes/) |
| `POST` | `/v0/volumes` | [Create a volume](https://docs.docker.com/reference/api/sandboxes/latest/operations/createVolume/) |
| `GET` | `/v0/volumes/{volume_id}` | [Get a volume](https://docs.docker.com/reference/api/sandboxes/latest/operations/getVolume/) |
| `DELETE` | `/v0/volumes/{volume_id}` | [Delete a volume](https://docs.docker.com/reference/api/sandboxes/latest/operations/deleteVolume/) |
| `PATCH` | `/v0/volumes/{volume_id}` | [Update a volume](https://docs.docker.com/reference/api/sandboxes/latest/operations/updateVolume/) |
