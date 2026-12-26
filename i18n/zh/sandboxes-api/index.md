---
untranslated: true
title: Docker Sandboxes SDK
description: Create local and cloud sandboxes and run commands from your
  application with the Go SDK, TypeScript SDK, or REST API.
---

# Docker Sandboxes SDK

Use the Go SDK, TypeScript SDK, or REST API to create and manage isolated
sandboxes from your application. Run agents, tools, and jobs on your machine
or in Docker Cloud Sandboxes.

<Tabs :tabs="[{label:'Go',value:'Go'},{label:'TypeScript',value:'TypeScript'}]" group-id="sandboxes-sdk">

<TabItem value="Go">

```go
package main

import (
    "context"
    "fmt"

    sandbox "github.com/docker/sandbox-sdk/go"
)

func main() {
    ctx := context.Background()

    box, _ := sandbox.CreateSandbox(ctx)
    defer box.Delete(ctx)

    out, _ := box.Command("echo", "hello world").CombinedOutput(ctx)
    fmt.Println(string(out))
}
```

</TabItem>

<TabItem value="TypeScript">

```typescript
import { Client } from "@docker/sandbox-sdk";

const client = Client.local();

await using sandbox = await client.sandboxes.create();

const { stdout } = await sandbox.execFile("echo", ["hello world"]);
process.stdout.write(stdout);
```

</TabItem>

</Tabs>

Each example starts a local sandbox, runs `echo`, and prints what the command
returns. It deletes the sandbox on exit.

- [Get started with the SDK](/sandboxes-api/sdk/get-started): Install the Go or TypeScript SDK and run your first command in a local sandbox.
- [Get started with the REST API](/sandboxes-api/http-api/get-started): Create a sandbox, run a command, and clean up with the REST API.

Report issues in the [Docker Sandboxes SDK issue tracker](https://github.com/docker/sandbox-sdk/issues).

> [!NOTE]
>
> This API is experimental. Features, interfaces, and behavior may change.
