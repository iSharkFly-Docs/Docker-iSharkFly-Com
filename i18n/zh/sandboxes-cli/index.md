---
untranslated: true
title: Sandboxes CLI
description: Create and manage local and cloud sandboxes with the standalone sbx
  CLI. Docker Desktop isn't required.
---

# Sandboxes CLI

Use `sbx` to launch a coding agent on your computer or in a cloud sandbox.
The CLI and local sandbox compute are free to use, including for commercial
work. For cloud compute, [choose sbx flex or sbx +](/sandboxes-web/signup#choose-a-plan).

For organizations with a governance subscription, administrators can
[manage network, filesystem, and MCP policies](/ai-governance/organization/)
for local sandboxes across developers' machines.

## Get started

[Install the CLI](/sandboxes-cli/install) and sign in. To launch a coding agent,
[choose a model source](/sandboxes-cli/start).

| Environment | Use it for | Start here |
| --- | --- | --- |
| Local sandboxes | Work with files and supported hardware on your machine | [Explore a local sandbox](/sandboxes-cli/get-started) |
| Cloud sandboxes | Run on Docker-managed compute without local virtualization | [Get started in the cloud](/sandboxes-cli/cloud/#get-started) |

The two environments have separate credentials, network policies, and lifecycle
controls. See [Compare local and cloud sandboxes](/sandboxes/local-and-cloud)
before adapting a workflow.

To create and manage local and cloud sandboxes from your application, see
[Sandboxes API and SDK](/sandboxes-api/).

## Explore the docs

For cloud-specific commands and settings, see [Cloud sandboxes](/sandboxes-cli/cloud/).

- [Agents](/sandboxes-cli/agents/): Choose an agent and configure it for local sandboxes.
- [Workflows](/sandboxes-cli/workflows/): Use Git, local development tools, authentication, and automation in sandboxes.
- [Configuration](/sandboxes-cli/configuration/): Manage credentials, project environments, GPU passthrough, and upstream proxies.
- [Integrations](/sandboxes-cli/integrations/): Connect editors and applications to a sandbox over SSH.
- [MCP tools](/sandboxes-cli/mcp-gateway): Select MCP servers at launch or attach one to a running sandbox.
- [Kits](/sandboxes-cli/use-kits): Run a workload kit and add mixins with the CLI.
- [Architecture](/sandboxes/architecture): Understand microVM isolation, workspace mounting, and networking.
- [Security](/sandboxes/security/): Review isolation, credential handling, and network policies.
- [CLI reference](/reference/cli/sbx/): Find commands and options for the `sbx` CLI.
- [Troubleshooting](/sandboxes-cli/troubleshooting): Diagnose common issues and find fixes.
- [FAQ](/sandboxes-cli/faq): Find answers about network requirements, telemetry, and local sandbox settings.

## Feedback

To report a bug or request a feature, open an issue at
[github.com/docker/sbx-releases/issues](https://github.com/docker/sbx-releases/issues).
