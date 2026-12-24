# ADR 0002 — Hybrid Inference Routing

**Status:** Accepted direction, 2026-12-23.

**Context:** A single-device policy should use local/low-cost AI for routine work and stronger models for complex needs while retaining control over cost and privacy.

**Decision:** Support configurable, per-device routing among deterministic functions, local/self-hosted models and authorized commercial models. Begin with deterministic rules and eligible-provider selection; evolve semantic routing and cascades only after evaluation. Prioritize privacy and capability limits before cost/latency/quality trade-offs.

**Alternatives:** Fixed provider per device (simple but less flexible); model-only router relying on self-confidence (insufficiently reliable).

**Consequences:** Application owns context, permissions, usage attribution and retry/idempotency. Never silently export local-only content, escalate beyond budget, or duplicate committed tools.

**Validation:** RA-04–11; AT-12.
