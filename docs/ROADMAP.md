# Roadmap and Project Management

The sequence below is proposed. The owner has no deadline or fixed weekly time commitment. Plan small increments around available time and review progress against working outcomes. M0 has not started.

| Milestone | Scope | Exit gate |
|---|---|---|
| M0 — Project Foundation | Review baseline, repo setup, license decision, docs, initial backlog, dev environment and CI/testing foundations | Owner approves plan and reviewed documentation, repo skeleton and reproducible initial checks; open decisions assigned to spikes |
| M1 — Hardware Bring-up | Start a device simulator alongside bench work. Individually validate board, screen, mic, amp/speaker, controls including persistent hardware mute, network, local wake detection and voice activity detection | Simulator can exercise a basic interaction without hardware. Verified BOM and pinout, bench logs and safe integrated prototype; document Spanish/acoustics limits |
| M2 — Device Connectivity | Secure device-server control/audio transport, simulator, reconnect and streaming | Bidirectional audio and state events reliably work; fault and authentication tests pass |
| M3 — Conversational Prototype | Modular pipeline, initial local/open-weight model, sessions, visual state, button then wake-word, interruption | Spoken Spanish turns and follow-ups usable; interruption and latency measured; provider contracts validated |
| M4 — Personal MVP | Live web search before reminders and calendar actions, alarms, volume/mute, backend scheduling and connected delivery | Verified spoken search results and outage handling (AT-16), connected alerts and reconnect tests; calendar adapter/integration and ambiguity tests |
| M5 — Multi-device Platform | Independent user/device identities and data, admin, device-specific settings, hybrid router and budget controls | Both devices operate independently with isolation, allowed provider changes, remote diagnostics, configuration and owner alerts |
| M6 — Family MVP and Home Deployment | Enclosure, power, signed update/recovery, monitoring and user acceptance | Automatic recovery and remote support verified (AT-17), safe unattended operation and consent/reliability review; older user can perform key tasks including live web search by voice (AT-14); owner authorizes deployment |
| M7 — Advanced Integrations | Selective memory, personalization, recurring schedules, IoT, music, additional calendar providers, later official messaging and camera feasibility | Each optional capability has independently reviewed scope, integration permission, tests and documented limitations |
| MI — Custom Inference Service | Independent pretrained model-serving API, adapter, benchmarking and runtime exploration | Reproducible inference service & benchmark; assistant integration optional and replaceable |

## Dependencies and release scope

- M1 simulator work can proceed alongside hardware checks. M2 connects the simulator and device to the same protocol. Enforce device isolation from the first authenticated connection.
- M3 starts with a configured pipeline. Apply privacy rules from the first request and enforce cost limits before any paid call, even before M5 routing.
- M4 delivers Google Calendar through a shared interface. OD-09 tracks whether a second provider must be validated by M6 or can follow in M7. Only claim multi-provider support after validating a second provider.
- M5 prepares both households for M6. M6 requires remote support, isolation and voice-only completion of the family tasks. Features marked Next can follow independently.
- MI can start with owner approval after M3 provides a baseline. It never blocks M4–M6. Native realtime engines and semantic routing can follow the initial pipeline.
- All offline features (RF-31) are deferred beyond both MVPs and have no assigned milestone. See [future offline operation](ARCHITECTURE.md#future-offline-operation).

## Learning objectives

Use these examples to guide explanations during development. They add no release gates.

- M1–M2: Trace microphone samples through buffering and transport to the backend. Identify where audio can be delayed or lost.
- M3: Follow a Spanish utterance from audio to reply. Compare the roles of speech recognition, the language model and speech synthesis with a native speech-to-speech engine.
- M4–M5: Follow a reminder request from model interpretation through authorization, storage and confirmation. Explain how routing affects quality, privacy, latency and cost.
- M6–M7: Trace a failure during a household task and explain what the user experiences and how the system recovers.
- MI: Trace a prompt through tokenization, prefill, next-token prediction, sampling and repeated decoding. Use benchmark results to explain how KV caching and quantization affect memory and speed.

## M0 initial backlog proposals
Owner/Codex should refine and create only after authorization.

| Issue draft | Acceptance criteria |
|---|---|
| M0-01 Baseline review | Recheck the pre-M0 review against subsequent changes and confirm outstanding decisions |
| M0-02 Repository options / public-release safety | Verify existing local/remote state; agree license, visibility and safe public contents before publication |
| M0-03 Project tracking | Define issue templates, milestone mapping, requirement IDs and GitHub Project workflow; verify available permissions |
| M0-04 Architecture foundation | Review accepted principles and proposed stack, define component/module ownership and ADR convention |
| M0-05 Local environment | Document prerequisites/toolchain candidates and how to reproduce initial checks; no paid setup without authorization |
| M0-06 Testing/CI foundation | Establish minimal useful checks and fake-provider/test strategy; CI must not need devices or paid services |
| M0-07 Hardware inventory spike plan | Confirm quantities, actual revision and datasheet needs; create planned bring-up tasks for M1, no wiring assumptions |
| M0-08 AI/hosting spike plans | Define comparable provider, runtime and online Spanish speech benchmarks and decision criteria; cost/privacy constraints pending |
| M0-09 Foundation review | Report completed actions, exact checks, skipped items and risks; wait for owner approval before M1 |

## GitHub workflow (proposed)
Issues contain a concise problem statement, linked RF/RNF/RA IDs (or engineering justification), scope, acceptance criteria, dependencies and test plan. Use milestones above and labels such as firmware/backend/ai/inference/admin/infra/docs, spike/bug/feature, privacy/security. Project columns: Backlog, Ready, In Progress, Review, Done. Do not open duplicate remote issues before inspecting existing state. Keep PRs focused, link issues, describe verification and risks. Prefer protected primary branch and checks if available and agreed.

Definition of ready: clear scope, dependency and success criteria, unresolved risky assumptions assigned to spike. Definition of done: criteria evidenced, tests and docs updated, failures/skips disclosed, no secrets/private data, reviewer approval where required.
