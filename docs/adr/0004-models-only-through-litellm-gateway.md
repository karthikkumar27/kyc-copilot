# 0004. Models are reached only through the LiteLLM gateway

Date: 2026-10-10 (release 0.1.0, per FSD/TSD v0.1); local chat models changed 2026-10-24 (`03d39a2`)

## Status

Accepted

## Context

Model providers, model IDs and keys change often, and the system runs locally and on GCP with
different providers. Provider keys must not be known to the application (NFR-SEC-04).

## Decision

The application calls an OpenAI-compatible gateway (`AsyncOpenAI`, `app/llm.py:14`) using only
aliases: `chat-default`, `chat-fallback` and `embed-default`. Providers, keys, retries and the
fallback live in `config/litellm/local.yaml` and `config/litellm/gcp.yaml` (`num_retries: 2`,
fallback `chat-default` to `chat-fallback`). Locally, `chat-default` is
`gemini/gemini-3.8-flash` with `anthropic/claude-haiku-5-5` as fallback
(`config/litellm/local.yaml:6`, `config/litellm/local.yaml:10`); on GCP, Vertex AI models.

## Alternatives rejected

- Calling provider SDKs or hard-coding model IDs in application code: prohibited (INV-17,
  guardrails §4 item 7).
- Keeping `gemini-2.5-flash` locally: closed to new users (comment at
  `config/litellm/local.yaml:6`).

## Consequences

- Swapping a model is a configuration change, but still needs the golden-set check (guardrails
  §13.2) and verification of model IDs against provider documentation.
- Retries are layered: the SDK client (2) and the gateway (2) plus fallback multiply attempts and
  latency (T9).
- Provider data-retention and training settings are undocumented (OD-11).
- `config/litellm/gcp.yaml` still uses `vertex_ai/gemini-2.5-flash`, not re-verified.

## Evidence

- Requirements: NFR-REL-01, NFR-SEC-04; invariant INV-17.
- Tests: none for routing or fallback. A manual fallback check (pointing `chat-default` at a
  dead address) was reported in an earlier working session, but no PR, commit or run log records
  it; treat the fallback as unverified until it is re-run and recorded.
- Detail: [TSD §9](../TSD.md#9-llm-gateway).
