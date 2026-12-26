---
untranslated: true
title: Outbound network access
description: Understand which services an agent can reach from a sandbox and how
  to tell whether network policy blocked a request.
---

# Outbound network access

Sandboxes deny outbound connections unless a rule allows them. Some
destinations are already reachable in a fresh sandbox because its kits
or network policies include rules for them.

## Where the rules come from

A [kit](/sandboxes/kits/) can allow the hosts its tools need. For example, a
JavaScript development kit can allow the npm registry so the agent can
download packages. If your project also uses an internal service, you can
add a rule for that host to your sandbox or share the rule across sandboxes.

If your organization uses [AI Governance](/ai-governance/organization/),
an administrator can set the network rules for your local sandboxes.
Organization policies can apply to licensed members across the organization
or to specific teams.

## Starting policies

For local sandboxes, choose a preset in the CLI.
**Locked Down** adds no allow rules of its own. **Balanced** allows
common development services, and **Open** allows
outbound TCP connections to any destination. You can add your own rules to
any [local preset](/ai-governance/local/#start-from-a-preset).

For cloud sandboxes, policies can apply across your account or to one
sandbox. The web console includes **Open** by default. You can [select
policies in the console](/sandboxes-web/policies#select-policies-for-a-sandbox)
or [manage cloud rules with the CLI](/sandboxes-cli/cloud/network-policy).

## How rules combine

An allow rule can grant access to a host the kit didn't include. An explicit
deny blocks a matching connection even if another rule allows it.

If an organization network policy applies to you, only the organization's
rules can grant access. Choosing **Open** on your machine or adding a host
to your kit can't expand what the organization permits. Local and kit deny
rules can still restrict access. To find out whether your organization
manages your local sandboxes, [check your governance status](/ai-governance/local/inspect#check-organization-governance-status).

## Why a connection is blocked

Start with the host and port the tool actually contacted. A package registry
at `packages.example.com` might serve its downloads from
`downloads.example.com`. A rule that allows only the registry hostname
leaves the download host blocked unless another rule allows it.

For a local sandbox, the [network log](/sandboxes-cli/usage#check-a-sandbox-connection)
shows whether the connection was allowed or blocked. If the connection was
allowed but the registry refused the download, check the
[credential](/sandboxes/credentials/) the agent uses to read private packages.
