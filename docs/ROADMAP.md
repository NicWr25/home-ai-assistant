# Roadmap and Project Management

The [first prototype](adr/0005-prototype-hosting.md) uses a Mac voice client, Raspberry Pi backend and PC inference service. The ESP32-S3 clients will later use the same backend API. The two household devices remain the product goal.

## First working version on the Mac

Aim to demonstrate the following before January 4, 2027. This is a learning and delivery target. Individual milestones have no due dates.

- **Conversation.** Say the Spanish wake phrase, ask a question and pause. Hear the reply on the Mac. Trace recognition, inference and synthesis. Test follow-ups within a session. Add interruption and adaptive turn detection later.
- **Everyday tasks.** Ask a time-sensitive question and verify the answer against a live source. Manage alarms, reminders and Google Calendar events by voice. Check the saved state and hear connected alerts. Exercise lookup failures, ambiguous dates and retries.
- **Model inference.** Run our own inference service independently and select it through the backend. Trace one prompt through tokenization, embeddings, positional information, multi-head attention, logits and sampling. Compare prefill and decoding, then measure how KV caching and quantization affect latency and memory.

Prioritize AI Platform, Model Inference and Assistant Features. Build only the parts of Project Foundation, Backend Core and Mac Client needed to run and test that flow. Start the PC inference service early. Test the backend against a fake adapter while the service takes shape. Validate conversation before tool calling, then add real integrations.

## Work areas

[GitHub milestones](https://github.com/NicWr25/home-ai-assistant/milestones) group related work. Their order carries no scheduling meaning. Track actual dependencies between issues and use the [project board](https://github.com/users/NicWr25/projects/5) for status. An area may contribute to several product goals.

| Milestone | Scope | Evidence of progress |
|---|---|---|
| AI Platform | Spanish speech recognition, language models, speech synthesis, session context and tool requests. | A spoken follow-up works, cancellation stops stale audio and provider contract tests pass. Measure first-audio and interruption latency. |
| Model Inference | Independent model serving, token generation, streaming and a replaceable backend adapter. | Trace a generated token, benchmark a licensed model against a baseline and switch providers without changing the client. |
| Assistant Features | Live web search, alarms, reminders, Google Calendar and connected alerts. | Verify current answers and outages, confirmed writes, persistence and delivery without duplicates (AT-03, AT-04, AT-16). |
| Mac Client | Microphone input, playback, session controls and alerts over the shared client API. | Start a conversation, interrupt a reply and hear a scheduled alert on the Mac without an ESP32. |
| Backend Core | Authenticated client sessions, shared API, authorization, tool execution, persistence and scheduling. | Deny unauthorized actions, prevent duplicate writes and recover schedules after restart. |
| Project Foundation | Repository structure, local setup, repeatable builds, checks, CI and license review. | A clean checkout can run the same checks locally and in CI without physical devices, private data or paid services. |
| Hardware Bring-up | Verify components, pinout, power, audio, display, controls and network reachability on the bench. | Record safe bench results, local and remote connectivity measurements and hardware mute behavior across power cycles. |
| Device Firmware | Shared ESP32-S3 firmware for audio, wake detection, controls and animated state feedback. | Verify Spanish activation, interruption, volume, mute and recognizable states on the physical device (AT-01, AT-02, AT-07). |
| Device Connectivity | Connect ESP32-S3 clients to the same backend API, including streaming, authentication and recovery. | Verify bidirectional audio, session events, credential rejection and reconnect without duplicate effects (AT-05, AT-06). |
| Device Management | Isolated household settings, provider policies, budgets, remote administration and diagnostics. | Change one device's settings without affecting another and verify remote fault reporting without disclosing private content. |
| Deployment & Reliability | Hosting, enclosure, power, updates, monitoring, recovery and household validation. | Verify recovery, rollback, usability and unattended operation before owner-approved deployment (AT-14, AT-17). |

## Dependencies and release scope

- Agree on shared session behavior before integrating clients. The [transport](adr/0007-client-transport.md) is selected. Audio framing and recovery details remain open under OD-07. Apply authentication, isolation, privacy and budget checks from the first relevant request.
- Prioritize live search over reminders and calendar actions. Use Google Calendar first. Resolve spoken access rules before private calendar operations and validate a second adapter before claiming multi-provider support (OD-26, OD-09).
- The Mac demonstration does not validate physical controls, wake detection, acoustics or unattended delivery. Use the [hardware checks](HARDWARE.md) and [connectivity spike](https://github.com/NicWr25/home-ai-assistant/issues/1) to evaluate the devices and hosting options.
- The [personal and family MVPs](PRODUCT.md#scope) retain their physical acceptance criteria. Neither depends on the custom inference service. Keep [offline operation](ARCHITECTURE.md#future-offline-operation) deferred beyond both MVPs. Later integrations remain in the product scope.

## GitHub workflow

Define issues with the owner as work is selected. Use the [issue and PR conventions](../AGENTS.md#github-issues). Check for duplicates before creating issues.

Backlog → Ready → In Progress → Review → Done

Move work to Ready once scope, dependencies and success criteria are clear. Investigate risky assumptions with a focused spike. For Done, provide evidence for acceptance criteria, update affected tests and docs, report gaps and obtain any required review.
