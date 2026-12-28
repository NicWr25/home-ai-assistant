# ADR 0011 — Use reproducible builds and selective containers

**Status:** Accepted direction, 2026-12-28.

**Context.** The repository spans native clients, Python services and embedded firmware. Developers and CI need repeatable checks without paid APIs or attached devices.

**Decision.** Manage Python dependencies with uv. Use pytest, Ruff for linting and formatting, Pyright for type checking and GitHub Actions for CI. Use Docker for portable services and dependencies. Build ESP32-S3 firmware in C++ with ESP-IDF, integrated FreeRTOS, CMake and Ninja via `idf.py`. Use Unity with CTest on the host and ESP-IDF Unity on the board.

**Alternatives.** Manual environment setup is harder to reproduce. Containerizing every component would complicate native audio and accelerator access. Arduino adds an abstraction above the chosen firmware APIs.

**Consequences.** Keep the Mac client native. Verify Linux ARM64 support for Pi images and PC accelerator compatibility before deployment. Keep secrets and persistent data outside images. Exact versions, CI jobs and inference packaging remain implementation decisions.

**Validation.** Reproduce checks from a clean checkout, build for the selected targets and test persistence across service recreation. Keep live APIs and board tests opt-in. RNF-08, RNF-15 and AT-14.
