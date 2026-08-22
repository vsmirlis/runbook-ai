# Architecture and trust boundaries

```text
Operator / React console
          |
          v
FastAPI orchestration API
    |          |          |
    v          v          v
Retriever   Provider   Approval engine
    |       adapter         |
    v          |            v
Approved      LLM       Tool registry
runbooks   (optional)   (allowlisted)
                 \          /
                  v        v
                 Audit events
```

## Grounding

The included retriever tokenizes approved runbooks and ranks lexical overlap. It is intentionally transparent and dependency-light. A production adapter may add embeddings, but citations must continue to identify the approved source and excerpt used.

## Provider boundary

The public demo labels its provider `deterministic-demo`; it does not call an external model. A production provider adapter must support timeouts, output validation, redaction, cost limits, and a strict separation between generated text and tool authorization.

## Tool boundary

- Model output can only **propose** a typed action from an allowlisted registry.
- The approval engine—not the model—decides whether an actor may authorize it.
- Arguments must be validated independently of generated text.
- Every proposal, approval, denial, execution, and result is audited.
- Privileged tools are disabled in the public demonstration.

## Production requirements

1. OIDC authentication and short-lived sessions.
2. Role-based tool policy per environment and service.
3. Secret redaction before provider calls and audit persistence.
4. PostgreSQL append-only audit events with integrity controls.
5. Isolated workers, destination allowlists, and bounded execution time.
6. Retrieval evaluation and citation-quality monitoring.
7. Explicit retention, privacy, and model-provider policies.

No production infrastructure, credentials, employer material, or external LLM is connected.
