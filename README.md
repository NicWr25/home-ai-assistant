# Home AI Assistant

A modular, voice-first physical AI assistant platform for two independent households. The first deployments are intended for the project owner and an older family member who wants an accessible alternative to interacting with a smartphone.

**Status** — Project Foundation is underway. The [first working version](docs/ROADMAP.md#first-working-version-on-the-mac) will start with a Spanish voice turn from a Swift terminal client on the Mac. The [prototype](docs/adr/0005-prototype-hosting.md) puts the backend and speech models on a Raspberry Pi 5 and our independent LLM service on a PC. The Mac and future ESP32-S3 clients will share one backend API.

## Product direction

- Two ESP32-S3 devices running the same firmware with independent identities, profiles and settings.
- Natural Spanish conversation, wake-word and button activation, and an animated face for device states. Both MVPs require internet and a reachable backend, including for alarm and reminder delivery.
- Voice access to live web search, alarms, reminders and calendars, then selective memory, home automation and music.
- Remote administration, with privacy boundaries between households.
- Replaceable local and remote AI providers, hybrid routing, and interchangeable text/audio conversation engines.
- An independent inference service developed alongside the voice assistant and selectable through the backend. Other providers remain supported.

Troko ([trokotec.com](https://www.trokotec.com)) is a product inspiration only; design original visuals, behavior, and implementation.

## Repository structure

We develop the components together in one repository so we can review changes across the system. We plan to move components into separate repositories as they mature. Each component therefore owns its dependencies, configuration, tests and build instructions, and communicates with other components through documented APIs.

We add directories as work on each part of the monorepo begins.

```text
home-ai-assistant/
├── admin-web/      # Web administration panel
├── backend/        # Shared backend for voice clients and administration
├── clients/
│   ├── esp32/      # ESP32-S3 firmware
│   └── macos/      # Swift voice client for macOS
├── inference/      # Independent LLM inference service
├── infra/          # Infrastructure and deployment configuration
├── tests/          # Cross-component integration and end-to-end tests
├── docs/           # Project documentation and architecture decisions
└── .github/        # GitHub workflows and repository configuration
```

Place tests directly in `tests/` at the narrowest level that covers what they exercise — a module, a component or the whole repository. See [test placement](docs/TESTING.md#test-placement) for examples and [selective CI](docs/TESTING.md#ci-foundation-project-foundation) for the checks that apply to each pull request.

## Local configuration

Configure each component independently. Document its settings in its own README. When using environment files, commit a component-level `.env.example` with safe defaults and blank credential fields. Use a local `.env` in that directory for development overrides. No component requires a root `.env`. Keep real secrets and household data outside the agent's workspace and environment under the [privacy rules](docs/SECURITY.md).

The root `.gitignore` covers shared exclusions such as local settings, credentials and runtime data. Keep language and framework rules in each component's `.gitignore`. The backend and inference service deliberately repeat Python rules so both retain them after a split. When extracting a component, carry over the applicable shared exclusions before adding local files.

For local Codex development, follow the [environment file protection setup](docs/SECURITY.md#codex-environment-file-protection) in each checkout.

## Development commands

The [root justfile](justfile) requires Git and [Just](https://just.systems/man/en/) 1.52.0 or newer for [default command listing](https://just.systems/man/en/listing-available-recipes.html). Tested with Just 1.60.0. On macOS, install it with `brew install just` and verify the version with `just --version`.

### Local secret scanning

Install [Gitleaks](https://github.com/gitleaks/gitleaks) (tested with 8.30.1). On macOS, run `brew install gitleaks`. From the repository root, review the [pre-commit hook](.githooks/pre-commit) and enable it once per clone. If you already use custom Git hooks, integrate the scan into your existing setup before changing the hooks path.

```sh
gitleaks version
git config --local core.hooksPath .githooks
git hook run pre-commit
```

Git runs the hook on each normal commit. It scans staged changes and blocks the commit on findings, missing Gitleaks or scanner errors. See [repository safeguards](docs/SECURITY.md#repository-safeguards) for handling findings and reviewing personal data.

### Commands

Run these commands from the repository root.

| Command | Purpose |
|---|---|
| `just` or `just --list` | List available recipes and their descriptions. |
| `just check` | Check local diffs, scan staged changes, validate documentation and test the CI logic. |
| `just check-tools` | Verify the CI versions of Just, Gitleaks and Python. |
| `just changes origin/main` | Preview checks selected by committed changes on the current branch. |
| `just check-pr origin/main` | Scan commits on the branch and check the diff against the merge base. |
| `just check-docs` | Check Markdown structure, local inline links and heading anchors in tracked files. |
| `just test-ci` | Test the change selection and documentation checks. |
| `just scan-secrets` | Run the pre-commit scan manually. |
| `just scan-secrets-history` | Scan commits reachable from all locally available refs, including remote-tracking branches. |
| `just check-diff` | Run `git diff --cached --check` and `git diff --check` to detect whitespace errors and conflict markers introduced by staged and unstaged changes. |

Use Python 3.13.5, Just 1.60.0 and Gitleaks 8.30.1 to reproduce CI. The Python checks use only the standard library. Stage new files before running `just check`. For a PR, fetch the base branch and run `just changes` and `just check-pr` with the base and optional head revision. Both default to `HEAD` for the head revision. See [selective CI](docs/TESTING.md#ci-foundation-project-foundation) for scope and limitations.

As each component gains development commands, add a local `justfile` and expose it as a [module](https://just.systems/man/en/modules.html) from the root. For example, a future `inference/justfile` could expose `just test` inside the component and `just inference test` from the root. Document the underlying native commands in the component README so it remains usable without Just.

## Dependencies

Declare all dependencies in each component's own manifests and document system prerequisites in its README. From a standalone copy of the component, developers must be able to install dependencies without files from the repository root or sibling components.

## Tool versions

Each component manages its toolchain with its ecosystem's native tools. Commit version declarations and applicable dependency lockfiles in the component directory so they travel with it if it moves to another repository. The root tracks versions only for shared tools such as Just. No universal version manager is required.

For example, each Python component will pin its development interpreter in `.python-version`, declare supported Python versions and the required uv version in `pyproject.toml`, and commit its own `uv.lock`.

CI reads the same version declarations as local development. Make upgrades explicit, update affected lockfiles and verify the component's checks from a clean checkout before merging.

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
| [CI failure test](docs/intentional-missing-link.md) | Temporary broken link for PR #11 |

## Getting started

Start with the [family priorities](docs/PRODUCT.md#family-priorities), then review the [work areas](docs/ROADMAP.md#work-areas) and [open decisions](docs/OPEN_DECISIONS.md). Build and run instructions will follow implementation.

This repository is public. Code and documentation are in English. Both devices use Spanish exclusively for voice interaction, with a preference for Rioplatense Spanish. No real household data belongs in the repository.
