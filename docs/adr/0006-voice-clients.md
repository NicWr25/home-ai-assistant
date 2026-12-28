# ADR 0006 — Detect activation locally and share backend speech providers

**Status:** Accepted direction, 2026-12-28.

**Context.** The Mac should exercise the Spanish voice flow before the physical devices are ready. The assistant must discard idle audio locally.

**Decision.** Use a Swift terminal client with AVAudioEngine for capture and playback, Vosk for a fixed Spanish activation phrase and Silero VAD for speech detection. The client infers the end of a turn from configurable silence after speech. Use ESP-SR WakeNet on ESP32-S3 and retain physical activation and hardware mute. The backend owns replaceable STT and TTS adapters, initially Whisper via whisper.cpp and Piper.

**Alternatives.** Push-to-talk alone would prevent hands-free testing. Client-side transcription and synthesis would duplicate provider integration. MLX Whisper would target the Mac instead of the selected Pi.

**Consequences.** Keep audio capture, wake detection and turn logic separate. Stream authorized audio and play responses progressively where supported. A pause can end a turn too soon. Defer adaptive turn detection and spoken interruption while preserving cancellation in the contract. The firmware VAD, thresholds, Whisper weights and Piper voice remain open.

**Validation.** Use synthetic Spanish speech with pauses, background noise and silence. Check false and missed activations, word clipping, end-of-turn delay and absence of idle audio on the network. Verify physical mute separately. RF-01–07, RF-16, RNF-13, AT-01, AT-02 and AT-07.
