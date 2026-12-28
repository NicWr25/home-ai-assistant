# ADR 0009 — Persist business state in PostgreSQL

**Status:** Accepted direction, 2026-12-28.

**Context.** Confirmed reminders must survive restarts and retries. Household ownership and delivery records have relational constraints.

**Decision.** Use PostgreSQL, SQLAlchemy 2.x with Psycopg 3 and versioned Alembic migrations. Separate API contracts from storage models. Introduce independent domain entities where behavior or invariants justify the mapping. Keep scheduling, authorization and idempotency in application services.

**Alternatives.** SQLite would reduce operations overhead. MySQL also supports transactional writes. PostgreSQL offers optional row-level security and JSONB. SQLAlchemy supports both ORM operations and explicit SQL, and Psycopg can serve async application code and synchronous migration tooling.

**Consequences.** Use short transactions and independent sessions for concurrent tasks. Never hold a database session for the lifetime of a WebSocket. Confirm writes only after commit. Review generated migrations for destructive changes. Row-level security remains an option. Google Calendar stays authoritative for its events.

**Validation.** Apply migrations to an empty database and a previous schema with synthetic data. Retry a write and restart the backend. Verify one durable reminder, restricted access and deduplicated delivery. RF-08–11, RF-32, RNF-07, RNF-12 and AT-03–05.
