---
untranslated: true
title: Reach a service inside a sandbox
description: Publish a TCP port to reach a service inside a sandbox.
---

# Reach a service inside a sandbox

Publish a port when you need to reach a service running inside a sandbox.
A published port can make the service reachable outside the sandbox, so
configure access controls on the service. For an interactive command, you
can [attach to a terminal](/sandboxes-api/sdk/processes#attach-to-a-terminal) instead.

## Publish a TCP port

Start your service and have it listen on the sandbox's network interface.
With a [local or Cloud client](/sandboxes-api/connect), publish the port and read
the URL or bindings returned by the SDK.

<Tabs :tabs="[{label:'Go',value:'Go'},{label:'TypeScript',value:'TypeScript'}]" group-id="sandboxes-sdk">

<TabItem value="Go">

```go
port, err := box.CreatePort(ctx, 8080)
if err != nil {
    return err
}
defer box.DeletePort(ctx, 8080)

fmt.Println(port.URL, port.Bindings)
```

Connect to the service before the function returns. The deferred
`DeletePort` call unpublishes the port when the function exits. To look up
a published port by number, call `box.Port(ctx, 8080)`. To list all published
ports, iterate over `box.Ports(ctx, sandbox.ListPortsOptions{})`.

</TabItem>

<TabItem value="TypeScript">

```typescript
const port = await sandbox.createPort(8080);

try {
  console.log(port.url, port.bindings);
  // Connect to the service here.
} finally {
  await port.delete();
}
```

`port.delete()` unpublishes the port and leaves the service running.
Use `await sandbox.port(8080)` to look up a published port or iterate over
`sandbox.ports()` to list all published ports.

</TabItem>

</Tabs>

The HTTP reference covers
[endpoint tokens](https://docs.docker.com/reference/api/sandboxes/latest/operations/createEndpointToken/)
and [SSH certificates](https://docs.docker.com/reference/api/sandboxes/latest/operations/createSshCertificate/).
