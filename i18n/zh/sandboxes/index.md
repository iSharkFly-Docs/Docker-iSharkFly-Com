---
untranslated: true
title: Docker Sandboxes
description: Run coding agents in isolated microVMs on your machine or in the
  cloud. Control which files, credentials, and network destinations your agent
  can use.
---

# Docker Sandboxes

A coding agent can edit files, install software, and run commands on your
behalf. Docker Sandboxes gives the agent a separate environment for that
work, so you can control which files and services the agent can access.

Each sandbox runs in a lightweight virtual machine (microVM) with its own
filesystem. Tools the agent installs stay inside the sandbox. When you
[share a project directory](/sandboxes/workspaces), you and the agent work on the
same files, so you can review changes in your editor as the agent makes them.

Run a sandbox on your computer or in the cloud, where the agent can keep
working while your computer is offline. Use a familiar coding agent or
[package your own](/sandboxes/kits/). You can connect your existing model
provider or use [Docker AI Models](/sandboxes/models) with inference credits from
your Docker Sandboxes plan.

[Run your first sandbox](/sandboxes/get-started)

## Explore Docker Sandboxes

- [Models and inference](/sandboxes/models): Use Docker AI Models with inference credits or connect your own model provider.
- [Local and cloud](/sandboxes/local-and-cloud): Choose where to run your agent based on the project files, hardware, and compute it needs.
- [Workspaces and files](/sandboxes/workspaces): Share a directory, give the agent a private Git clone, or keep files inside the sandbox.
- [Sandbox lifecycle](/sandboxes/lifecycle): Find out when your agent keeps working after you disconnect and which files survive sandbox removal.
- [Kits](/sandboxes/kits/): Package an agent with tools such as a browser test runner and share that setup with your team.
- [Credentials and secrets](/sandboxes/credentials/): Give an agent access to a private repository or an internal API. Learn how the sandbox supplies credentials to those services.
- [Network access](/sandboxes/network-access): Find out which services an agent can reach and why a connection might be blocked.
- [Security model](/sandboxes/security/): Explore what a local sandbox isolates and what you share with the agent.
- [Sandbox governance](/ai-governance/): Set rules for the network destinations and tools your agents can access. Explore policy and auditing for your organization.

## Choose an interface

- [CLI](/sandboxes-cli/): Launch an agent from your terminal and manage local and cloud sandboxes with sbx.
- [Web console](/sandboxes-web/): Work with an agent in your browser. Automate cloud sandbox tasks with schedules and webhook triggers.
- [API and SDK](/sandboxes-api/): Create local and cloud sandboxes and run commands from your application.
