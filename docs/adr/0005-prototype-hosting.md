# ADR 0005 — Split the prototype across the Mac, Raspberry Pi and PC

**Status:** Accepted direction, 2026-12-28.

**Context.** The first working conversation should exercise the same backend boundary as the future devices and give us hands-on experience serving a model.

**Decision.** Run only the Swift voice client on the Mac. Run the Python backend, speech recognition, speech synthesis and PostgreSQL on the Raspberry Pi 5. The backend calls our own independent inference service on the nearby PC through an LLM adapter. Prioritize this path for the prototype. Preserve the replaceable provider boundary in [ADR 0003](0003-custom-inference.md).

**Alternatives.** Running everything on the Mac would tie the initial LLM to an active Mac if using Apple Foundation Models. Serving everything on the Pi would compete for limited compute. Both remain possible experiments, as do authorized external providers.

**Consequences.** The initial LLM path depends on PC availability. Report an unavailable service in Spanish unless policy explicitly permits another route. Apply destination and household permissions even on a home network. The PC receives only the required authorized model input. Permanent hosting remains open.

**Validation.** Measure first audible response, resource use and concurrent turns on real hardware. Disconnect the PC and verify failure handling without unauthorized egress. Use [the connectivity spike](https://github.com/NicWr25/home-ai-assistant/issues/1) for reachability. Track OD-02, OD-19, RNF-02, RA-06 and RA-12.
