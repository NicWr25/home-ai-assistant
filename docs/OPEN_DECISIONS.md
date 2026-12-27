# Open Decisions and Technical Spikes

Do not infer approval from examples or candidate technologies. Resolve decisions as their dependent work comes into scope. For each spike record alternatives, setup, observable metrics, constraints, outcome and recommendation; don't purchase or deploy without authorization.

| ID | Decision / uncertainty | Validation and decision owner |
|---|---|---|
| OD-01 | Exact provider choices, model sizes, licenses and STT/TTS quality | Evaluate local open-weight models and alternatives using representative Spanish requests, tool outputs, speed, RAM and licenses; owner approves |
| OD-02 | Hosting (home/Raspberry Pi/cloud/hybrid) | Compare latency, reliability, power, reachability, cost, data residency and maintenance; owner chooses |
| OD-03 | Monthly operating budget | Compare total costs for both devices under light, typical and heavy use, including electricity, hosting, subscriptions and API usage. Show the quality gain over the cheapest viable option on representative voice tasks. Propose limits and fallback options for owner approval before spending. |
| OD-04 | Local activation and future offline commands | Validate Spanish wake detection during Hardware Bring-up. Defer [offline command recognition](HARDWARE.md#future-offline-commands) beyond the MVP unless the owner reopens it. |
| OD-05 | Hardware verification | Inspect the purchased parts for both devices and verify board revisions, display controllers, pinouts, speaker ratings, amplifiers and power supplies against datasheets before wiring |
| OD-06 | Mic mute, audio UX and echo | Resolve the unverified hardware mute during Hardware Bring-up. Test retained mute across power cycles, local indication, VAD/echo control, natural barge-in and distance; select practical design |
| OD-07 | Protocol/audio framing | Test WSS, PCM/codec choices, sample rates, buffering, cancellation and retransmission; freeze versioned contract after spike |
| OD-08 | Missed alerts and future offline delivery | For connected alerts, decide when to announce or skip missed events after reconnect. For RF-31 only, evaluate clock backup, schedule replication, encrypted reminder audio storage and reconciliation. |
| OD-09 | Calendar providers | Google Calendar is first. Decide whether the second provider is needed before family deployment or can follow later. Select it and clarify API scopes, account ownership, recurrence, ambiguity and synchronization |
| OD-10 | Music source | Evaluate permitted radio/Spotify/other integrations, playback licensing, account eligibility and feasibility; no provider chosen |
| OD-11 | WhatsApp | Assess current official API and personal message access limitations, consent, account constraints and approved alternatives; not assumed feasible |
| OD-12 | Domotics | Identify actual devices/protocols and authorized commands; assess integrations and confirm actions (e.g. lights) |
| OD-13 | Memory privacy and retention | Agree allowed automatic notes, sensitive categories, consent, deletion, retention, history vs summary, and per-household permissions |
| OD-14 | Admin access and provisioning | Decide identity/auth flow, administrator access boundary, secrets, secure remote reachability, supported recovery actions, OTA approach, alert channel and outage thresholds |
| OD-15 | Evaluation targets | Measure p50/p95 first audio, interruption, wake accuracy, uptime and task success; replace aspirational latency with measured SLO |
| OD-16 | Conversation behavior | Name/wake word/personality, inactivity timeout, interruption model, error feedback, volume limits, quiet hours and notification priority |
| OD-17 | Native realtime engine | Verify current API capabilities/cost/data policy; compare pipeline on same tasks; decide when to enable and session transition rules |
| OD-18 | Model routing policy | Define allowed processing locations per household and stage, quality criteria, cost thresholds, escalation, fallback and connection failures; avoid confidence-only routing |
| OD-19 | Custom inference runtime | Confirm actual hardware/runtime compatibility, model license, benchmark comparability, API compatibility subset, serving goals |
| OD-20 | Enclosure/power and final deployment | Safe permanent power, mechanical/acoustic design, repairability, physical accessibility, consent and recovery path |
| OD-21 | Camera | Defer; choose hardware and user-initiated capture/privacy approach only after voice assistant works |
| OD-22 | Public repo release and licenses | Owner selects software license after dependency review, confirms no private context in repo, authorizes GitHub publication |
| OD-23 | Component libraries and versions | Select compatible ESP-IDF and firmware test tool versions and choose Mac client, backend, UI and storage tooling after compatibility, maintenance and licensing checks |
| OD-24 | Remote setup and provider accounts | Confirm scopes, authentication, allowable accounts and access; no resource provisioning in this package |
| OD-25 | Web search for the family MVP | Before implementing live search, compare search providers on current Spanish queries. Check freshness, relevance, source quality, query privacy, cost and outage handling. Verify permitted live access before the Mac demonstration and again before family deployment. |
| OD-26 | Spoken access in shared spaces | Before calendar access, decide what a visitor can hear or change, when to require additional verification and what notifications can reveal aloud. |

## Sources to consult during spikes
Use actual component datasheets and official vendor/provider docs, not product-listing titles or stale assumptions; Espressif ESP-IDF/ESP-SR, selected calendar/music/Meta integration docs, OpenAI API billing and realtime documentation, runtime/model repositories and model licenses. Links in HARDWARE.md identify owner-supplied listings only. Technical claims and prices need current verification at implementation time.
