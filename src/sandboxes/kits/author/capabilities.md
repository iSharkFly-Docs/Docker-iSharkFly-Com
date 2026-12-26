---
title: Kit capability support
description: Check which kit capabilities Docker Sandboxes supports locally and
  in the cloud, their minimum sbx versions, and restrictions that affect kit
  authors.
---

# Kit capability support

> **Availability:** Early Access

Use this reference to check whether a kit can run on your version of Docker
Sandboxes and whether it needs a local sandbox. Follow each specification reference
for its settings and examples in the Docker Sandbox Kit Specification.

## Support by capability

Version numbers identify the first `sbx` release that supports the
capability, subject to its restrictions. Limited support means that Docker
Sandboxes applies only part of the capability. Declaration only means that
Docker Sandboxes accepts the entry without using its commands.

All capability names have the `com.docker.sandbox/` prefix. Not verified
means Docker Sandboxes support has not been confirmed for that capability.

The capability-by-capability support table is not included in this copy of
the page yet. For the list of capabilities and their specification references,
see the [Docker Sandbox Kit Specification](https://github.com/docker/sandbox-kit-spec).


## Port address families

In a `port@1` entry, `family` selects the address families used to publish
the port: `ipv4`, `ipv6`, or `dual` for both. If no kit specifies a family,
the port defaults to IPv4, even with an explicit `transport: tcp`. Use
`family: dual` when the service needs both IPv4 and IPv6 clients.

When kits declare the same port and transport, an entry without `family`
uses the family specified by another kit in the set. Kits that specify
conflicting families for that port cannot be used together.

Cloud sandboxes support IPv4 TCP ports only. They reject required `ipv6` and
`dual` entries and skip optional ones. For capability syntax and
examples, follow the specification reference for [port@1](#port1).

## Capability groups

Docker Sandboxes supports capability groups in `sbx` v0.48.0 and later.
A group is selected only when the runtime can provide every capability in it.
If a capability is unavailable, an optional group is skipped in full, including
its network rules, setup commands, generated files, and agent instructions.
An unavailable capability in a required group prevents sandbox creation.

Availability also depends on the host: Git identity requires configured
`user.name` and `user.email`, and SSH-agent access requires an available
agent with forwarding enabled. See the upstream
[capability group definition](https://github.com/docker/sandbox-kit-spec/blob/main/docs/spec/SPEC-v3.md#711-capability-groups)
for syntax and composition rules.

## Declare credentials for a service

To authenticate requests to an API, declare the service with the
`credential@1` capability and allow access to the API host with
`network-policy@1`. In this example, the proxy adds a bearer token to
requests to `api.my-service.com` at runtime.

```yaml
capabilities:
  - type: com.docker.sandbox/network-policy@1
    config:
      runtime:
        allow: [api.my-service.com]
  - type: com.docker.sandbox/credential@1
    config:
      service: my-service
      phase: runtime
      apiKey:
        name: MY_SERVICE_TOKEN
        proxyManaged: true
        inject:
          - domain: api.my-service.com
            header: Authorization
            format: "Bearer %s"
```

For API keys, specify both the HTTP header and its value format, as in this
example. `sbx` ignores `apiKey.inject[].scheme` in this capability.

For OAuth, use JSON credential files and a provider that returns the refresh
token in `refresh_token`. `sbx` doesn't support TOML credential files or a
different refresh-token field.

Credentials declared for the install phase are available during install hooks.
Add the domains that receive these credentials to the network policy's
`install.allow` list. An entry in `runtime.allow` alone doesn't grant access
during installation. If a hook reads a credential environment variable,
include that name in its `env` list.

In `sbx`, the proxy stops injecting credentials into install-only domains
before the agent launches. A domain remains available for credential injection
if any runtime credential targets it, even under a different service name.
If you declare the same service for both phases, `sbx` uses the runtime
declaration's credential settings in both phases.

Each service declares `apiKey`, `oauth`, or both. When both resolve at runtime,
the API key takes precedence and OAuth acts as the fallback. For the full list of
settings, see the [credential capability](https://github.com/docker/sandbox-kit-spec/blob/main/docs/spec/capabilities/com.docker.sandbox/credential@1.md).

When building custom templates or installing agents manually in a shell
sandbox, some agents require environment variables like `OPENAI_API_KEY` to be
set before they start. Set these to placeholder values (e.g. `proxy-managed`)
if needed. For a matching local service request, the proxy supplies the stored credential.
For a custom secret, use the placeholder configured for that secret.
