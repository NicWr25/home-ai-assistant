# Home AI Assistant

A modular, voice-first physical AI assistant platform for two independent households. The first deployments are intended for the project owner and an older family member who wants an accessible alternative to interacting with a smartphone.

**Status** — Pre-M0 planning. This project currently contains documentation only. The capabilities below are targets.

## Product direction

- Two ESP32-S3 devices running the same firmware with independent identities, profiles and settings.
- Natural Spanish conversation, wake-word and button activation, and an animated face for device states. Both MVPs require internet and a reachable backend, including for alarm and reminder delivery.
- Voice access to live web search, alarms, reminders and calendars, then selective memory, home automation and music.
- Remote administration, with privacy boundaries between households.
- Replaceable local and remote AI providers, hybrid routing, and interchangeable text/audio conversation engines.
- An independent custom model-serving service as an engineering and learning milestone; not a prerequisite for a usable assistant.

Troko ([trokotec.com](https://www.trokotec.com)) is a product inspiration only; design original visuals, behavior, and implementation.

## Documentation map

| File | Purpose |
|---|---|
| [PROJECT_HANDOFF.md](PROJECT_HANDOFF.md) | Starting instructions for Codex, scope and project state |
| [AGENTS.md](AGENTS.md) | Persistent contributor and coding-agent rules |
| [docs/PRODUCT.md](docs/PRODUCT.md) | Vision, users, scope, experience and product decisions |
| [docs/REQUIREMENTS.md](docs/REQUIREMENTS.md) | Traceable requirements and acceptance criteria |
| [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) | Logical components, boundaries, protocols and deployment options |
| [docs/HARDWARE.md](docs/HARDWARE.md) | Inventory, verification and bring-up strategy |
| [docs/AI.md](docs/AI.md) | Conversation engines, provider adapters, model routing, memory and tools |
| [docs/INFERENCE.md](docs/INFERENCE.md) | Independent custom inference service and benchmarking |
| [docs/SECURITY.md](docs/SECURITY.md) | Security, data governance and accessibility safeguards |
| [docs/TESTING.md](docs/TESTING.md) | Test strategy and AI evaluation |
| [docs/ROADMAP.md](docs/ROADMAP.md) | Milestones, exit criteria and project management |
| [docs/OPEN_DECISIONS.md](docs/OPEN_DECISIONS.md) | Unresolved decisions and validation experiments |
| [docs/adr/](docs/adr/) | Architecture decision records |

## Getting started

Start with the [family priorities](docs/PRODUCT.md#family-priorities), then review the [roadmap](docs/ROADMAP.md) and [open decisions](docs/OPEN_DECISIONS.md). Build and run instructions will follow implementation.

The intended repository is public and named `home-ai-assistant`. Code and documentation are in English. Both devices use Spanish exclusively for voice interaction, with a preference for Rioplatense Spanish. No real household data belongs in the repository.
