# ADR 0008 — Serve the Python backend with FastAPI and Uvicorn

**Status:** Accepted direction, 2026-12-28.

**Context.** The same backend handles long-lived device sessions, administrative requests and provider coordination.

**Decision.** Implement the shared conversation interfaces and backend in Python. Use FastAPI for HTTP and WebSocket endpoints and Uvicorn as the ASGI server. Keep protocol handling at the boundary and isolate provider SDKs in adapters.

**Alternatives.** Flask would need additional WebSocket integration. A lower-level ASGI framework would leave more HTTP validation and documentation to the application.

**Consequences.** An async handler can still block the event loop during local inference. Isolate blocking work and measure contention. This choice leaves the deployment-unit proposal in [ADR 0004](0004-modular-monolith.md) open.

**Validation.** With fake providers, delay one turn and verify that another client and an authorized administration request still make progress. Check cancellation and cross-household isolation. RNF-07, RNF-09, RNF-15 and RA-01–03.
