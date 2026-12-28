# System Architecture

## Direction and status

Agreed: modular, provider-neutral platform, hybrid local/cloud AI, shared physical firmware and independently configurable devices. The modular backend is agreed. Packaging it as a single deployable application remains [proposed](adr/0004-modular-monolith.md). The optional inference service stays independent. Keep separate deployable components only where they have clear responsibilities. The prototype has an initial [host assignment](adr/0005-prototype-hosting.md). Permanent hosting still depends on measurements.

```mermaid
flowchart TD
  MAC[Swift CLI on Mac] <-->|Persistent WSS| B[Python backend on Raspberry Pi 5]
  A[ESP32 device A] <-->|Persistent WSS| B
  C[ESP32 device B] <-->|Persistent WSS| B
  W[Admin web] -->|REST over HTTPS| B
  B --> O[Conversation and policy orchestration]
  O --> E[Conversation engine ports]
  E --> P[Modular audio pipeline]
  E --> R[Native speech-to-speech adapter]
  P --> M[Model router]
  M --> L[Local or self-hosted models]
  M --> I[Initial inference service on PC]
  M --> X[Commercial model API]
  R --> Y[Realtime provider]
  O --> D[Deterministic tools and domain services]
  D --> S[(PostgreSQL)]
  D --> K[External calendar / IoT / web / music adapters]
```

## First client on the Mac

The Mac runs only the [voice client](adr/0006-voice-clients.md). For the first turn, AVAudioEngine captures audio and Vosk detects a Spanish wake phrase locally. Silero VAD reports speech activity. After activation the client streams audio to the Pi and signals the end of the turn after sustained silence. The Pi transcribes with whisper.cpp, requests a response from the PC and uses Piper to return Spanish audio for playback. The WebSocket stays connected between conversations.

## Later tool-enabled turns

For example, when the user says “Recordame llamar a las cinco”, the client streams audio to the backend. The conversation engine interprets the request. The backend resolves ambiguity, checks permissions and saves the reminder before confirming it in Spanish. At delivery time the backend sends the alert to the connected client and tracks acknowledgement. The client never needs calendar credentials or a local scheduler.

## Component boundaries

| Component | Owns | Does not own |
|---|---|---|
| Mac client | Microphone capture, playback, start and interrupt controls, session events and alert acknowledgements | Provider SDKs, tool execution, schedules or persistent assistant state |
| Firmware | Audio capture/playback, local wake and button, display, volume, mute, device identity, network and reconnection | LLM reasoning, external API secrets, global user memory |
| Backend | Authentication, conversation/session orchestration, routing policies, tool registry, validation, scheduler, profile, memory, external integrations, synchronization | Provider-specific implementation details in core domain |
| Admin web | Authorized device settings, diagnostics, provider policies, integration setup and user privacy controls | Direct provider secrets in browser, unrestricted private conversations |
| Optional inference service | Model loading, tokenization, generation, streaming, resource controls, metrics | Assistant domain rules or household tools |

## Repository layout

See the [repository structure](../README.md#repository-structure) for component directories and test placement.

Each client, the admin panel, the backend and the inference service should be movable to separate repositories without source changes. Keep build configuration and component tests local to each component and follow the [tool version policy](../README.md#tool-versions). Integrate through documented APIs and avoid importing source from sibling components.

Verify this boundary by building and testing a standalone copy of the component with its documented prerequisites. Shared CI workflows, root commands and cross-component tests may need adjustment after a split.

Suggested backend organization: domain, application (conversation, memory, scheduling, integrations, tools), ports (conversation engine, STT, LLM, TTS, repositories), adapters (providers, pipeline, realtime, persistence, integrations), infrastructure/API, composition/configuration. Adopt only modules needed by initial work; avoid empty architectural scaffolding unless useful.

## Client protocol

Use [persistent WSS and administrative HTTPS REST](adr/0007-client-transport.md). Keep the socket alive during idle periods and detect disconnections with heartbeats. Reconnect with backoff and authenticate again.

**Protocol details to validate (OD-07).** Establish a versioned provider-neutral protocol with a device-authenticated session, correlation IDs, negotiated audio format, capabilities, sequencing, bounded buffers and backpressure. Define session start, audio chunks, speech start/end, listening/processing/speaking states, playback audio, cancellation/interrupt, completed/error events and reconnect. Binary frames may carry audio; control events are structured. A first prototype may use 16 kHz mono PCM for input if supported, but negotiate format and measure bandwidth before freezing it; output may differ. Never leak model-specific payloads to firmware.

Use explicit cancellation propagation and discard late audio on interrupted turns. A reliable tool action already committed cannot be undone merely by cancelling generation; report definitive state and do not retry without an idempotency policy. Reserve cancellation in the first contract. Add user interruption and adaptive turn detection after the basic spoken exchange.

## Connected scheduling

Both MVPs depend on internet access and a reachable backend. The backend stores schedules, evaluates due times in the user's time zone and sends alerts to connected devices. Stream reminder speech at delivery time. Track delivery acknowledgements by occurrence so reconnects do not duplicate alerts. Define late delivery policy under OD-08. During disconnection, indicate the lost connection and retry. The MVP protocol needs no schedule replication or persistent reminder audio on the device.

## Future offline operation

RF-31 is deferred beyond both MVPs. Revisit the following together before enabling disconnected use.

- Evaluate [local Spanish commands](HARDWARE.md#future-offline-commands), local feedback and trusted time after power loss. Skip time-dependent actions when the clock is unreliable.
- Mirror versioned schedules with occurrence IDs, updates, cancellations and reconciliation. Persist and acknowledge a complete revision before treating an alert as available offline.
- A tone can signal an alarm. A spoken reminder needs its own content. The proposed approach is to synthesize each reminder in Spanish on the backend and transfer the audio with its schedule revision. Define the format, size limits, integrity checks, retries and handling of missing audio. Replace or delete stale audio when reminders change.
- Budget flash capacity and wear. Authenticate transfers, encrypt audio in transit and at rest, isolate device keys and erase cached content on removal or reassignment.



## Calendar integration

The planned backend will expose a provider-neutral calendar interface for reading, creating, updating and deleting events. Google Calendar is the first adapter. Keep Google-specific API types, authentication details and error mapping inside the adapter. Resolve the authorized account per profile. Adding another provider for these operations should require no changes to firmware, conversation tools or domain logic.

## Domain model (conceptual)

User (identity independent from hardware) owns UserProfile, Memory, Integration and ScheduledEvent; User can have multiple Device registrations, one assigned primary user per device initially. Device has sessions/conversations and credentials; Conversation has ordered Messages or normalized turn records. ScheduledEvent distinguishes alarm, reminder and recurrence; calendar events are provider-authoritative where applicable, not silently duplicated as personal alarms. Integration credentials are encrypted and user-scoped. Separate operational state from semantic memory. Do not commit private sample data or freeze SQL schema before the relevant domain and storage decisions.

## Technology decisions

| Area | Selected approach | Decision |
|---|---|---|
| Voice clients | Swift CLI with AVAudioEngine, Vosk and Silero VAD. ESP32-S3 uses WakeNet for activation. | [Voice boundaries](adr/0006-voice-clients.md) |
| Backend | Python, FastAPI and Uvicorn | [Backend](adr/0008-python-backend.md) |
| Business data | PostgreSQL, SQLAlchemy 2.x, Psycopg 3 and Alembic | [Persistence](adr/0009-persistence.md) |
| Observability | OpenTelemetry GenAI, Prometheus, Grafana, Python logging, Loki and Arize Phoenix | [Telemetry](adr/0010-observability.md) |
| Development and deployment | uv, pytest, Ruff, Pyright, GitHub Actions, Docker | [Tooling](adr/0011-development-and-deployment.md) |
| Firmware | C++, ESP-IDF, FreeRTOS, CMake and Ninja via `idf.py`, Unity and CTest | [Firmware builds and tests](adr/0011-development-and-deployment.md) |

The administrative UI stack remains open. React and TypeScript are candidates. Decide whether the panel needs its own event stream after evaluating Grafana.

Defer Redis, message broker, K8s, independent vector store and LangGraph unless measured requirements justify them.

## Processing locations

For each household, distinguish the device, a host on its home network, an owner-operated host outside that network and a third-party service. A PC in one home is remote for the other home. Apply the approved destination policy before sending audio, text, context, search queries or telemetry. A local-only request must stay within its explicitly permitted boundary. If the boundary is unclear, keep the data on the device.

## Hosting options (not decided)

- Evaluate the Pi backend and PC inference service under sustained load before relying on either for continuous operation. Hosting and inference placement for daily use remain open. Compare real RAM, GPU compatibility, power, thermals and concurrency.
- Home/self-hosted: shared backend on an always-on host; private secure reachability from both locations; avoid direct unauthenticated port forwarding. Assess outage/power maintenance and backups.
- Cloud: managed or VM backend plus self-hosted/cloud inference, paid only after approval.
- Hybrid: keep application/backend or selected inference local, use permitted external API for difficult requests. Distinguish location of STT, LLM, TTS and application data; local LLM alone does not imply local audio.
- A home prototype is not yet a dependable unattended deployment. Validate reliability, power, network, authentication and recovery before installing for the older user.
