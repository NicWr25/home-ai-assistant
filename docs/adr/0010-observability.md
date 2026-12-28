# ADR 0010 — Correlate operational metrics, logs and AI traces

**Status:** Accepted direction, 2026-12-28.

**Context.** We need historical device health with the dashboard closed and a way to diagnose slow or incorrect turns without recording household conversations.

**Decision.** Instrument with OpenTelemetry and its GenAI semantic conventions. Use Prometheus for metrics, Grafana for live and historical dashboards, Python logging with Loki for operational logs, and Arize Phoenix for AI traces and evaluation.

**Alternatives.** Custom database tables and dashboard charts would require maintaining aggregation and retention logic. Direct OpenInference instrumentation is an option if the selected Phoenix version cannot interpret required GenAI fields.

**Consequences.** Collect telemetry independently of dashboard sessions. Keep metric labels bounded. Correlate logs and spans using opaque trace IDs. Exclude raw audio, prompts, responses, tool payloads, credentials and private identifiers by default. Treat missing telemetry as unknown. Collector, log forwarding, retention, alert delivery and dashboard SSE remain open.

**Validation.** Use synthetic turns to compare stage latency and model usage with Phoenix traces. Check redaction across all destinations, historical graphs after a disconnect and continued conversation during telemetry outages. RNF-11, RNF-13, RA-10 and RF-24.
