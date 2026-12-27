---
title: Security FAQs
description: Frequently asked questions about Docker single sign-on, identity
  providers, user management, SSO enforcement, and domain verification
outline:
  - 2
  - 2
---

# Security FAQs

## SSO



Docker supports Service Provider Initiated (SP-initiated) SSO flow. Users must sign in to Docker Hub or Docker Desktop to initiate the SSO authentication process.





When an organization uses SSO, multi-factor authentication is controlled at the identity provider level, not on the Docker platform.





Users with personal Docker IDs retain ownership of their repositories, images, and assets. When SSO is enforced, existing accounts with company domain emails are connected to the organization. Users signing in without existing accounts automatically have new accounts and Docker IDs created.





No specific firewall rules are required as long as `login.docker.com` is accessible. This domain is commonly accessible by default, but some organizations may need to allow it in their firewall settings if SSO setup encounters issues.





Yes, Docker supports your IdP's session timeout using a custom `dockerSessionMinutes` SAML attribute instead of the standard `SessionNotOnOrAfter` element. See [SSO attributes](/security/authentication/single-sign-on/connect#sso-attributes) for more information.





Yes. Docker supports multiple IdP configurations, and a domain can be associated with multiple IdPs.





Docker supports any SAML 2.0 identity provider, and Microsoft Entra ID (formerly Azure AD) for OpenID Connect (OIDC). In Docker Home, choose the **SAML 2.0** or **Azure AD (OIDC)** connection type. OAuth 2.0 is not a separate SSO connection type.

SCIM provisions users and is separate from sign-in. See [Provision users](/security/provisioning/).





Yes. Delete your existing IdP configuration in your Docker SSO connection, then [configure SSO using your new IdP](/security/authentication/single-sign-on/connect). If you had already turned on enforcement, turn off enforcement before updating the provider connection.





Paste these values from your IdP into Docker:

- SAML 2.0, including Microsoft Entra ID SAML: the SAML sign-in URL and the
  public X.509 certificate. Entra ID calls the sign-in URL **Login URL**.
- Microsoft Entra ID for OpenID Connect (OIDC): **Client ID**, **Client
  Secret**, and **Azure AD Domain**.

Copy the SAML **Entity ID** and **ACS URL**, or the OIDC **Redirect URI**, from
Docker and paste them into your IdP. See
[Set up single sign-on](/security/authentication/single-sign-on/connect).





Contact your identity provider to retrieve a new X.509 certificate. Update with the new certificate in [SSO configuration settings](/security/authentication/single-sign-on/manage#manage-sso-connections) from Docker Home.

- If your organization enforces SSO, username and password credentials won't work.
- If your organization doesn't enforce SSO, users can sign in with their username and password credentials.

If you need additional help, contact [Docker support](https://app.docker.com/support/contact).





If SSO is enforced, users can't access Docker Hub when your IdP is down. Users can still access Docker Hub images from the CLI using personal access tokens.

If SSO is turned on but not enforced, users can fall back to username/password authentication.





Yes, bot accounts need seats like regular users, requiring a non-aliased domain email in the IdP and using a seat in Docker Hub. You can add bot accounts to your IdP and create access tokens to replace other credentials.





Confirm that you've configured the necessary API permissions in Entra ID for your SSO connection. You need to grant administrator consent within your Entra ID tenant. See [Entra ID (formerly Azure AD) documentation](https://learn.microsoft.com/en-us/azure/active-directory/manage-apps/grant-admin-consent?pivots=portal#grant-admin-consent-in-app-registrations).



## Provisioning



Yes. Docker turns on Just-in-Time (JIT) provisioning when you configure an SSO
connection. You can turn off JIT after you configure and test SCIM. See
[Just-in-Time provisioning](/security/provisioning/just-in-time).





Yes, but Docker recommends using one provisioning source. When both are
enabled, sign-in and SCIM sync can each change a user's full name and team
memberships, so those values can move back and forth. Before you enable both,
review
[how SCIM works with JIT](/security/provisioning/scim/#choose-how-scim-works-with-jit).





If your IdP supports Provision on Demand, use it to synchronize the user
before the next scheduled SCIM synchronization. This provides immediate
provisioning without enabling JIT.





Not when JIT, SCIM, or auto-provisioning covers the user. If none of those
methods applies, for example when JIT is turned off and the user isn't
assigned to the Docker application in your IdP, an organization owner must
invite the user.





All users must authenticate using the email domain specified during SSO setup.
Users with email addresses that don't match the verified domain can sign in as
guests with username and password if SSO isn't enforced, but only if they've
been invited.





When SSO is turned on, users are prompted to authenticate through SSO the next
time they sign in to Docker Hub or Docker Desktop. The system detects their
domain email and prompts them to sign in with SSO credentials instead.

For CLI access, users must authenticate using personal access tokens.





Yes, you can convert existing users to SSO accounts. Ensure users have:

- Company domain email addresses and accounts in your IdP
- Docker Desktop version 4.4.2 or later
- Personal access tokens created to replace passwords for CLI access
- CI/CD pipelines updated to use [PATs or OATs](/security/access-tokens/) instead of passwords, or an [OIDC connection](/security/authentication/oidc-connections/) for GitHub Actions

For detailed instructions, see [Configure single sign-on](/security/authentication/single-sign-on/connect).





Not with JIT alone. JIT provisions users when they authenticate, but it
doesn't deprovision users who leave your IdP. You must
[remove those users](/accounts/organization/manage/members#remove-member-from-organization)
manually.

[SCIM](/security/provisioning/scim/) provides continuous user
and group synchronization, including automatic deprovisioning.





You can turn off JIT only while SCIM is enabled. With JIT turned off, users
must already be members, have a pending invitation, or be provisioned through
SCIM. Users who don't meet these criteria get an "Access denied" error and
need an administrator to invite them.

See [Disable JIT provisioning](/security/provisioning/just-in-time#disable).





Yes. JIT can add users when they sign in through SSO, SCIM can provision users
assigned in the IdP, and auto-provisioning can add existing Docker users whose
email addresses match a verified domain. Without an automatic provisioning
method, an organization owner must invite the user.





SCIM can manage and deprovision organization members whose email domain is
verified on the SSO connection, including users created through JIT or added
manually. When your IdP pushes a user with a matching email address, SCIM
links the existing Docker account. Members whose email domain isn't verified
on the connection stay outside SCIM. To use SCIM as the only provisioning
source, see
[Migrate JIT to SCIM](/security/provisioning/scim/migrate-scim).





All Docker accounts have public profiles associated with their namespace. If
you don't want user information (like full names) to be visible, remove those
attributes from your SSO and SCIM mappings, or use different identifiers to
replace users' full names.



## Enforcement



When SSO is enforced, [passwords are prevented from accessing the Docker CLI](/security/security-announcements#deprecation-of-password-logins-on-cli-when-sso-enforced). Each user must sign in with a [personal access token (PAT)](/security/access-tokens/personal-access-tokens). Users who already used a PAT before SSO enforcement can continue using that PAT.

For CI/CD and other automation, use an [organization access token (OAT)](/security/access-tokens/organization-access-tokens) or a PAT. For GitHub Actions, you can use an [OIDC connection](/security/authentication/oidc-connections/) instead of storing a long-lived token. See [Access tokens](/security/access-tokens/).





Before enforcing SSO, replace passwords in automation and CI/CD with an access token. Prefer an [organization access token (OAT)](/security/access-tokens/organization-access-tokens) for pipelines owned by the organization. Use a [personal access token (PAT)](/security/access-tokens/personal-access-tokens) when the job should run as a person. For GitHub Actions, you can use an [OIDC connection](/security/authentication/oidc-connections/) instead of storing a long-lived token.





Yes, you can turn on SSO without enforcement. Users can choose between Docker ID (standard email and password) or domain-verified email address (SSO) at the sign-in screen.





Guest users who aren't part of your registered domain but have been invited to your organization don't sign in through your SSO identity provider. SSO enforcement only applies to users who belong to your verified domain.





Yes, you can create a test organization with a 5-seat Business subscription. When testing, turn on SSO but don't enforce it, or all domain email users will be forced to sign in to the test environment.





These are separate features you can use independently or together:

- Enforcing SSO ensures users sign in using SSO credentials instead of their Docker ID, enabling better credential management.
- Enforcing sign-in to Docker Desktop ensures users always sign in to accounts that are members of your organization, so security settings and subscription benefits are always applied.

For more details, see [Enforce sign-in for Desktop](/desktop/enterprise/enforce-sign-in/#enforcing-sign-in-versus-enforcing-single-sign-on-sso).



## Domain



Yes, you can add sub-domains to your SSO connection. All email addresses must use domains you've added to the connection. Verify that your DNS provider supports multiple TXT records for the same domain.





You can remove the TXT record after one-time verification to add the domain. However, if your organization changes identity providers and needs to set up SSO again, you'll need to verify the domain again.





You can't verify the same domain for multiple organizations at the organization level. To verify one domain for multiple organizations, you must have a Docker Business subscription and create a company. Companies allow centralized management of organizations and domain verification at the company level.
