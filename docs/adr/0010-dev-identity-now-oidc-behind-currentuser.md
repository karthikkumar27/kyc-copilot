# 0010. Dev identity now; OIDC later behind the same CurrentUser contract

Date: 2026-10-10 (release 0.1.0, per FSD/TSD v0.1)

## Status

Accepted, partly implemented: OIDC (FR-AUTH-03) is not built, so a production deployment cannot
serve requests (OD-13).

## Context

The system needs role-based access from day one, but an identity provider was not part of the
first release. Tenant, role and user must come from the server, never from the request body
(BR-06).

## Decision

- Endpoints depend on `get_current_user` (`app/security.py:24`), which returns a `CurrentUser`
  (`app/security.py:18`). In `AUTH_MODE=dev` it reads `X-User-Id` and `X-User-Role`; the tenant
  is always `DEFAULT_TENANT`. Any other mode returns `501` (`app/security.py:29-30`).
- `_guard_production` (`app/config.py:67`) refuses `dev` mode when `ENVIRONMENT=production`.
- OIDC will replace only the inside of `get_current_user`, with no endpoint changes (TSD §6.2).
  On GCP, Cloud Run IAM is the outer boundary until then.

## Alternatives rejected

- Enabling dev auth in production to get it running: prohibited (OD-13; guardrails §12.1).

## Consequences

- Locally and in staging, any caller can claim any role, including `admin`; staging is untrusted
  for real data (OD-14).
- Role checks have no API test per role and endpoint yet (INV-03, INV-04 evidence gaps).
- Roadmap Step 8 (Keycloak OIDC) builds the missing part.

## Evidence

- Requirements: FR-AUTH-01..03, BR-06; invariants INV-01, INV-14.
- Tests: none for the dependency or the production guard yet.
- Detail: [TSD §6.2](../TSD.md#62-security-appsecuritypy), [TSD §11](../TSD.md#11-security-architecture).
