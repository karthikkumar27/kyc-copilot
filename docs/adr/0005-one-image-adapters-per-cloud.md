# 0005. One image, several commands; cloud specifics behind adapters

Date: 2026-10-10 (release 0.1.0, per FSD/TSD v0.1)

## Status

Accepted, partly implemented: AWS and Azure adapters are placeholders that fail at startup.

## Context

The service must run locally and on more than one cloud without forking the code (NFR-PORT-01).
Storage, queue, OCR and PII redaction differ per environment.

## Decision

- One Docker image (`Dockerfile`) runs the API, the local and HTTP workers and migrations; only the
  command differs (TSD §4).
- Each infrastructure dependency is a `Protocol` with one implementation per cloud, mapped in
  `app/adapters/registry.py` and imported lazily by `resolve` (`app/adapters/registry.py:42`).
  Environment variables select the implementation; `validate_adapters`
  (`app/adapters/factory.py:33`) builds them at startup so a bad configuration fails fast.
- Unbuilt providers subclass `PlannedProvider` (`app/adapters/_placeholder.py:8`), which raises
  `NotImplementedError` when constructed.

## Alternatives rejected

- A second service or language runtime: not without an approved TSD change (guardrails §5.2).
- Cloud SDK imports in domain or RAG code: prohibited (INV-17).

## Consequences

- Adding a provider follows [the multi-cloud guide](../multicloud.md): implement the Protocol,
  replace the placeholder, add the SDK extra, contract tests, gateway config and Terraform.
- A deployment cannot start with a placeholder selected.
- No import-boundary lint enforces the rule yet (guardrails §16.1).

## Evidence

- Requirements: NFR-PORT-01, FR-OPS-05, NFR-REL-03.
- Tests: `tests/test_registry.py` (every kind registers each cloud; placeholders fail fast).
- Detail: [TSD §1.3](../TSD.md#13-architectural-principles), [TSD §6.3](../TSD.md#63-adapter-layer-appadapters).
