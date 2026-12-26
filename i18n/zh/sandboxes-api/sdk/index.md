---
untranslated: true
title: Docker Sandboxes SDK
description: Install the Go or TypeScript SDK and find examples for working with
  Docker Sandboxes.
---

# Docker Sandboxes SDK

Use the Go or TypeScript SDK to run commands and manage sandboxes locally
or in Docker Cloud. [Run your first command](/sandboxes-api/sdk/get-started) to try it locally.

<span id="install-the-go-sdk"></span>

## Install the SDK

<Tabs :tabs="[{label:'Go',value:'Go'},{label:'TypeScript',value:'TypeScript'}]" group-id="sandboxes-sdk">

<TabItem value="Go">

The SDK requires Go 1.27.0 or later. Run this command from your module directory.

```console
$ go get github.com/docker/sandbox-sdk/go
```

See the [Go SDK README](https://github.com/docker/sandbox-sdk/tree/main/go#readme)
and [Go example programs](https://github.com/docker/sandbox-sdk-samples).

</TabItem>

<TabItem value="TypeScript">

The [TypeScript SDK](https://www.npmjs.com/package/@docker/sandbox-sdk)
requires Node.js 20 or later and uses ES modules. Run this command in your
project directory.

```console
$ npm install @docker/sandbox-sdk
```

</TabItem>

</Tabs>

## Use the examples

The [quickstart](/sandboxes-api/sdk/get-started) is a complete program. The other examples
assume you have a [local or Cloud client](/sandboxes-api/connect) named `client`.
If you have a sandbox ID, use the same client to get a handle to the sandbox.

<Tabs :tabs="[{label:'Go',value:'Go'},{label:'TypeScript',value:'TypeScript'}]" group-id="sandboxes-sdk">

<TabItem value="Go">

Import `github.com/docker/sandbox-sdk/go` as `sandbox` and pass a context
such as `context.Background()` as `ctx`.

```go
box, err := client.Sandboxes.Get(ctx, id)
if err != nil {
    return err
}
```

</TabItem>

<TabItem value="TypeScript">

```typescript
const sandbox = await client.sandboxes.get(sandboxId);
```

</TabItem>

</Tabs>

## SDK topics

- [Create, find, stop, and delete sandboxes](/sandboxes-api/sdk/lifecycle)
- [Choose kits, run an agent, and set compute resources](/sandboxes-api/sdk/environments)
- [Run commands and collect output](/sandboxes-api/sdk/processes)
- [Mount volumes and local directories](/sandboxes-api/sdk/volumes)
- [Publish a TCP port](/sandboxes-api/sdk/connectivity)
- [Manage secrets](/sandboxes-api/sdk/secrets)
- [Check deployment features and wait for operations](/sandboxes-api/sdk/operations)
- [Troubleshoot SDK errors](/sandboxes-api/troubleshooting)

For file transfers, snapshots, and scheduling, see the
[HTTP API reference](/reference/api/sandboxes/latest/).
