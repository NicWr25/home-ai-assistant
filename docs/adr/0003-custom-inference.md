# ADR 0003 — Independent Custom Inference Service

**Status:** Accepted direction, 2026-12-23.

**Context:** The project also serves as AI/ML systems education. Model serving has substantial learning value beyond API consumption.

**Decision:** Create an independent optional service for pretrained open-weight LLMs using existing compute runtimes. Study tokenization, generation, sampling, streaming, caching, resource management and serving; benchmark against existing providers. Do not make it a dependency of the MVP.

**Alternatives:** Ollama only (fast product progress, fewer serving concepts); implement full Transformer/kernels immediately (high effort, outside initial scope).

**Consequences:** Additional service and tests; may run local or cloud. Start with existing provider to validate the product, then implement and measure the custom service in its own milestone. Runtime and model pending.

**Validation:** RA-12 and RA-10; INFERENCE.md.

**Scheduling update (2026-12-27).** The [Mac prototype plan](../ROADMAP.md#first-working-version-on-the-mac) replaces the original sequencing assumption above. Develop the inference service alongside the assistant and demonstrate it through a selectable adapter. The independent service boundary and household MVP requirements remain unchanged.

**Prototype update (2026-12-28).** [ADR 0005](0005-prototype-hosting.md) selects our PC-hosted service as the initial provider. An existing provider is optional for comparison.
