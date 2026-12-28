# Testing and AI Evaluation

## Principles
Requirements are traceable to test cases and issues. Deterministic business rules have deterministic tests; model outputs are evaluated with task-specific rubrics, not exact wording. Automated CI must run without physical devices or paid APIs using simulated firmware, fake providers and synthetic data.

| Layer | Strategy |
|---|---|
| Domain/unit | Schedule creation/modification, local time/recurrence, permissions, memory filtering, route and budget policy, confirmations/idempotency; pytest |
| Provider contracts | STT/LLM/TTS engines and tool call adapters, fake stream/error/cancellation; golden protocol fixtures, capability negotiation |
| Integration | Backend/API, DB/migrations, scheduler, device authentication, external adapter mocks, reconnect and two-device isolation |
| System/E2E | Simulated device sends audio/control and receives state/audio, mocked and opt-in real engine runs; admin workflows and access denial |
| Firmware | ESP-IDF Unity or equivalent for pure state logic, ring buffers, debounce, connection state; physical I/O bench and long-running tests |
| Security | Cross-user access, injection/replay, invalid payload, rate limits, secrets, TLS failures, unauthorized update/rollback recovery |
| AI quality | Curated Spanish task suite, rubric and human evaluation of naturalness, tool correctness, ambiguity handling, safety, routing quality |
| Performance | Device resource use, Wi-Fi loss, audio glitches, p50/p95 latency, model costs, concurrency, inference benchmarks |
| Usability | Consent-based testing with target users, simple representative tasks, independently recover from errors |

## Test placement

The parent of `tests/` determines the scope. Put test files directly in that directory without grouping them into subdirectories by test type. At the repository root, name each file after the components it connects or the user flow it exercises. Create directories as tests are added. The paths below illustrate the Python layout. Follow native test discovery conventions where a platform requires a different layout.

| Scope | Example path | What the test verifies |
|---|---|---|
| Module unit | `inference/src/inference/sampling/tests/test_top_k.py` | Sampling excludes tokens outside the top k. |
| Component integration | `inference/tests/test_generation.py` | The generation loop passes logits to the sampler and uses the selected token. |
| Cross-component integration | `tests/test_backend_inference.py` | The backend can consume the inference service's response stream. |
| System end-to-end | `tests/test_conversation.py` | A simulated voice client sends audio and receives a spoken reply. |

For Python, make sure pytest collects both the module suites under `src/` and the component suite under `tests/`. Running only `pytest tests/` from a component skips its unit tests. Verify collection with `uv run pytest --collect-only` when adding a suite.

## Mac prototype checks

For the first exchange, verify local wake detection, silence handling and Spanish playback across the [three hosts](adr/0005-prototype-hosting.md). Test quiet speech and mid-sentence pauses. Confirm that idle microphone audio stays on the client and that a PC outage cannot trigger an unapproved fallback. The checks below also cover later increments.

Use synthetic audio and fake providers in CI. Run live microphone, speaker, search and calendar checks separately with explicit approval. Reuse the same session fixtures for the Mac and ESP32-S3 clients, including late audio after cancellation and duplicate alert acknowledgements.

| Scenario | Evidence |
|---|---|
| Ask a question in Spanish, follow up and interrupt the reply | Hear a relevant follow-up answer. Playback and generation stop on cancellation. Record first-audio and interruption latency (AT-02). |
| Ask for current information | Verify a dated answer and an honest response to a failed lookup (AT-16). |
| Manage alarms, reminders and Google Calendar events | Check authorized reads and confirmed writes against stored state. Resolve ambiguous times, restart the backend and verify connected alerts without duplicate playback (AT-03, AT-04, AT-10). |
| Select the independent inference service | Trace a token, measure streaming performance, cancel a request and repeat with another permitted provider using the same client (AT-11, AT-13). |

Mark hardware-only checks as pending until run on the actual device. Mac results cannot establish wake accuracy, physical mute, power recovery or household usability.

## Initial acceptance suite

| Test | Requirement(s) | Expected outcome |
|---|---|---|
| AT-01 | RF-01/02/07, RNF-01 | Measure false and missed activations. Verify wake and button feedback. On the actual display, ask users to identify each RF-07 state by the animated facial expression at normal viewing distance without text or color cues. |
| AT-02 | RF-03/04/05/06 | On both devices, test Spanish requests, follow-ups and interruptions. Verify that interrupted audio is discarded and all speech stays in Spanish, including alerts and errors from providers that return English messages. |
| AT-03 | RF-08/09/11/23, RNF-12 | Verify connected alarms and spoken reminders, backend persistence after restart, missed event policy and no duplicate playback after reconnect. Add recurrence cases when RF-23 is implemented. |
| AT-04 | RF-10/32 | Run shared calendar contract tests with fakes and the Google Calendar adapter using mocked API responses. Verify event operations, ambiguity handling and account isolation. Reuse the suite for each new provider. |
| AT-05 | RF-12/13/24, RNF-06/07 | Two devices separate settings/data; revoke credential and deny access |
| AT-06 | RF-14, RNF-04 | Disconnect internet. Verify the connection indicator, backoff and authenticated recovery without duplicate actions. |
| AT-07 | RF-15/16, RNF-13 | Check spoken volume and stop commands online. Verify local wake detection without retaining or transmitting idle audio. Verify hardware mute stops capture mid-session and persists through reboot and power cycling until physical unmute. |
| AT-08 | RF-17/21/22 | Selective memory, edit/delete, profile style without permissions bypass |
| AT-09 | RF-19/20 | Verify authorized home automation and music actions and handle failures |
| AT-10 | RNF-14, RA-13 | LLM cannot bypass schema, authorization or confirmation; no fabricated success |
| AT-11 | RA-01/02/03/05/09, RNF-09/10 | Add a test provider and tool without unrelated firmware changes. Switch providers by configuration and run contract tests. Check concurrent device isolation and context transfer limits. |
| AT-12 | RA-04/06/07/08/11 | Deterministic path, local route, permitted escalation, forced outage and quota; no prohibited egress |
| AT-13 | RA-12/10, RNF-02/11 | Reproducible serving benchmark and metadata, stage/overall latency measurements |
| AT-14 | RNF-03/05/08/15 | Soak, older-user usability, verified recovery/update, CI without paid or hardware dependencies |
| AT-15 | RF-25–30 (later) | Check authorized messaging, recipient and content confirmation, camera consent and notification preferences. Reject unsolicited speech. |
| AT-16 | RF-18 | Ask a time-sensitive question in Spanish. Check the spoken answer against a dated search fixture. Simulate a failed lookup and verify that the assistant discloses the failure without inventing an answer. |
| AT-17 | RF-14/24, RNF-08/12 | Restore power, interrupt connectivity, simulate a software crash and fail a firmware update. Verify automatic restart, connection loss indication, reconnect, rollback and preserved settings and backend schedules. Simulate prolonged loss of contact and verify an owner alert from outside the device. Once reachable, diagnose and resolve a fault remotely without household assistance or access to private content. |
| AT-18 | RF-31 (later) | Future only. Disconnect internet, test Spanish controls and reminder-specific playback, restore power without trusted time, and verify safe recovery. Check encrypted cache replacement, cancellation and duplicate prevention on reconnect. |

These are planned scenarios. No acceptance tests have run. Split each group into positive and negative cases as its features become available. Deferred features such as recurrence do not block earlier checks.

### AT-14 usability check

With consent, ask the user to set an alarm and a reminder, add an appointment and check when it is scheduled, then ask a general question. Before family deployment, also ask a time-sensitive question by voice and verify the spoken answer against a current source using an approved live search provider. Verify the saved times and calendar entry against actual state and check the answers for accuracy. Record which tasks required a phone, a screen or help from another person. Use synthetic examples and keep private content out of test reports.

## AI evaluation methodology
Prepare a synthetic Spanish/Rioplatense evaluation corpus: simple facts, multi-turn references, time/date ambiguity, noisy speech, accents, interruption, tool calls, unknown questions, provider failure, malicious tool/web text and privacy-sensitive tasks. Where practical measure STT word error and semantic task completion separately; test TTS intelligibility using consent-based listening. Record model/engine configuration, prompt version, audio settings, environment, sample size and evaluator rubric. Report tool schema validity, actual task success, hallucinated success, route selection accuracy, cloud escalation frequency, cost estimate, first audible response latency, interruption latency and errors. Reuse the same inputs to compare engines where applicable.

Use regression gates for exact policies and task score thresholds set after baseline measurements. Use fakes for regular CI; live providers only with owner authorization, capped spend, no real user data. Hardware and real user evaluation are opt-in manual gates. Do not conflate intent recognition with confirmed physical outcomes.

## CI foundation (Project Foundation)

The [CI workflow](../.github/workflows/ci.yml) runs on pull requests to `main`. Use the same [Just commands](../README.md#development-commands) locally and in CI. Change detection and security run independently, even for documentation-only changes. Gitleaks scans the PR commits, including intermediate revisions. Git checks whitespace and conflict markers in the final diff from the merge base.

The [selector](../scripts/changes.py) counts both paths of a rename. Shared or unknown paths select all components and documentation. Root tests select all cross-component suites. Component and suite names currently describe the planned coverage. As each suite becomes executable, connect it to the selector, add it to `CI Result` and cover its selection in [the CI tests](../tests/test_ci.py).

The [documentation check](../scripts/check_docs.py) validates heading structure, closed code fences and local inline links, including Markdown anchors. It checks all tracked Markdown pages together so removing a heading can break a link from another page. It skips external URLs and does not implement the full GitHub Markdown grammar.

| Change | Checks to run |
|---|---|
| Every pull request | Detect affected components and scan for secrets. |
| Documentation | Validate Markdown and links. |
| Component code, configuration or tests | Run the affected component's formatting, lint, type, build, unit and internal integration checks as applicable. Review dependency and license changes. |
| Any participant in a cross-component integration or end-to-end flow | Run the corresponding integration and end-to-end suites, even if only one participant changed. |
| Shared contracts, fixtures, build files, workflows or root tests | Run changed suites and all checks that depend on the changed files. |

For example, a change to `inference/` selects its own checks, the backend–inference contract tests and affected conversation flows. Exercise the real request and response handling on both sides of the contract with a deterministic substitute for model execution. This catches incompatible response formats without loading a model.

Use uv, pytest, Ruff and Pyright for Python. Run host firmware tests with Unity and CTest when firmware work starts. Keep on-device tests, GPU benchmarks and live provider checks opt-in. Required checks must run from a clean checkout without physical devices, private data or paid services.

### Merge requirements

Require a single aggregate check named `CI Result` on the latest PR revision. Run it even if an earlier job fails. It passes only when change detection succeeds and every selected check passes. A failed, cancelled or unexpectedly skipped check blocks merging. Jobs deliberately excluded by change detection do not block merging.

Before merging, review the changes against the linked issue's acceptance criteria. Record manual evidence, skipped checks and blockers in the PR.
