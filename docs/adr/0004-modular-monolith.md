# ADR 0004 — Modular Monolith as Starting Backend

**Status:** Proposed, 2026-12-23.

**Context:** Two initial devices with a broad feature roadmap but limited initial scale; maintainability and learning matter.

**Recommendation:** Start with one modular backend application with domain/application/adapter boundaries; independently deploy firmware, admin and optional model-serving service. Add separate infrastructure or services only for measured requirements.

**Alternatives:** Per-feature microservices (operational complexity); unstructured single app (coupling, harder substitution).

**Consequences:** Faster integrated tests and simpler deployment, with explicit module contracts. Requires discipline to avoid cross-module coupling. Validate actual streaming/concurrency and hosting constraints during Backend Core and Device Connectivity. The [backend framework decision](0008-python-backend.md) leaves this packaging proposal open.

**Validation:** Project Foundation architecture review; provider, domain and device integration tests.
