---
untranslated: true
title: Get started with the Sandboxes SDK
description: Run your first command in a local sandbox using the Go or TypeScript SDK.
---

# Get started with the Sandboxes SDK

Print `hello world` from a local sandbox, then delete the sandbox.

Help me run my first command in a local Docker sandbox using the
Docker Sandboxes SDK. Ask me to choose Go or TypeScript.

Check for sbx v0.56.0 or later and the runtime for my language.
Use the local setup guide to help me install or sign in if needed. Ask before changing daemon settings
or restarting it.


Check whether this project uses the SDK for my language.
Ask before changing my project's dependencies. Follow these installation steps.


Create a disposable local sandbox. Run echo "hello world" and print the
output. Follow this example.


Show me the output and exit status, then delete the sandbox you created.
Use the local daemon for the entire test.

## Run a command locally

[Set up the local daemon](/sandboxes-api/connect#local) with `sbx` v0.56.0 or later.
The daemon uses your Docker sign-in.

<Tabs :tabs="[{label:'Go',value:'Go'},{label:'TypeScript',value:'TypeScript'}]" group-id="sandboxes-sdk">

<TabItem value="Go">

In an empty directory, run `go mod init hello-sandbox` and [install the Go SDK](/sandboxes-api/sdk/#install-the-sdk).
Save the following program as `main.go`.

```go
package main

import (
    "context"
    "fmt"

    sandbox "github.com/docker/sandbox-sdk/go"
)

func main() {
    ctx := context.Background()

    box, err := sandbox.CreateSandbox(ctx)
    if err != nil {
        panic(err)
    }
    defer box.Delete(ctx)

    output, err := box.Command("echo", "hello world").CombinedOutput(ctx)
    if err != nil {
        panic(err)
    }
    fmt.Print(string(output))
}
```

Run `go run .` in the same directory. The program prints `hello world` and
deletes the sandbox when `main` exits.

</TabItem>

<TabItem value="TypeScript">

In an empty directory, create an ES module project. Install the SDK and
`tsx` to run TypeScript.

```console
$ npm init -y
$ npm pkg set type=module
$ npm install @docker/sandbox-sdk
$ npm install --save-dev tsx
```

Save the following program as `main.ts`.

```typescript
import { Client } from "@docker/sandbox-sdk";

const client = Client.local();

await using sandbox = await client.sandboxes.create();

const { stdout } = await sandbox.execFile("echo", ["hello world"]);
process.stdout.write(stdout);
```

Run `npx tsx main.ts`. The program prints `hello world`. With `await using`,
the SDK deletes the sandbox when `sandbox` goes out of scope, even if
the command throws an error.

If your toolchain doesn't support `await using`, declare the sandbox with
`const` and call `await sandbox.delete()` in a `finally` block.

</TabItem>

</Tabs>

## Connect to Cloud

To run the example in Cloud from your host, [create a Cloud client](/sandboxes-api/authentication#sdk).

<Tabs :tabs="[{label:'Go',value:'Go'},{label:'TypeScript',value:'TypeScript'}]" group-id="sandboxes-sdk">

<TabItem value="Go">

Call `sandbox.SetDefaultClient(client)` before `sandbox.CreateSandbox`.

If you're developing inside a sandbox, try the
[Go example in the Sandboxes API kit](/sandboxes-api/authentication#access-the-cloud-api-from-a-sandbox).
It uses your host's Docker sign-in.

</TabItem>

<TabItem value="TypeScript">

Replace `const client = Client.local();` with the Cloud client declaration.
Keep the same sandbox creation, command, and cleanup code.

</TabItem>

</Tabs>

Next, learn how to [collect background output](/sandboxes-api/sdk/processes#start-a-job-and-collect-its-output)
or [mount a volume to keep files between runs](/sandboxes-api/sdk/volumes).
