---
untranslated: true
title: Legacy Docker Sandboxes API v1
description: Legacy Docker Sandboxes HTTP API reference, version v1.
---

# Legacy Docker Sandboxes API v1

This reference is for existing integrations using connect.docker.com/sandboxes. For new integrations, see the [Sandboxes API and SDK](/sandboxes-api/).

Use this API to create sandboxes, run processes, work with files, and manage sandbox resources. Start with a kit through the SDK, or use the HTTP operations here directly.

Management requests use an Authorization bearer token. File and process requests go to the sandbox endpoint in core.endpoint.uri and require a short-lived scoped endpoint credential, not the management token. The SDK obtains that credential for you. Each operation also checks its declared permissions. Direct Unix socket access uses the operating system's socket access controls instead of HTTP authentication. Interactive WebSocket operations describe their supported credential transports separately.

The Docker Cloud API base URL is https://connect.docker.com/sandboxes. Append each /v1 path without removing the base URL's path prefix. For sandbox endpoint operations, use the sandbox endpoint as the base URL instead.

Operations list their success and error responses. A 202 response means work is still in progress; read the resource until it reaches the expected state. Errors contain a stable code, a message, and optional details. Inspect the code as well as the HTTP status.

Send the current ETag in If-Match when an operation requires it. Operations that accept Idempotency-Key use that HTTP header to identify retries: the same key and payload return the first result; a different payload fails. Keys are retained for at least 24 hours.

Lists use pageSize and pageToken. Continue with nextPageToken until it is empty. Supported filters and ordering are listed on each operation. Resource names contain immutable identifiers; displayName is a label. A 64-bit integer is returned as a JSON string; inputs accept a number or a string.

## Servers

- `https://connect.docker.com/sandboxes`: The API base URL. Append the /v1 paths while preserving this URL's path prefix.

## Operations

Full request and response details are on [docs.docker.com](/reference/api/sandboxes/legacy/).

### Files

| Method | Path | Summary |
|--------|------|---------|
| `GET` | `/v1/files` | [List lists directory entries by path ascending.](https://docs.docker.com/reference/api/sandboxes/legacy/operations/list/) |
| `DELETE` | `/v1/files` | [Remove deletes a path.](https://docs.docker.com/reference/api/sandboxes/legacy/operations/remove/) |
| `GET` | `/v1/files/content` | [ReadFile returns raw file content over HTTP; Stat exposes file metadata.](https://docs.docker.com/reference/api/sandboxes/legacy/operations/readFile/) |
| `PUT` | `/v1/files/content` | [WriteFile accepts raw content with path and mode query parameters.](https://docs.docker.com/reference/api/sandboxes/legacy/operations/writeFile/) |
| `PUT` | `/v1/files/directories` | [Mkdir creates a directory.](https://docs.docker.com/reference/api/sandboxes/legacy/operations/mkdir/) |
| `GET` | `/v1/files/download` | [Download streams file headers, bytes, and per-file errors.](https://docs.docker.com/reference/api/sandboxes/legacy/operations/download/) |
| `POST` | `/v1/files/move` | [Move renames or moves a path.](https://docs.docker.com/reference/api/sandboxes/legacy/operations/move/) |
| `GET` | `/v1/files/stat` | [Stat reads metadata for one path.](https://docs.docker.com/reference/api/sandboxes/legacy/operations/stat/) |
| `POST` | `/v1/files/upload` | [Upload streams one or more files.](https://docs.docker.com/reference/api/sandboxes/legacy/operations/upload/) |

### Credentials

| Method | Path | Summary |
|--------|------|---------|
| `POST` | `/v1/identity/exchange` | [ExchangeDockerCredential consumes an identity token once for the authenticated owner.](https://docs.docker.com/reference/api/sandboxes/legacy/operations/exchangeDockerCredential/) |

### Images

| Method | Path | Summary |
|--------|------|---------|
| `GET` | `/v1/images` | [ListImages lists images in the caller's owner scope.](https://docs.docker.com/reference/api/sandboxes/legacy/operations/listImages/) |
| `POST` | `/v1/images` | [CreateImage registers pushed OCI content or disk content derived from a snapshot or sandbox.](https://docs.docker.com/reference/api/sandboxes/legacy/operations/createImage/) |
| `GET` | `/v1/images/{image}` | [GetImage reads one image by its resource name.](https://docs.docker.com/reference/api/sandboxes/legacy/operations/getImage/) |
| `DELETE` | `/v1/images/{image}` | [DeleteImage deletes an image; deleting an already absent image succeeds.](https://docs.docker.com/reference/api/sandboxes/legacy/operations/deleteImage/) |
| `GET` | `/v1/images/{image}/pull-spec` | [GetImagePullSpec returns short-lived pull material through registry-transfer support.](https://docs.docker.com/reference/api/sandboxes/legacy/operations/getImagePullSpec/) |

### MCP gateways

| Method | Path | Summary |
|--------|------|---------|
| `GET` | `/v1/mcp-servers/{mcpServer}/authorization` | [GetMcpAuthorization reads the owner-scoped flow, including its pending URL, under mcp.write.](https://docs.docker.com/reference/api/sandboxes/legacy/operations/getMcpAuthorization/) |
| `POST` | `/v1/mcp-servers/{mcpServer}/authorization/authorize` | [AuthorizeMcpServer authorizes credentials for one named upstream.](https://docs.docker.com/reference/api/sandboxes/legacy/operations/authorizeMcpServer/) |
| `GET` | `/v1/sandboxes/{sandbox}/mcp-gateway` | [GetMcpGateway reads gateway state for the sandbox.](https://docs.docker.com/reference/api/sandboxes/legacy/operations/getMcpGateway/) |
| `POST` | `/v1/sandboxes/{sandbox}/mcp-gateway/servers` | [AddMcpGatewayServer adds one server to an existing ready gateway.](https://docs.docker.com/reference/api/sandboxes/legacy/operations/addMcpGatewayServer/) |

### Network policies

| Method | Path | Summary |
|--------|------|---------|
| `GET` | `/v1/network-policies` | [GetNetworkPolicies returns effective and exact views of the same installed generation.](https://docs.docker.com/reference/api/sandboxes/legacy/operations/getNetworkPoliciesInOwnerScope/) |
| `GET` | `/v1/policy-logs` | [ListPolicyLogEntries lists observed policy decisions.](https://docs.docker.com/reference/api/sandboxes/legacy/operations/listPolicyLogEntriesInOwnerScope/) |
| `GET` | `/v1/sandboxes/{sandbox}/network-policies` | [GetNetworkPolicies returns effective and exact views of the same installed generation.](https://docs.docker.com/reference/api/sandboxes/legacy/operations/getNetworkPolicies/) |
| `GET` | `/v1/sandboxes/{sandbox}/policy-logs` | [ListPolicyLogEntries lists observed policy decisions.](https://docs.docker.com/reference/api/sandboxes/legacy/operations/listPolicyLogEntries/) |

### Processes

| Method | Path | Summary |
|--------|------|---------|
| `GET` | `/v1/processes` | [ListProcesses lists processes in creation order.](https://docs.docker.com/reference/api/sandboxes/legacy/operations/listProcesses/) |
| `POST` | `/v1/processes` | [CreateProcess starts a durable interactive process and returns its resource name.](https://docs.docker.com/reference/api/sandboxes/legacy/operations/createProcess/) |
| `POST` | `/v1/processes/exec` | [Exec runs one command to completion.](https://docs.docker.com/reference/api/sandboxes/legacy/operations/exec/) |
| `GET` | `/v1/processes/{process}` | [GetProcess reads one process by its endpoint-scoped resource name.](https://docs.docker.com/reference/api/sandboxes/legacy/operations/getProcess/) |
| `GET` | `/v1/processes/{process}/interact` | [Interact binds the complete process name from the path to the first Attach frame.](https://docs.docker.com/reference/api/sandboxes/legacy/operations/interact/) |
| `GET` | `/v1/processes/{process}/output` | [ReadOutput returns one page of retained output after a stream_sequence, the same cursor Interact resumes from, so a REST client can read what a process printed.](https://docs.docker.com/reference/api/sandboxes/legacy/operations/readOutput/) |
| `POST` | `/v1/processes/{process}/signal` | [Signal sends one signal to an existing process.](https://docs.docker.com/reference/api/sandboxes/legacy/operations/signal/) |

### Sandboxes

| Method | Path | Summary |
|--------|------|---------|
| `GET` | `/v1/sandboxes` | [ListSandboxes lists sandboxes in the caller's owner scope.](https://docs.docker.com/reference/api/sandboxes/legacy/operations/listSandboxes/) |
| `POST` | `/v1/sandboxes` | [CreateSandbox admits a sandbox.](https://docs.docker.com/reference/api/sandboxes/legacy/operations/createSandbox/) |
| `GET` | `/v1/sandboxes/{sandbox}` | [GetSandbox reads one sandbox by its resource name.](https://docs.docker.com/reference/api/sandboxes/legacy/operations/getSandbox/) |
| `DELETE` | `/v1/sandboxes/{sandbox}` | [DeleteSandbox returns the deleting resource while work remains, or an empty message when absent.](https://docs.docker.com/reference/api/sandboxes/legacy/operations/deleteSandbox/) |
| `PATCH` | `/v1/sandboxes/{sandbox}` | [UpdateSandbox changes only the display label under the observed etag.](https://docs.docker.com/reference/api/sandboxes/legacy/operations/updateSandbox/) |
| `POST` | `/v1/sandboxes/{sandbox}/endpoint-credentials` | [CreateEndpointCredential grants short-lived access to one sandbox endpoint.](https://docs.docker.com/reference/api/sandboxes/legacy/operations/createEndpointCredential/) |
| `GET` | `/v1/sandboxes/{sandbox}/ports` | [ListPorts lists currently published ports for one sandbox.](https://docs.docker.com/reference/api/sandboxes/legacy/operations/listPorts/) |
| `POST` | `/v1/sandboxes/{sandbox}/ports` | [CreatePort makes one sandbox port reachable outside the sandbox.](https://docs.docker.com/reference/api/sandboxes/legacy/operations/createPort/) |
| `GET` | `/v1/sandboxes/{sandbox}/ports/{port}` | [GetPort reads one published port by its resource name.](https://docs.docker.com/reference/api/sandboxes/legacy/operations/getPort/) |
| `DELETE` | `/v1/sandboxes/{sandbox}/ports/{port}` | [DeletePort withdraws one published port.](https://docs.docker.com/reference/api/sandboxes/legacy/operations/deletePort/) |
| `POST` | `/v1/sandboxes/{sandbox}/renew-timeout` | [RenewSandboxTimeout sets a TTL when timeout renewal is supported.](https://docs.docker.com/reference/api/sandboxes/legacy/operations/renewSandboxTimeout/) |
| `POST` | `/v1/sandboxes/{sandbox}/ssh-certificates` | [IssueSSHCert signs a caller-held public key for sandbox SSH access.](https://docs.docker.com/reference/api/sandboxes/legacy/operations/issueSSHCert/) |
| `POST` | `/v1/sandboxes/{sandbox}/start` | [StartSandbox starts a stopped sandbox; a backend that preserved memory resumes it.](https://docs.docker.com/reference/api/sandboxes/legacy/operations/startSandbox/) |
| `POST` | `/v1/sandboxes/{sandbox}/stop` | [StopSandbox stops a running sandbox; a backend advertising memory preservation hibernates it.](https://docs.docker.com/reference/api/sandboxes/legacy/operations/stopSandbox/) |

### Snapshots

| Method | Path | Summary |
|--------|------|---------|
| `POST` | `/v1/sandboxes/{sandbox}/snapshots` | [CreateSnapshot checkpoints a running sandbox; a stopped source is rejected.](https://docs.docker.com/reference/api/sandboxes/legacy/operations/createSnapshot/) |
| `GET` | `/v1/snapshots` | [ListSnapshots lists snapshots in the caller's owner scope.](https://docs.docker.com/reference/api/sandboxes/legacy/operations/listSnapshots/) |
| `GET` | `/v1/snapshots/{snapshot}` | [GetSnapshot reads one snapshot by its resource name.](https://docs.docker.com/reference/api/sandboxes/legacy/operations/getSnapshot/) |
| `DELETE` | `/v1/snapshots/{snapshot}` | [DeleteSnapshot deletes a snapshot; deleting an already absent snapshot succeeds.](https://docs.docker.com/reference/api/sandboxes/legacy/operations/deleteSnapshot/) |
| `POST` | `/v1/snapshots/{snapshot}/restore` | [RestoreSnapshot forks a new sandbox from a snapshot.](https://docs.docker.com/reference/api/sandboxes/legacy/operations/restoreSnapshot/) |

### Secrets

| Method | Path | Summary |
|--------|------|---------|
| `GET` | `/v1/secrets` | [ListSecrets lists secret metadata in the caller's owner scope.](https://docs.docker.com/reference/api/sandboxes/legacy/operations/listSecrets/) |
| `POST` | `/v1/secrets` | [CreateSecret stores new secret material.](https://docs.docker.com/reference/api/sandboxes/legacy/operations/createSecret/) |
| `GET` | `/v1/secrets/{secret}` | [GetSecret reads one secret's metadata; material is never returned.](https://docs.docker.com/reference/api/sandboxes/legacy/operations/getSecret/) |
| `PUT` | `/v1/secrets/{secret}` | [UpdateSecret replaces secret metadata and material.](https://docs.docker.com/reference/api/sandboxes/legacy/operations/updateSecret/) |
| `DELETE` | `/v1/secrets/{secret}` | [DeleteSecret deletes a secret; deleting an already absent secret succeeds.](https://docs.docker.com/reference/api/sandboxes/legacy/operations/deleteSecret/) |

### Volumes

| Method | Path | Summary |
|--------|------|---------|
| `GET` | `/v1/volumes` | [ListVolumes lists volumes in the caller's owner scope.](https://docs.docker.com/reference/api/sandboxes/legacy/operations/listVolumes/) |
| `POST` | `/v1/volumes` | [CreateVolume creates a persistent volume.](https://docs.docker.com/reference/api/sandboxes/legacy/operations/createVolume/) |
| `GET` | `/v1/volumes/{volume}` | [GetVolume reads one volume by its resource name.](https://docs.docker.com/reference/api/sandboxes/legacy/operations/getVolume/) |
| `DELETE` | `/v1/volumes/{volume}` | [DeleteVolume deletes a volume; deleting an already absent volume succeeds.](https://docs.docker.com/reference/api/sandboxes/legacy/operations/deleteVolume/) |
