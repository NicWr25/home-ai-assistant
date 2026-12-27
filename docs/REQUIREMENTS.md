# Requirements Baseline

IDs preserve the conversation's initial numbering. Priorities: **MVP** = required by family deployment unless explicitly marked as an open decision, **Next** = follow-on capability, **Later** = deferred. The [Mac prototype](ROADMAP.md#first-working-version-on-the-mac) exercises shared behavior first. Hardware requirements remain in scope for the physical devices. Review the proposed acceptance criteria as each area is planned.

## Functional requirements

| ID | Priority | Requirement | Acceptance criterion |
|---|---|---|---|
| RF-01 | MVP | Wake-word activation | Selected wake word triggers listening locally; false activation and missed detection measured with target speakers. |
| RF-02 | MVP | Button activation | Physical button starts an interaction without wake word. |
| RF-03 | MVP | Capture and transcribe speech | On both devices, Spanish is the only supported input language. Spoken Spanish is captured, transcribed or interpreted by a native audio engine, and understood in supported test utterances. |
| RF-04 | MVP | Spoken responses | Both devices speak exclusively in Spanish, including confirmations, alerts and errors. They play intelligible replies without clipping or blocking controls. |
| RF-05 | MVP | Multi-turn natural conversation | Follow-up refers correctly to previous turn without reactivation until timeout/end. |
| RF-06 | MVP | Interrupt playback | A spoken stop or button press cancels playback and active generation. Validate natural voice interruption separately. |
| RF-07 | MVP | Visual state feedback | The display shows device states through the expressions of an animated face. Users can distinguish idle, listening, processing, speaking, offline, muted and error without text or reliance on color alone. |
| RF-08 | MVP | Manage alarms | Create, read, update and delete alarms. Trigger at the scheduled local time while connected. |
| RF-09 | MVP | Manage reminders | Create, read, update and delete reminder; persists across restart. |
| RF-10 | MVP | Modular calendar management | Read, create, update and delete authorized events through a shared contract with Google Calendar first. Validate a second adapter before claiming multi-provider support. See OD-09 for timing. |
| RF-11 | MVP | Event notifications | While connected, play alarms and spoken reminders without prior activation. Track missed deliveries and prevent duplicate playback on reconnect. |
| RF-12 | MVP | Unique device identity | Each provisioned device authenticates with revocable credentials; device spoofing rejected. |
| RF-13 | MVP | Independent user/device configuration | Different settings and data apply to each unit without firmware forks. |
| RF-14 | MVP | Automatic reconnection | Connectivity restored without user intervention after transient loss. |
| RF-15 | MVP | Voice volume control | An online voice command adjusts volume with safe bounds and visible/audible feedback. |
| RF-16 | MVP | Physical mic privacy control | Hardware mute blocks capture until intentional physical unmute, including across reboot and power restoration. Indicate mute whenever powered. |
| RF-17 | Next | Persistent selective memory | Approved useful preference survives sessions and is retrieved only for its authorized user. |
| RF-18 | MVP | Live web search by voice | A spoken request for current public information triggers a permitted web lookup. The spoken answer reflects current evidence and acknowledges uncertainty. If retrieval fails, explain that the information could not be verified. |
| RF-19 | Next | Home automation | Authorized action operates a configured household device; actual result confirmed or failure spoken. |
| RF-20 | Next | Music | Play/pause/stop permitted audio via chosen licensed integration, with volume handling. |
| RF-21 | Next | Memory management | User can review, correct and delete stored information; deletion applies to retrieval. |
| RF-22 | Next | Personality configuration | Per-profile style/preferences can change without changing authorization policies. |
| RF-23 | Next | Recurring events | Recurrence evaluated in intended timezone and handles changes without duplicates. |
| RF-24 | MVP | Remote administration and alerts | Before family deployment, verify that the owner can monitor, diagnose, configure and recover the assigned device remotely when reachable. Notify the owner of unresolved faults and prolonged loss of contact without disclosing private content. |
| RF-25 | Later | WhatsApp message reading | Only if a compliant official integration can meet consent and personal-use needs. |
| RF-26 | Later | Voice message sending | Verify recipient/content and explicit confirmation, then send through approved integration. |
| RF-27 | Later | Incoming message notification | Only opt-in notifications from an authorized integration, with privacy-aware playback. |
| RF-28 | Later | Camera | Validated optional hardware, physical privacy and opt-in operation. |
| RF-29 | Later | Visual interpretation | User-initiated visual question; provider and privacy policy enforced. |
| RF-30 | Later | Configurable event proactivity | Fine-grained event/notification preferences; exclude unsolicited conversation unless scope changes. |
| RF-31 | Later | Offline operation | If approved, validate local commands, timekeeping, alert delivery with reminder-specific audio and reconciliation after reconnect. See [future scope](ARCHITECTURE.md#future-offline-operation). |
| RF-32 | MVP | Independent account integrations | Calendar/service credentials scoped to one profile; unauthorized cross-household action denied. |

## Non-functional requirements

| ID | Requirement | Verification / initial target |
|---|---|---|
| RNF-01 | Immediate acknowledgement | Prompt audible/visual indication on activation; measure activation-to-feedback. Exact threshold pending. |
| RNF-02 | Responsive speech | Aspirational time to first audible response <3 s for simple online queries; measure p50/p95, report hardware/network/model and revise after spikes. Not a guarantee. |
| RNF-03 | Continuous operation | Designed for 24-hour operation; soak and fault tests; formal availability objective pending. |
| RNF-04 | Network resilience | Reconnect with backoff and restore the authenticated session without duplicate side effects. |
| RNF-05 | Accessibility | With consent, verify that the intended user can complete the [family priorities](PRODUCT.md#family-priorities) in scope for the release entirely by voice after setup, without a phone or technical assistance. Support repeat and volume control. |
| RNF-06 | Authentication | Unique credential per unit; authenticate every protected operation. |
| RNF-07 | Privacy/isolation | Negative tests for cross-user memory, integration and event access. |
| RNF-08 | Remote maintainability | After power returns or a recoverable software fault occurs, restart automatically and restore settings and reconnect to the backend. Verify authenticated, signed remote firmware updates and automatic rollback after a failed update before family deployment. |
| RNF-09 | Extensibility | Add a provider/tool without unrelated changes to firmware when capabilities permit. |
| RNF-10 | Portability | Change supported AI provider via configuration and contract tests. |
| RNF-11 | Observability | Redacted logs, errors, latency, resource and usage metrics. |
| RNF-12 | Durable schedules | Backend schedules survive restart and remain accessible after the device reconnects. Delivery requires connectivity in both MVPs. |
| RNF-13 | Audio privacy | While idle and unmuted, process wake audio transiently on the device. Discard it without storage or transmission. Send speech only during authorized sessions. Physical mute disables capture in every state. |
| RNF-14 | Sensitive action confirmation | Explicit confirmation scoped to validated proposed action; expires and cannot be replayed. |
| RNF-15 | Testability | Core backend workflows run in CI without hardware or live paid APIs. |

## Architectural requirements

| ID | Requirement | Verification |
|---|---|---|
| RA-01 | AI-provider independence | SDK dependencies isolated to adapters; core business tests run with fakes. |
| RA-02 | Interchangeable conversation engines | Pipeline and native audio engines implement shared streaming session contract; firmware protocol stable for shared capabilities. |
| RA-03 | STT, LLM, TTS independently replaceable | Adapter contract tests and runtime config select alternative implementations. |
| RA-04 | Dynamic local/cloud model routing | Routing policy can select eligible execution path by task and constraints. |
| RA-05 | Simultaneous providers | Distinct device/session policies can use different providers concurrently. |
| RA-06 | Per-device route policies | Allowed providers, local-only data and preferences enforced independently. |
| RA-07 | Budget controls | Track usage, estimates and limits; reject/route before initiating disallowed paid requests. |
| RA-08 | Failover | Allowed fallback on provider error; cancel and avoid duplicate side effects. |
| RA-09 | Provider-neutral context | Application-owned session/memory passed through adapters; limitations of acoustic-state transfer documented. |
| RA-10 | AI performance and quality metrics | Time, usage, cost estimate, errors and eval results attributable to engine/model. |
| RA-11 | Deterministic path | Basic commands/actions bypass LLM when reliably possible. |
| RA-12 | Independent custom inference service | Optional service can be added as provider and removed without breaking MVP; benchmark against external runtime. |
| RA-13 | Provider-neutral tools | Tool schemas, authorization, validation and execution independent of provider; provider adapts its calling format. |

## Cross-cutting acceptance conditions
Use synthetic fixtures for public repo/CI; confirm and deduplicate external writes; isolate household data; disclose provider outages or unsupported capabilities; validate Spanish, hardware and reconnection before real deployment. See TESTING.md and SECURITY.md. Any requirement amendment must preserve IDs or document migration and rationale.
