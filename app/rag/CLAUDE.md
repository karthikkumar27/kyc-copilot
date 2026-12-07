# RAG pipeline

- **Ingest (INV-07, INV-20).** In [ingest.py](ingest.py), redact each decoded or OCR-extracted page before chunking or embedding. Store redacted chunks with the document's tenant and allowed roles. Replace the old chunks in one transaction.
- **Retrieve (INV-02, INV-07).** In [answer.py](answer.py), redact the question first. Use the redacted text for embedding, keyword search, chat and audit. In [retrieve.py](retrieve.py), both the vector and full-text branches apply tenant equality and readable-role overlap before ordering and limiting their candidates. Fuse only those ranked candidates.
- **Abstain (INV-11).** After retrieval, if there are no chunks and account context is `None`, return the fixed no-context answer with empty citations and both escalation and insufficient-context flags set. Skip chat and still audit the request. Account context alone can support an answer.
- **Validate (INV-09, INV-10).** [prompting.py](prompting.py) escapes untrusted inputs and parses the JSON response. Unreadable or non-object output takes the fixed escalation path. Validate citation indices against the retrieved list (1-based), then deduplicate and resolve them against that same list. Claim support and agreement with inline markers remain open (OD-04).

The [redaction](../../tests/test_pii_regex.py) and [chunking](../../tests/test_chunking.py) tests cover the individual stages. The [prompt tests](../../tests/test_prompting.py) cover escaping and citation parsing. The [answer tests](../../tests/test_answer.py) inspect restricted-case orchestration with mocked retrieval. Ordering, the no-context chat bypass and real Postgres retrieval isolation have evidence gaps recorded in [guardrails §3](../../docs/rag-guardrails.md#3-non-negotiable-invariants).

For changes to these stages, run the [golden-set evaluation](../../eval/README.md) and report per-case results. Cases g011 and g012 exercise role visibility through the API.
