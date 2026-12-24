# ADR 0001 — Replaceable AI Components and Engines

**Status:** Accepted direction, 2026-12-23.

**Context:** The owner wants to start with local/open-weight models and a modular STT → LLM → TTS pipeline, and later improve the experience by enabling a native voice service without redesigning the assistant.

**Decision:** Use provider-neutral, streaming-capable conversation engine contracts, with replaceable component ports inside the cascade. Isolate provider SDKs behind adapters; the app owns tools, memory, identity and business rules. Configure supported engines per device. Implement adapters incrementally, not all up front.

**Alternatives:** Bind to a single commercial voice vendor (simpler initially, lock-in); design only a text pipeline (blocks richer voice interactions).

**Consequences:** Requires capability negotiation and conformance tests. Session-level acoustic state may not transfer; preserve normalized context and prefer engine stability during active sessions. Provider setup and cost require owner approval.

**Validation:** RA-01–03, RA-05, RA-09, RA-13; AT-11.
