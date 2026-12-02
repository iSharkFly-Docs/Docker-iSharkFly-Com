---
title: Docker Agentic Platform
description: Run agents and tools in isolated cloud sandboxes with Docker Agentic Platform.
---

# Docker Agentic Platform

> [!NOTE]
> Docker Agentic Platform is experimental. Features and behavior may change.

Docker Agentic Platform lets you run agents and tools in isolated cloud
sandboxes. Your agent keeps working when you close the Console, disconnect
your computer, or put it to sleep.

The `sbx` CLI supports both
[local sandboxes](/ai/sandboxes/get-started) and
[cloud sandboxes](/ai/sandboxes/cloud/). These pages describe
the web Console experience. The Console and CLI use different secret names;
see [Cloud credentials](/ai/sandboxes/cloud/credentials).

In the Console, choose a [kit](/agentic-platform/kits) and configure
the sandbox's credentials, network access, tools, and compute size. Once it
starts, use its terminal to work with the agent. You can return to running or
paused sandboxes from **Sandboxes**.

You can reuse these settings across sandboxes:

- [MCP](/agentic-platform/mcp) connects external tools.
- [Secrets](/agentic-platform/secrets) provide credentials
  without placing their values inside a sandbox.
- [Network policies](/agentic-platform/policies) control
  which hosts and services a sandbox can reach.

To begin, [activate your subscription](/agentic-platform/signup#activate-cloud-access), then
[start a sandbox](/agentic-platform/get-started). You pay for compute by the second while your
sandbox runs. See [Signup and billing](/agentic-platform/signup) for account and payment
information.

## Explore the docs

- [Sign up](/agentic-platform/signup): Activate cloud access and review billing.
- [Get started](/agentic-platform/get-started): Start your first sandbox.
- [Kits](/agentic-platform/kits): Find a kit or run your own public kit.
- [Sandboxes](/agentic-platform/sandboxes): Access, pause, resume, and delete your sandboxes.
- [Guides](/agentic-platform/guides/): Share an app, develop remotely, or continue local work in the cloud.
- [Schedules](/agentic-platform/schedules): Run recurring tasks in a fresh sandbox.
- [MCP](/agentic-platform/mcp): Connect predefined or custom MCP servers.
- [Secrets](/agentic-platform/secrets): Manage model provider and service credentials.
- [Policies](/agentic-platform/policies): Control outbound network access from sandboxes.
- [FAQ](/agentic-platform/faq): Find answers about access, billing, and supported features.
