# ADR 0007 — Separate persistent voice connections from administration

**Status:** Accepted direction, 2026-12-28.

**Context.** The backend must deliver connected alerts while the user is idle. Voice turns require bidirectional audio and control messages.

**Decision.** Maintain an authenticated WebSocket over TLS (WSS) per connected client for audio, conversation events, device telemetry, alarms and reminders. Keep connection, conversation and turn lifetimes independent. Use REST over HTTPS for the administrative panel.

**Alternatives.** Opening a socket on activation leaves no idle delivery path. HTTP plus SSE adds a second mechanism for events. WebRTC offers media-specific recovery at higher integration cost.

**Consequences.** Idle connections carry no ambient audio. Detect lost connections, reconnect with backoff and authenticate again. Deduplicate alert occurrences and acknowledge playback separately from transport receipt. Bound audio buffers and discard late responses after cancellation. Framing and codecs remain open under OD-07.

**Validation.** Keep the socket open after a turn, deliver an idle reminder, then drop the link around acknowledgement and check for duplicate playback. Reject revoked credentials. RF-11–14, RNF-04, RNF-06, AT-05 and AT-06.
