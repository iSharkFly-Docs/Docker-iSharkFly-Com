---
untranslated: true
title: MCP tools
description: Give a sandboxed agent access to tools from external services
  through the Model Context Protocol.
---

# MCP tools

A Model Context Protocol (MCP) server provides tools that an agent can call
from a sandbox. The sandbox's MCP gateway sends each tool call to the server
and returns the result to the agent.

## How an agent gets access to a server

Attaching a server to a sandbox gives the agent access to the server's tools.
If the service requires sign-in, authorize the connection with an account
that can access the data the agent needs.

### Local sandboxes

The local gateway starts in dynamic mode by default. The sandbox starts
without any servers attached. As the agent needs tools, it can discover and
attach servers you've registered on your machine. If a registered HTTP
server expects an API key in a request header, [save a header secret for
that server](/sandboxes-cli/mcp-gateway#manage-header-secrets).

To choose the servers yourself, use static mode. The gateway loads your
selection at launch and the agent can't discover other servers. See
[Choose an MCP mode with the CLI](/sandboxes-cli/mcp-gateway#choose-an-mcp-mode).

### Cloud sandboxes

A cloud sandbox starts without a gateway by default. To give the agent MCP
tools, choose servers at launch. In the
[web console](/sandboxes-web/mcp#select-tools-for-a-sandbox),
you can select a predefined server or connect a custom URL. With the
[CLI](/sandboxes-cli/mcp-gateway#quick-start), select a remote
server from the Docker MCP Catalog.

## Tool access and network access

An agent can read a ticket by calling an issue tracker's MCP tool through
the gateway. If the agent runs a command that contacts the tracker directly, the
sandbox's [outbound network policy](/sandboxes/network-access) determines whether
that direct connection is allowed.

For local sandboxes managed by an organization, administrators can also
[set MCP access policies](/ai-governance/organization/policies/mcp)
to control which servers developers can register and which tools agents
can call through the gateway.
