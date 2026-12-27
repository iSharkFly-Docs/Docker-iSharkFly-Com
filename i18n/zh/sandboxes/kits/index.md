---
untranslated: true
title: Kits
description: Use kits to run a coding agent with your project's tools and
  settings, and share that configuration with your team.
---

# Kits

When you choose Codex for a sandbox, Docker uses the Codex kit to set up and
start the agent. If you usually install other tools or copy in project
instructions before you start working, you can put those in a kit too and
reuse them across sandboxes.

This documentation covers v3, the current kit format. The v1 and v2
formats are deprecated and no longer maintained. If you have a v2 kit,
see [Migrate a kit from v2 to v3](/sandboxes/kits/migrate).

## Workloads and mixins

The Codex kit is a *workload kit*. A sandbox runs one workload, which
provides the base filesystem and the command to start an agent or shell.

To run browser tests with Codex, you can add the Playwright *mixin*.
The mixin installs the browser and test tools alongside Codex. You can
combine several mixins with the same workload.

The [quickstart](/sandboxes/get-started) uses a mixin for Docker AI Models.
In `sbx run --kit docker/inference codex`,
`codex` starts the agent and `docker/inference` configures its model provider.

## What kits can do

You can package your own agent in a kit or customize the environment for
an existing agent. A kit can install a language runtime, start a development
server, or include files such as your project's linter settings and agent
instructions.

If your package manager needs access to a private registry, the kit can
declare the registry host and the credential to use. You supply the
[credential as a service secret](/sandboxes/credentials/#service-secrets), and the sandbox's
[network policy](/sandboxes/network-access) determines whether
the connection is allowed. A published kit packages these declarations with
the software in a container image.

## Kit sets

To share your Codex and Playwright setup, you can publish the two kits as
a *kit set*. Your teammates can then select the set by name. The set
specifies which versions to combine and can include setup commands, agent
instructions, and network rules.

A set that includes a workload can launch a sandbox. A set of mixins adds
capabilities to a workload. In the web console, select a single published
workload or workload set. To share an agent with extra tools through the
console, [compose a kit set](/sandboxes/kits/author/kit-sets) before publishing it.

An [environment file](/sandboxes-cli/configuration/environment-files)
can select a kit or set alongside workspace paths, resources, and lifecycle
commands.

Some kits depend on tools provided by other kits. Include a kit that
supplies each required tool. For details, see
[How kits fit together](/sandboxes/kits/author/#how-kits-fit-together).

## Version compatibility

To run v3 kits with the CLI, use `sbx` v0.45 or later. Built-in names such
as `claude` and `codex` select v3 workloads and accept only v3 mixins. You
can't combine v1 or v2 kits with v3 kits.

A kit's capabilities can require a later release or a local sandbox. See
[Kit capability support](/sandboxes/kits/author/capabilities)
for details.

## Choose your next step

- [Run a kit with the CLI](/sandboxes-cli/use-kits) using a built-in name or a kit reference.
- [Launch a kit in the web console](/sandboxes-web/kits) from the catalog or a public workload reference.
- Browse [kits from verified publishers on Docker Hub](https://hub.docker.com/search?type=sbx_kit&badges=verified_publisher).
- [Author kits](/sandboxes/kits/author/) to build an agent environment,
  package a tool, or combine kits into a set to share with your team.
- Explore the [sandbox-kit-spec repository](https://github.com/docker/sandbox-kit-spec)
  for the kit specification, build frontend, and examples.

To save an environment you've configured inside a sandbox,
see [Save a sandbox as a template](/sandboxes-cli/usage#saving-a-sandbox-as-a-template).
