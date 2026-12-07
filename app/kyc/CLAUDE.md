# KYC disclosure policy

[provider.py](provider.py) looks up the record for the caller's tenant. Keep disclosure decisions in the pure `build_account_context()` function in [policy.py](policy.py). It returns model-visible account context and a separate agent-only notice.

- Copy only present fields listed in `SAFE_FIELDS` into the base context (FR-KYC-02).
- For `REJECTED` or `UNDER_REVIEW` with a reason in `CUSTOMER_DISCLOSABLE`, the policy explicitly adds the approved `reason_code` and its mapped `reason_explanation` (FR-KYC-03).
- For either status with any other nonempty reason, withhold the code, set the visible status to `UNDER_REVIEW`, add the `SCR-REVIEW-01` disclosure rule and return the fixed agent notice (FR-KYC-04). The [answer pipeline](../rag/answer.py) keeps the notice out of the prompt, forces escalation and applies `guard_restricted_output()` before audit and response (BR-09).

Changes to the disclosure list, approved explanations or guarded terms require an approved FSD change. The [policy tests](../../tests/test_kyc_policy.py) exercise the rules. In the [answer tests](../../tests/test_answer.py), `test_gateway_payload_never_contains_the_internal_reason` inspects the actual messages passed to the mocked chat gateway.
