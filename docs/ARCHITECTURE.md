# System Architecture

## Direction and status

Agreed: modular, provider-neutral platform, hybrid local/cloud AI, shared physical firmware and independently configurable devices. The modular backend is agreed. Packaging it as a single deployable application remains [proposed](adr/0004-modular-monolith.md). The optional inference service stays independent. Keep separate deployable components only where they have clear responsibilities. No hosting or technology version is fixed.

```mermaid
flowchart TD
  MAC[Mac voice client] -->|Secure session and events| B
  A[ESP32 device A] -->|Secure session and events| B[Backend API and device gateway]
  C[ESP32 device B] -->|Secure session and events| B
  W[Admin web] -->|Authenticated admin API| B
  B --> O[Conversation and policy orchestration]
  O --> E[Conversation engine ports]
  E --> P[Modular audio pipeline]
  E --> R[Native speech-to-speech adapter]
  P --> M[Model router]
  M --> L[Local or self-hosted models]
  M --> I[Optional custom inference service]
  M --> X[Commercial model API]
  R --> Y[Realtime provider]
  O --> D[Deterministic tools and domain services]
  D --> S[(Application database)]
  D --> K[External calendar / IoT / web / music adapters]
```

## First client on the Mac

The Mac client and backend can run on the same computer during development. Use the same authenticated, streaming API intended for the ESP32-S3 from the first conversation. Keep microphones, speakers and interaction controls behind client-specific code. A terminal interface is an option. Client language, transport and permanent hosting remain open.

For example, when the user says “Recordame llamar a las cinco”, the client streams audio to the backend. The conversation engine interprets the request. The backend resolves ambiguity, checks permissions and saves the reminder before confirming it in Spanish. At delivery time the backend sends the alert to the connected client and tracks acknowledgement. The client never needs calendar credentials or a local scheduler.

## Component boundaries

| Component | Owns | Does not own |
|---|---|---|
| Mac client | Microphone capture, playback, start and interrupt controls, session events and alert acknowledgements | Provider SDKs, tool execution, schedules or persistent assistant state |
| Firmware | Audio capture/playback, local wake and button, display, volume, mute, device identity, network and reconnection | LLM reasoning, external API secrets, global user memory |
| Backend | Authentication, conversation/session orchestration, routing policies, tool registry, validation, scheduler, profile, memory, external integrations, synchronization | Provider-specific implementation details in core domain |
| Admin web | Authorized device settings, diagnostics, provider policies, integration setup and user privacy controls | Direct provider secrets in browser, unrestricted private conversations |
| Optional inference service | Model loading, tokenization, generation, streaming, resource controls, metrics | Assistant domain rules or household tools |

## Suggested repository layout (not yet created)

```text
home-ai-assistant/
  AGENTS.md
  README.md
  docs/adr/
  mac-client/
  firmware/
  backend/
  inference/
  admin-web/
  infra/
  tests/            # cross-component integration/system tests
```

Suggested backend organization: domain, application (conversation, memory, scheduling, integrations, tools), ports (conversation engine, STT, LLM, TTS, repositories), adapters (providers, pipeline, realtime, persistence, integrations), infrastructure/API, composition/configuration. Adopt only modules needed by initial work; avoid empty architectural scaffolding unless useful.

## Device protocol (proposed)

Use WSS for bidirectional session events/audio and HTTPS for provisioning, configuration, administration, health and session recovery. Validate alternatives in a spike. Establish a versioned provider-neutral protocol with a device-authenticated session, correlation IDs, negotiated audio format, capabilities, sequencing, bounded buffers and backpressure. Define session start, audio chunks, speech start/end, listening/processing/speaking states, playback audio, cancellation/interrupt, completed/error events and reconnect. Binary frames may carry audio; control events are structured. A first prototype may use 16 kHz mono PCM for input if supported, but negotiate format and measure bandwidth before freezing it; output may differ. Never leak model-specific payloads to firmware.

Use explicit cancellation propagation and discard late audio on interrupted turns. A reliable tool action already committed cannot be undone merely by cancelling generation; report definitive state and do not retry without an idempotency policy. Start with push-to-talk audio transport and evolve to local wake + VAD + streaming and natural barge-in.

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

## Firmware decisions

Use C++ with ESP-IDF and its integrated FreeRTOS. Build with CMake and Ninja through `idf.py`. Run host tests with Unity and CTest and device tests with ESP-IDF Unity. Evaluate ESP-SR or alternatives for Spanish wake detection and voice activity detection on hardware. Display library and toolchain versions remain open.

## Candidate technology stack

| Area | Initial proposal | Alternative / validation |
|---|---|---|
| Backend | Python / FastAPI | Async streaming behavior and integration tests |
| Database | PostgreSQL | SQLAlchemy + Alembic proposed; schema after domain design |
| Admin | React + TypeScript | Scope UI to necessary operations |
| Transport | WSS + HTTPS REST | Evaluate streaming, TLS, serialization, reconnection |
| Backend tests | Pytest | Fake providers and shared client contract tests |
| Infrastructure | Docker, GitHub Actions | Hardware-specific local runtimes may require native tooling |
| AI | Ollama initially; Whisper-family STT; Piper or equivalent TTS | See AI.md and INFERENCE.md |

Defer Redis, message broker, K8s, independent vector store and LangGraph unless measured requirements justify them.

## Processing locations

For each household, distinguish the device, a host on its home network, an owner-operated host outside that network and a third-party service. A PC in one home is remote for the other home. Apply the approved destination policy before sending audio, text, context, search queries or telemetry. A local-only request must stay within its explicitly permitted boundary. If the boundary is unclear, keep the data on the device.

## Hosting options (not decided)

- Use the MacBook Air for the first voice client, backend development and local inference experiments. The Raspberry Pi 5 and Linux/NVIDIA PC are candidates for continuous operation. Hosting and inference placement for daily use remain open. Compare real RAM, GPU compatibility, power, thermals and concurrency.
- Home/self-hosted: shared backend on an always-on host; private secure reachability from both locations; avoid direct unauthenticated port forwarding. Assess outage/power maintenance and backups.
- Cloud: managed or VM backend plus self-hosted/cloud inference, paid only after approval.
- Hybrid: keep application/backend or selected inference local, use permitted external API for difficult requests. Distinguish location of STT, LLM, TTS and application data; local LLM alone does not imply local audio.
- A home prototype is not yet a dependable unattended deployment. Validate reliability, power, network, authentication and recovery before installing for the older user.
