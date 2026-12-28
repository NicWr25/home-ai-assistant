# Custom Inference Service

## Agreed goal

Build an independent model-serving system for pretrained open-weight models alongside the Mac voice assistant. Integrating it as a selectable provider is a goal for the Mac demonstration. Both physical MVPs must also work with an alternative provider. Use existing runtimes for mathematical operations; do not train a model or write GPU kernels/Transformer runtime from scratch in the initial scope.

The [initial LLM provider](adr/0005-prototype-hosting.md) runs on the PC and serves the Raspberry Pi backend. Choose the model, runtime, API format and generation internals during implementation. It can be deployed locally or remotely, tested independently, and reused by unrelated apps. Keep domain memory, household tools and device logic out of inference.

## Proposed service layers

| Layer | Responsibilities |
|---|---|
| HTTP API | Request validation, authentication as appropriate, health/readiness, bounded streaming, errors and cancellation |
| Model manager | Load approved pretrained weights/tokenizer, lifecycle, device placement, resource limits and model metadata |
| Input processing | Tokenization, chat templates, context-window checks and prompt preparation |
| Generation manager | Prefill/decode, autoregressive loop, logits sampling (temperature/top-k/top-p), stop sequences and max tokens |
| Runtime | Forward pass and KV caching via PyTorch/Transformers initially proposed; measure, then explore MLX or llama.cpp |
| Serving | Backpressure, bounded concurrency/queues, timeouts, cancellation, safe resource cleanup; batching as later experiment |
| Observability | TTFT, token speed, queue/load time, memory usage, errors, model/config metadata |

Proposed first learning runtime: PyTorch + Hugging Face Transformers with inspection/implementation of parts of the generation loop. Then evaluate optimized MLX on Apple Silicon, llama.cpp for quantized formats, and vLLM where supported by hardware. Do not assume GPU compatibility or speed. Respect every model's license and distribution restrictions; do not commit weights to public repo.

## API proposal

Expose a documented subset of an OpenAI-style chat completions API (e.g. model listing, nonstreaming/streaming chat, normalized errors and documented capability metadata); not a claim of full compatibility. Verify current specification before declaring compatibility. Benchmark runner and assistant adapter should use the public contract. Define authentication, request IDs, maximum prompt/context/output tokens, sampling validation, cancellation, disconnect detection, deadlines, model availability and structured failure. Native tool calling may require a model-specific chat template/parser; test support separately, advertise capabilities honestly and never execute tool actions in the inference service.

## Incremental implementation

Collect a reproducible baseline with an existing runtime (e.g. Ollama) in parallel with the following steps. The baseline is needed for comparison. Service development can start independently of the conversational prototype.

1. Load a small licensed model, tokenize with appropriate chat template, run deterministic generation and understand logits.
2. Add generation settings, stopping, token streaming, error handling and cancellation; compare use of runtime generation vs educational loop.
3. Deliver independent API and adapter contract tests; expose as selectable provider to router.
4. Benchmark against a selected baseline and optimized runtimes; evaluate KV cache, quantization, concurrent requests, batching and performance.
5. Document native/local vs container deployment constraints (including GPU acceleration), reproducible startup and measured trade-offs.

## Benchmark plan

| Metric | Definition |
|---|---|
| TTFT | Request to first emitted generated token, report queue/loading separately where possible |
| TPOT | Mean elapsed time per output token after first |
| Output tokens/s | Generated-token throughput, with definition consistent across tests |
| End-to-end latency | Request to completed response |
| Memory | Peak host RAM/accelerator memory, baseline and under load |
| Throughput | Completed requests/tokens per time at specified concurrency |
| Cold start | Model load to ready, and first request separately |
| Quality | Task rubric, exact structured-output/tool schema success where supported |
| Robustness | Cancel/timeout behavior, memory pressure, queue rejection, failure rate |

Use same model/tokenizer/chat template/quantization where possible, fixed input lengths, output limits, sampling settings, warm/cold distinction and concurrency. Report exact hardware, OS, runtime/model versions, seeds and limitations; differences in quantization/backends invalidate simplistic comparisons. Capture p50/p95 and resource use; no private utterances. Establish targets from measurements, not arbitrary speed claims.

## Available hardware

- MacBook Air (verified locally via `system_profiler` and `sysctl`) — Apple M4, 10 CPU cores (4 performance and 6 efficiency), 8 GPU cores and 16 GB unified memory.
- Linux/NVIDIA PC and Raspberry Pi 5 — specifications pending.

Use the MacBook Air only as the prototype client. Benchmark inference on the PC with speech processing on the Pi. See [hosting options](ARCHITECTURE.md#hosting-options-not-decided) for continuous operation. Model compatibility and performance remain untested. Use compact quantized models for experimentation and evaluate resource contention with STT/TTS. Compare alternative placements after measuring the initial configuration. No infrastructure purchase authorized.
