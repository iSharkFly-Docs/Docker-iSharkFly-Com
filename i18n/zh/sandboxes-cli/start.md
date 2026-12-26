---
untranslated: true
title: Launch a coding agent with the CLI
description: Launch a local or cloud sandbox and choose how your agent accesses models.
---

# Launch a coding agent with the CLI

[Install the CLI](/sandboxes-cli/install) and sign in with `sbx login`. To run a cloud
sandbox, use a Docker account with a [cloud sandbox subscription](/sandboxes-cli/cloud/#prerequisites).
To run a shell, see [Shell sandboxes](/sandboxes-cli/agents/shell).

## Choose a model source

These examples use Claude Code. Choose an unused sandbox name so the CLI
creates a sandbox with the settings you select.

For local runs, open a directory you're comfortable sharing. The agent
can read, edit, and delete files in that [workspace](/sandboxes/workspaces).
If prompted for a network policy, choose [Balanced](/sandboxes/network-access#starting-policies)
to permit common development services.

The cloud examples use [pay-as-you-go compute](/sandboxes-cli/cloud/usage#choose-resources-and-platform)
on either plan. To use Docker AI Models with the sandbox included in sbx +,
[launch from the web console](/sandboxes/get-started#use-your-included-sandbox).

### Use Docker inference

Sign in with the Docker account that has your
[prepaid inference balance](/subscription-billing/plans/docker-sandboxes#check-your-balance-and-bill) and add
`docker/inference` when you create the sandbox. The kit
configures the agent and selects a model.

#### Local sandbox

```console
$ sbx run --name my-sandbox --kit docker/inference claude
```

#### Cloud sandbox

```console
$ sbx --cloud run --name first-cloud --kit docker/inference claude
```

To start a different agent, replace `claude` in either command with
`codex`, `opencode`, or `sbx/hermes-agent`.

Use the agent's model selector to switch to another model in the Docker AI Models catalog.

### Use your own provider

To use Claude Code locally with a supported Claude subscription, start the
sandbox and enter `/login` in the agent:

```console
$ sbx run --name my-sandbox claude
```

To use an Anthropic API key, run `sbx secret set anthropic` before launching
that local sandbox. For a cloud sandbox, set the key in the cloud secret store
and launch with the same target:

```console
$ sbx --cloud secret set anthropic
$ sbx --cloud run --name first-cloud claude
```

For another agent, see its [authentication instructions](/sandboxes-cli/agents/).

## After launch

For a local sandbox, [inspect the workspace and network rules](/sandboxes-cli/get-started#see-what-the-agent-can-touch).
For a cloud sandbox, [copy in your files](/sandboxes-cli/cloud/usage#transfer-files) and
[stop the sandbox](/sandboxes-cli/cloud/usage#stop-or-remove-a-sandbox) when you're
finished. Disconnecting leaves the sandbox running and compute charges continue.
