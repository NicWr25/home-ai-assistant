# Home AI Assistant

A modular, voice-first physical AI assistant platform for two independent households. The first deployments are intended for the project owner and an older family member who wants an accessible alternative to interacting with a smartphone.

**Status** — Planning and documentation only. The [first working version](docs/ROADMAP.md#first-working-version-on-the-mac) will start with a Spanish voice turn from a Swift terminal client on the Mac. The [prototype](docs/adr/0005-prototype-hosting.md) puts the backend and speech models on a Raspberry Pi 5 and our independent LLM service on a PC. The Mac and future ESP32-S3 clients will share one backend API.

## Product direction

- Two ESP32-S3 devices running the same firmware with independent identities, profiles and settings.
- Natural Spanish conversation, wake-word and button activation, and an animated face for device states. Both MVPs require internet and a reachable backend, including for alarm and reminder delivery.
- Voice access to live web search, alarms, reminders and calendars, then selective memory, home automation and music.
- Remote administration, with privacy boundaries between households.
- Replaceable local and remote AI providers, hybrid routing, and interchangeable text/audio conversation engines.
- An independent inference service developed alongside the voice assistant and selectable through the backend. Other providers remain supported.

Troko ([trokotec.com](https://www.trokotec.com)) is a product inspiration only; design original visuals, behavior, and implementation.

## Documentation map

| File | Purpose |
|---|---|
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

Start with the [family priorities](docs/PRODUCT.md#family-priorities), then review the [work areas](docs/ROADMAP.md#work-areas) and [open decisions](docs/OPEN_DECISIONS.md). Build and run instructions will follow implementation.

This repository is public. Code and documentation are in English. Both devices use Spanish exclusively for voice interaction, with a preference for Rioplatense Spanish. No real household data belongs in the repository.
