# AI Architecture and Orchestration

## Two levels of replaceability

1. Pipeline engine: independently select STT, LLM, TTS and associated audio codecs/format adapters. Start with [Whisper via whisper.cpp and Piper on the Pi](adr/0006-voice-clients.md) and [our own LLM service on the PC](adr/0005-prototype-hosting.md). Keep model sizes and voice selection open until measured.
2. Full conversation engine: replace the modular pipeline with a native audio-to-audio realtime adapter (e.g. OpenAI Realtime or equivalent). Preserve firmware protocol, domain services, context policy and device configuration; recognize that engine capabilities may differ.

A ChatGPT Plus consumer subscription does not imply API credits for a custom app. Verify current account terms, API access, realtime capabilities, prices and data-use terms from official provider docs before using any commercial service. No paid provider has been selected.

```mermaid
flowchart TD
  U[Device audio or input] --> E[Conversation engine port]
  E --> P[Pipeline engine]
  P --> ST[STT adapter]
  ST --> MR[Model router]
  MR --> LM[Eligible LLM adapter]
  LM --> TT[TTS adapter]
  E --> RT[Realtime audio engine adapter]
  TT --> AU[Output audio / events]
  RT --> AU
  LM --> TG[Normalized tool request]
  RT --> TG
  TG --> V[Application authorization and validation]
  V --> D[Deterministic tool service]
  D --> RR[Verified result returned to engine]
```

## Delivery order

First validate a spoken Spanish exchange without tools. Preserve streaming, cancellation, context and tool events in the contract. Validate tool requests and results next, then integrate real actions. Apple Foundation Models remains a possible Mac-hosted experiment outside the initial topology. Never switch providers implicitly.

## Conversation contract (conceptual, not implemented)

Define a session-oriented asynchronous port that opens/closes a session using authorized user/device context, accepts audio chunks/control signals, streams audio and normalized state/transcription/tool events, and supports cancellation/interrupt and explicit errors. Expose capabilities (supported formats, text/transcript availability, tool calling, cancellation, VAD, streaming, model switching). Normalize only genuinely shared behavior; do not pretend all providers offer identical features.

For a cascade, STT can stream partial or final transcript; LLM streams text/tool call events; TTS accepts suitable text chunks and returns audio. Provider-specific SDK payloads stay inside adapters. Application owns context, tool catalog, permission checks and policy. Realtime engines may maintain ephemeral acoustic state; application stores permitted normalized history and summaries, not provider-private state. Keep a realtime engine fixed during an active session initially; model swaps within a text pipeline may occur between turns. Engine failover may require a new session and may lose acoustic context; notify if necessary.

## Hybrid routing

Goal: choose the least expensive eligible path that meets quality, latency, privacy and capability requirements, not merely the cheapest model. Providers may be local to development host, self-hosted remotely, or commercial API. For each audio/text stage, evaluate actual data destination. Explicit local-only restrictions apply to STT/TTS and context, not only LLM.

Proposed routing order:
1. Handle supported device-local controls and trusted deterministic actions without a generative model where possible.
2. Check privacy, permissions, model capability, hard budget limits and availability. Reject prohibited routes.
3. Select a local/open-weight model for simple tasks where evaluation shows it works reliably.
4. Use a higher-capability model for complex tasks, unsupported tool schemas or failed quality gates when policy allows.
5. On timeout/error, use an authorized fallback with bounded retries; otherwise explain unavailability. Never repeat a committed action during cascade/fallback.

The device applies volume and stop actions locally after a physical input or an online voice command. For example, a time query can use the clock, a reminder can use an intent parser and a complex question can use an approved cloud model.

Start with deterministic rules and configured models. Later evaluate semantic/classifier routing, cascading and cost-aware fallback against labeled examples. Do not trust a model's self-reported confidence alone. Decide per-device preferences and budgets; preserve auditability of route decisions without logging private prompts by default. A route may be pinned during a session. Estimate cost before expensive requests, enforce quotas/concurrency/token/time limits and measure actual usage when available.

### Illustrative configuration (not real credentials or working configuration)

```yaml
profiles:
  experimental:
    engine: pipeline
    stt: local_whisper
    tts: local_tts
    routing:
      default: local_model
      escalation: [self_hosted_open_model, commercial_model]
      cloud_opt_in: false
  stable:
    engine: pipeline
    stt: chosen_stt
    tts: chosen_tts
    routing:
      default: validated_model
      escalation: []
  optional_premium:
    engine: realtime
    provider: chosen_realtime_provider
    cloud_opt_in: false
```

Treat escalation lists as candidates. A disabled cloud route is ineligible even when listed. If no route is allowed, explain the limitation. Follow the [processing locations](ARCHITECTURE.md#processing-locations) policy. Cloud routes remain disabled until approved; profile names are examples, not final device assignments. Different devices may run different engines concurrently. Change configuration without firmware reflash for shared protocol capabilities.

## Tools and business actions

Use canonical typed schemas, adapters translating model-provider tool calls, and an application-owned registry. Validate input, authenticate device, resolve user scope, check authorization, resolve ambiguities, obtain scoped confirmations for sensitive actions and apply idempotency before execution. Return authoritative success/failure; the LLM renders a response, not a fictional result. Calendar, reminders, domotics, memory, web and future messaging are separate services. For live web search, send only the necessary public query to an approved destination. Check freshness and relevance before speaking the result. Report uncertainty if sources conflict or retrieval fails. Never execute arbitrary shell/code from model output. Treat web content, calendar data and tool results as untrusted, non-authoritative instructions.

## Selective memory

- Session context: short-lived turn history.
- Semantic memory: useful preferences and non-sensitive facts in structured application storage.
- Episodic memory: selected summaries when justified, not automatic full transcripts.
- Operational state: authoritative schedules, configuration and integration state; relational storage.

Extraction is optional and policy-driven. Assess provenance, user relevance and sensitivity; confirm sensitive/ambiguous items; deduplicate and allow review, correction and deletion. Do not accumulate raw recordings or all chat history by default. Retrieve only relevant authorized data; treat stored text as untrusted. If embeddings/vector retrieval are eventually justified, keep them behind an adapter and support deletion across derived indexes. Retention periods and consent workflow are open decisions.

## Provider evaluation
Measure end-to-end and stage latency, response quality, Spanish speech comprehension/voice quality, tool schema fidelity, tool success, interruption time, error rates, session continuity, resource use and estimated/actual API cost per device and engine. Compare local cascade, hybrid routing and native realtime with identical scenario sets where meaningful. See TESTING.md.
