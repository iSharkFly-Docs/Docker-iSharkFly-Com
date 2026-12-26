---
untranslated: true
title: Set up the Sandboxes API and SDK
description: Set up the local daemon or sign in to use the Cloud API.
---

# Set up the Sandboxes API and SDK

## Local

Install [`sbx` v0.56.0 or later](/sandboxes-cli/install) and sign in with
`sbx login`. The daemon uses this sign-in for local API requests.

To transfer files or tar archives through the local API, install the
[`sbx` nightly build](https://github.com/docker/sbx-releases#nightly-releases).
The local daemon in `sbx` v0.56.0 doesn't support these operations.

To use the local API, enable the experimental runtime for the daemon.

> [!IMPORTANT]
>
> When you enable `feature.runtime-backend` and restart the daemon, every
> new local sandbox uses the experimental runtime, including sandboxes you start
> with the CLI. An `sbx` update can make those sandboxes stop working.

```bash
sbx settings set platform.allowExperimentalFeatures true
sbx settings set feature.runtime-backend true
```

If your build exposes a separate `feature.public-api` flag, also run
`sbx settings set feature.public-api true`.

Restarting the daemon can interrupt running sandboxes. Save your work, then
restart the daemon and check its status.

```bash
sbx daemon restart
sbx daemon status
```

<Tabs :tabs="[{label:'Go',value:'Go'},{label:'TypeScript',value:'TypeScript'}]" group-id="sandboxes-sdk">

<TabItem value="Go">

`sandbox.CreateSandbox` connects to the local daemon by default. To list
sandboxes or manage other resources, create a local client.

```go
client, err := sandbox.NewLocalClient()
```

To connect your Go client to a different daemon, pass that daemon's socket
path to `sandbox.WithLocalSocketPath`. Get the path from `sbx daemon status`.

</TabItem>

<TabItem value="TypeScript">

Create a client that connects to the local daemon.

```typescript
import { Client } from "@docker/sandbox-sdk";

const client = Client.local();
```

To use a different daemon, pass `Client.local({ socketPath })` the socket
path from `sbx daemon status`.

</TabItem>

</Tabs>

The [REST API quickstart](/sandboxes-api/http-api/get-started#run-a-command-locally) shows
how to send requests to the local daemon on macOS, Linux, and Windows.

### Return to regular CLI use

When you finish using the local API or SDK, Docker recommends turning off
the flag for everyday CLI use. Save your work before restarting the daemon.

```bash
sbx settings set feature.runtime-backend false
sbx daemon restart
```

## Cloud

Follow [Cloud authentication](/sandboxes-api/authentication) to set up a Cloud
client in Go or TypeScript. The same guide covers bearer tokens for HTTP requests.
See [Connect to Cloud](/sandboxes-api/sdk/get-started#connect-to-cloud) to use the client
in the quickstart.

## Check support

See [Feature availability](/sandboxes-api/cloud-vs-local) to compare local and Cloud support.
Check [deployment features](/sandboxes-api/sdk/operations#check-what-your-deployment-serves)
for the actions your target and daemon version support.
