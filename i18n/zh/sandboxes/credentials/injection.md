---
untranslated: true
title: How credential injection works
description: Understand how sandbox proxies use service and custom secrets for
  outbound requests.
---

# How credential injection works

Credential injection lets an agent authenticate to a service without
handling the API key itself. A proxy outside the sandbox checks outgoing
requests and adds the appropriate credential to each matching request.

Imagine an agent that reads issues from your company's tracker and uses
Anthropic to summarize them. The agent needs two credentials, one for
each API. The proxy uses the destination of each request to decide which
credential to supply.

**One agent, two credentials**

Follow two requests from a local sandbox to see how the proxy chooses a credential for each API.

1. **The agent requests an issue**: The agent sends a request to issues.example.com with a placeholder for the tracker token.
2. **The proxy matches the custom secret**: You saved the tracker token as a custom secret for issues.example.com. The proxy matches the host and placeholder to that secret.
3. **The tracker receives its token**: The proxy replaces the placeholder with the token and forwards the request. The tracker returns the issue to the agent.
4. **The agent asks Anthropic for a summary**: The agent sends the issue text to api.anthropic.com with the placeholder proxy-managed in the x-api-key header.
5. **The proxy checks the kit and your approval**: The kit identifies the service as anthropic. The credential binding confirms that you approved sending its key to api.anthropic.com.
6. **Anthropic receives its API key**: The proxy replaces the placeholder with the Anthropic key and forwards the request. Anthropic returns the summary.

## Service secrets

To summarize an issue, the agent calls the Anthropic API. The agent's
[kit](/sandboxes/kits/) refers to this service by the name `anthropic`.
You save your API key under that same name in the [secret store](/sandboxes/credentials/storage).
That saved credential is a service secret.

The service name tells the proxy which credential to look up. The kit
also tells the proxy where to send it. For Anthropic, the kit specifies
that requests to `api.anthropic.com` use the key in the `x-api-key` header.

When you run a custom kit in a local sandbox, you approve which domains
can receive the key. A [credential binding](/sandboxes-cli/configuration/credentials/kit-approval)
records that approval for the service.

When the agent asks Anthropic to summarize the issue, it sends a placeholder
such as `proxy-managed` in the `x-api-key` header. The proxy checks that
`api.anthropic.com` matches the kit's rules and your approval, replaces
the placeholder with the stored key, and forwards the request.

### OAuth sign-in

With managed OAuth sign-in, the local proxy keeps the tokens on the host by
default. The agent receives placeholders. When the agent calls the provider's
API, the proxy supplies the access token.

A kit author can explicitly request [OAuth passthrough](https://github.com/docker/sandbox-kit-spec/blob/main/docs/spec/capabilities/com.docker.sandbox/credential@1.md)
for a client that needs to read the provider's original token response. When
the proxy passes that response through, the client can read the tokens inside
the sandbox.

## Custom secrets

With a custom secret, you specify which hosts can receive the credential.
If the kit doesn't declare a service for the issue tracker, you can save
the tracker's token with the hostname `issues.example.com` without
changing the kit.

When the agent requests an issue from `issues.example.com`, the local
proxy replaces the custom secret's placeholder with the tracker's token.
When the agent asks `api.anthropic.com` to summarize the issue, the proxy
adds the Anthropic key and leaves the tracker's token out of the request.

## Credential injection over plaintext HTTP

In local sandboxes, the proxy injects credentials only into HTTPS requests by
default. If a service uses plaintext HTTP, you can use
[`secret.allowPlaintextHTTP`](/sandboxes-cli/configuration/settings#secretallowplaintexthttp)
to enable injection for eligible API keys, OAuth access tokens, and custom
secrets.

Plaintext HTTP sends credentials without encryption. Anyone who intercepts
the request can read the credential or modify the request in transit.
