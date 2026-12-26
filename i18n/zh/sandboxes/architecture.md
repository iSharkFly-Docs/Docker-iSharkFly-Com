---
untranslated: true
title: Local sandbox architecture
description: How the local Docker Sandboxes runtime mounts workspaces, stores
  data, and routes traffic through the host.
---

# Local sandbox architecture

A local sandbox runs in a lightweight virtual machine (microVM) on your
computer. The agent uses the VM's filesystem and Docker daemon. The local runtime mounts any project
directories you share and routes outbound TCP connections through a proxy
on the host. See the [security model](/sandboxes/security/) for what the
agent can access through those connections and mounts.

## Workspace storage

See [Workspaces and files](/sandboxes/workspaces) to choose how to share a project
with the agent.

When you start an agent from a project directory with `sbx run`, the runtime
mounts that directory into the VM. The agent and your editor work on the
same files. By default the directory has the same absolute path on both
sides, so paths in build output also work on your host. You can choose a
different sandbox path for [additional workspaces](/sandboxes-cli/usage#multiple-workspaces).

With [clone mode](/sandboxes-cli/usage#clone-mode), the runtime
mounts the host repository read-only at `/run/sandbox/source`. The agent
makes its changes in a private clone on a separate volume. That distinction
matters when you [move the sandbox](/sandboxes/local-handoff#which-files-move-with-you).

You can omit the workspace path from
`sbx create` to create a sandbox without a host workspace. The working
directory then comes from the template image's `WORKDIR`. Docker's agent
templates use `/home/agent/workspace`, which is also the fallback if the
image has no usable absolute `WORKDIR`. Files written there stay in the
sandbox across stops and restarts.

> [!WARNING]
> Avoid mounting network-attached or remote storage (network drives, SMB/NFS
> shares, or cloud-synced folders) as a workspace. The sandbox accesses
> workspaces through a filesystem passthrough, so every file read and write
> goes over the network. This adds latency and slows agent performance.

## Storage and persistence

Restarting a local sandbox reuses its VM. Installed packages, Docker images,
agent history, and files in its private workspace persist between runs. For
what happens to those files on removal, see [Sandbox lifecycle](/sandboxes/lifecycle#keep-your-files).

Each sandbox maintains its own Docker daemon state, image cache, and package
installations. Multiple sandboxes don't share images or layers. The
[shared agent skills store](/sandboxes-cli/workflows/agent-skills) is an exception:
sandboxes created for supported agents mount the same host-side store read-only
by default. Use `--skills` or
[`skills.defaultMode`](/sandboxes-cli/configuration/settings#skillsdefaultmode)
to choose another mode at
creation. Existing sandboxes retain their mounts until recreated.

Each sandbox consumes disk space for its VM image, Docker images, container
layers, and volumes, and this grows as you build images and install packages.

The runtime caches reads from directly mounted directories on your computer
to speed up operations such as `git status`. See [Troubleshoot filesystem
performance](/sandboxes-cli/troubleshooting#filesystem-operations-are-slow-in-large-repositories)
for details about Virtiofs caching.

## Networking

All outbound TCP traffic from the sandbox routes through a proxy on your host.
Agents use a forward proxy for HTTP and HTTPS; other TCP traffic is forwarded
transparently. Both paths enforce network policy, the rules that decide which
destinations a sandbox can reach. For how those rules apply to a request, see
[Outbound network access](/sandboxes/network-access). The forward proxy also handles [credential injection](/sandboxes/credentials/injection).
See [Network isolation](/sandboxes/security/isolation#network-isolation) for the traffic
each protocol supports and [Network defaults](/sandboxes/security/defaults#network-defaults)
for the rules a local sandbox starts with.

### Follow an authenticated request

Step through the following diagram to see where Docker Sandboxes checks network
policy and replaces a placeholder with the stored credential before forwarding
the request.

**Follow an authenticated request**

Use Next and Previous to follow the request at your own pace, or select a step to jump to it.

1. **The agent prepares the request**: The agent sees a sentinel value instead of the real API credential.
2. **The request leaves the microVM**: Outbound HTTP and HTTPS traffic crosses the sandbox boundary through the host network path.
3. **Network policy checks the destination**: The request continues only when an active policy permits the provider domain.
4. **The proxy retrieves the credential**: The host-side proxy resolves the matching credential without copying it into the sandbox.
5. **The proxy rewrites the header**: The proxy replaces the sentinel with the real credential after the request has left the microVM.
6. **The response returns**: The provider response returns through the host proxy to the agent. The credential remains on the host.

### Upstream proxy

If your network uses an upstream proxy for HTTP or HTTPS, the sandbox's
host-side proxy can forward requests through it. Destinations reachable
directly from your host can use the direct route.

By default, both sandbox traffic and the daemon's own traffic follow your OS
system proxy, so this usually works without any configuration. To set a proxy
explicitly — with a proxy URL, a PAC file, a SOCKS5 proxy, or separate settings
for sandbox and daemon traffic — see
[Configure an upstream proxy](/sandboxes-cli/configuration/upstream-proxy). Upstream proxy support is
experimental and subject to change.

Only HTTP and HTTPS traffic can be forwarded to an upstream proxy. Other TCP
traffic can't be redirected to a proxy.

## MCP gateway

Supported agents use one gateway endpoint to [call MCP tools](/sandboxes/mcp-tools). The
gateway runs on your host and forwards calls to the servers you register.

Registered MCP servers can be remote endpoints, or they can be local stdio
servers launched on the host. Local stdio servers don't run inside the sandbox
VM. The gateway uses Docker on the host to launch a local stdio server packaged
as an OCI image or registered with an explicit `docker` command.

If your organization sets [MCP policies](/ai-governance/organization/policies/mcp),
the gateway checks whether you can register a server and whether an agent
can call its tools, read its resources, or retrieve its prompts. These
checks also apply to the gateway's own tools.

## Comparison to alternatives

| Approach                                            | Isolation            | Docker access      | Use case           |
| --------------------------------------------------- | -------------------- | ------------------ | ------------------ |
| Sandboxes (microVMs)                                | VM (hypervisor)    | Isolated daemon    | Autonomous agents  |
| Container with socket mount                         | Partial (namespaces) | Shared host daemon | Trusted tools      |
| [Docker-in-Docker](https://hub.docker.com/_/docker) | Partial (privileged) | Nested daemon      | CI/CD pipelines    |
| Host execution                                      | None                 | Host daemon        | Manual development |

Each local sandbox runs a VM and its own Docker daemon. An agent can build
images and run containers there while your host daemon and its containers
remain separate.
