---
untranslated: true
title: Secrets and workload credentials
description: Store a workload credential, bind it to a kit, and manage its lifetime.
---

# Secrets and workload credentials

Give a workload the credentials it needs by binding a secret to a service
declared by its kit. The sandbox receives the credential when it starts.
[Resolve the kits](/sandboxes-api/sdk/environments#preview-a-composition) to check which
service names they declare.

Store a secret if you need to reuse it or manage it separately from the
sandbox. Where supported, you can attach an inline secret that belongs to
the sandbox and is deleted with it.

## Store and bind a token

The GitHub CLI mixin declares a service named `github`. If you already have
a secret for that service, creating another can return `409 Conflict` even
with a different name. Reuse the existing secret ID or omit credentials
to let the SDK bind the default secret where supported.

If you need to create a secret, export your GitHub token as `GH_TOKEN` and
choose a unique secret name. This example creates the secret and passes
its ID when creating the sandbox.

<Tabs :tabs="[{label:'Go',value:'Go'},{label:'TypeScript',value:'TypeScript'}]" group-id="sandboxes-sdk">

<TabItem value="Go">

```go
secret, err := client.Secrets.Create(ctx, "github-token",
    sandbox.TokenMaterial("github", os.Getenv("GH_TOKEN")),
)
if err != nil {
    return err
}
box, err := client.Sandboxes.Create(ctx,
    sandbox.WithSpecKit("sbx/claude"),
    sandbox.WithSpecKit("sbx/github-cli"),
    sandbox.WithSpecCredential("github", secret.ID()),
)
if err != nil {
    return err
}
fmt.Println(box.ID())
```

</TabItem>

<TabItem value="TypeScript">

```typescript
import { tokenMaterial } from "@docker/sandbox-sdk";

const token = process.env.GH_TOKEN;

if (!token) {
  throw new Error("Set GH_TOKEN");
}

const secret = await client.secrets.create(
  "github-token",
  tokenMaterial("github", token),
);
console.log("Secret ID:", secret.id);

const sandbox = await client.sandboxes.create({
  kits: ["sbx/claude", "sbx/github-cli"],
  credentials: [{ service: "github", secretId: secret.id }],
});
console.log("Sandbox ID:", sandbox.id);
```

</TabItem>

</Tabs>

If sandbox creation fails, use the stored secret ID when you retry.

If you omit credentials, the SDK binds matching default secrets from your
account when the deployment supports automatic binding.

<Tabs :tabs="[{label:'Go',value:'Go'},{label:'TypeScript',value:'TypeScript'}]" group-id="sandboxes-sdk">

<TabItem value="Go">

Pass `sandbox.WithoutSpecAutomaticBinding()` to skip automatic binding.
For an inline token, use `WithSpecInlineSecret` and `InlineToken`.

</TabItem>

<TabItem value="TypeScript">

Set `automaticBinding: false` to skip automatic binding. For an inline
token, import `inlineToken` from `@docker/sandbox-sdk` and pass
`credentials: [{ service: "github", secret: inlineToken(token) }]`.

</TabItem>

</Tabs>

[Check deployment support](/sandboxes-api/sdk/operations#check-what-your-deployment-serves)
before using inline secrets.

Binding even one stored or inline secret disables automatic binding for the
entire sandbox. In the example above, the SDK binds the GitHub token only.
If another service needs a credential, bind it explicitly too.

## Approve the domains a secret can reach

Before you manage approved domains, [check that your deployment serves](/sandboxes-api/sdk/operations#check-what-your-deployment-serves)
both `secretapproveddomain.get` and `secretapproveddomain.replace`.
Support can differ between your local daemon and Cloud.

A kit declares where it sends a bound credential. The runtime checks those
domains when you create the sandbox. If a domain needs approval, Go returns
an error that matches `sandbox.ErrBindingApprovalRequired`. In TypeScript,
check `SandboxApiError.reason` for `BINDING_APPROVAL_REQUIRED`. The error
names the kit, the service, and the domains to review.

Review the domains before approving them. For example, if your kit sends a
token to `ghe.example.com`, add that domain to the secret and retry the create
request.

<Tabs :tabs="[{label:'Go',value:'Go'},{label:'TypeScript',value:'TypeScript'}]" group-id="sandboxes-sdk">

<TabItem value="Go">

```go
approved, err := client.Secrets.ApproveDomains(ctx, secret.ID(), "ghe.example.com")
if err != nil {
    return err
}
fmt.Println(approved.Domains)
```

</TabItem>

<TabItem value="TypeScript">

```typescript
const approved = await client.secrets.approveDomains(secret.id, [
  "ghe.example.com",
]);
console.log(approved.domains);
```

</TabItem>

</Tabs>

Use the exact lowercase domain or pattern the kit declares.

<Tabs :tabs="[{label:'Go',value:'Go'},{label:'TypeScript',value:'TypeScript'}]" group-id="sandboxes-sdk">

<TabItem value="Go">

Read the list with `client.Secrets.ApprovedDomains`. To remove an entry,
pass the remaining entries to `client.Secrets.ReplaceApprovedDomains`.

</TabItem>

<TabItem value="TypeScript">

Read the list with `await client.secrets.approvedDomains(secret.id)`.
To remove an entry, pass the remaining entries to
`await client.secrets.replaceApprovedDomains(secret.id, domains)`.

</TabItem>

</Tabs>

Over HTTP, use
[Get approved domains](https://docs.docker.com/reference/api/sandboxes/latest/operations/getSecretApprovedDomains/)
or [Replace approved domains](https://docs.docker.com/reference/api/sandboxes/latest/operations/replaceSecretApprovedDomains/).

## Rotate or remove the credential

Use the secret ID to read its metadata. You can't retrieve the token.

Only Cloud sandboxes support rotating a stored secret in place. To rotate
the GitHub token, set `GH_TOKEN` to the new value and use your
[Cloud client](/sandboxes-api/authentication#sdk) to get the secret handle.
Rotating the token keeps the secret's ID and name.

<Tabs :tabs="[{label:'Go',value:'Go'},{label:'TypeScript',value:'TypeScript'}]" group-id="sandboxes-sdk">

<TabItem value="Go">

```go
secret, err := client.Secrets.Get(ctx, id)
if err != nil {
    return err
}
token := os.Getenv("GH_TOKEN")
if token == "" {
    return errors.New("set GH_TOKEN before rotating the secret")
}
return secret.Replace(ctx, sandbox.TokenMaterial("github", token))
```

</TabItem>

<TabItem value="TypeScript">

```typescript
import { tokenMaterial } from "@docker/sandbox-sdk";

const token = process.env.GH_TOKEN;

if (!token) {
  throw new Error("Set GH_TOKEN");
}

const secret = await client.secrets.get(secretId);
await secret.replace(tokenMaterial("github", token));
```

</TabItem>

</Tabs>

When no workloads need the secret, call `secret.Delete(ctx)` in Go or
`await secret.delete()` in TypeScript if your
[deployment supports deletion](/sandboxes-api/cloud-vs-local#check-your-target).
