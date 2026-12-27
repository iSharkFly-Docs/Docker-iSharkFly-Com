---
untranslated: true
title: Credentials and secrets
description: Choose credentials for the services your sandbox uses.
---

# Credentials and secrets

When your agent needs an API key or token to call a service, you can save
the credential as a secret. For example, an agent that uses
[Docker AI Models](/sandboxes/models) can run without a separate model provider
key, but it still needs a GitHub credential to open a pull request.

With [credential injection](/sandboxes/credentials/injection), a proxy outside the sandbox
adds the API key to matching requests so the agent can use the service without
reading the key. [Where you save the secret](/sandboxes/credentials/storage) determines which
sandboxes can use it.

## Service secrets

Use a service secret for [built-in services](/sandboxes-cli/configuration/credentials/#built-in-services)
such as Anthropic, OpenAI, and GitHub. Your [kit](/sandboxes/kits/) can
also define services of its own. In both cases, the authentication rules
are already in place. You supply the credential.

For example, to use Claude Code with an Anthropic API key, save the key
for the Anthropic service with the
[CLI](/sandboxes-cli/configuration/credentials/#store-a-secret)
or in the [web console](/sandboxes-web/secrets#configure-a-secret).
Some agents also support signing in to a provider with OAuth.

## Custom secrets

Use a custom secret if the service isn't built in and your kit doesn't
define it. You specify which hosts can receive the credential.

For example, if your agent needs to look up an issue in your company's
internal tracker, create a custom secret with the tracker's API token
and hostname.

[Configure a custom secret with the CLI](/sandboxes-cli/configuration/credentials/custom-secrets)
or [add one in the web console](/sandboxes-web/secrets#add-a-custom-secret).

## Credentials for images and tools

To pull a private image or kit locally, configure
[registry credentials](/sandboxes-cli/configuration/credentials/registry-access).

The local MCP gateway uses its own secrets to connect to MCP servers on
behalf of agents. See how [MCP tools](/sandboxes/mcp-tools) connect to a sandbox and how to configure
[MCP secrets](/sandboxes-cli/mcp-gateway#manage-header-secrets).
