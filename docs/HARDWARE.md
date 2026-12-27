# Hardware Inventory and Bring-Up

The owner confirmed purchasing all listed components needed to build two devices. Product identifiers and descriptions below come from supplied links, not a verified electrical inspection. Physical inspection of both sets of parts, board revisions and compatibility checks are pending. Do not wire peripherals based solely on this document.

| Component | Reference | Intended use |
|---|---|---|
| Hosyond ESP32-S3 WROOM-1 development board (N16R8 search variant) | [B0F5QCK6X5](https://www.amazon.com/dp/B0F5QCK6X5) | Wi-Fi, firmware, local audio and display |
| XIITIA 240 × 240 display | [B0DFWL5Q9F](https://www.amazon.com/dp/B0DFWL5Q9F) | Animated face for device states only. Presumed SPI/ST7789 class pending verification |
| EC Buying INMP441 omnidirectional I2S mic | [B0C1C64R8S](https://www.amazon.com/dp/B0C1C64R8S) | Digital audio capture |
| AKEYSRC MAX98357A I2S amplifier | [B0HBBN1B29](https://www.amazon.com/dp/B0HBBN1B29) | Digital input to speaker drive |
| Gikfun miniature full-range speaker | [B01LN8ONG4](https://www.amazon.com/dp/B01LN8ONG4) | Audible output; verify rated impedance and power |
| Breadboard | USD 6 | Bench prototype |
| Dupont wires | USD 6 | Bench prototype |
| Push buttons | USD 4 | Activation/control |
| USB-C cable | USD 6 | Power and programming as compatible |
| LED + resistor (optional) | USD 5 | Status indicator |
| Soldering kit | USD 22 | Final assembly |

Listed accessory price subtotal: USD 49, including optional LED; not a complete BOM or per-unit cost. Exact item counts and main component prices have not been recorded.

## Before powering

- Obtain actual board labels/photos, module variants, pinout and official datasheets. Confirm flash/PSRAM, peripheral pins, boot-strapping and USB-reserved pins. No final GPIO mapping yet.
- Verify voltage levels, supply/current budget, microphone and display interface specs, backlight requirements, I2S slot/sample configuration, amplifier output topology and speaker impedance/power. Do not connect a differential speaker output to ground unless the datasheet permits it.
- Plan regulated power supplies, wiring, common ground where appropriate, strain relief, decoupling/thermal and acoustic isolation. Verify suitable permanent supplies for both units. Do not use exposed breadboard wiring for unattended household deployment.
- Confirm sufficient storage/PSRAM for display, audio buffering, TLS, wake/VAD models and OTA partitions. Measure rather than assume.
- RF-16 remains an MVP requirement. The inventory lists push buttons, with no confirmed maintained switch or hardware latch. During Hardware Bring-up, verify the switch type and evaluate a maintained switch or equivalent hardware gate that stays muted through reboot and power cycling until physically released. Verify a clear indicator independent of application state.
- Enclosure, physical controls, microphone placement, speaker placement, sound quality and optional camera remain open.

## Bring-up steps (pending)

| Test | Evidence |
|---|---|
| Board boot, flashing, logs, PSRAM/flash check | Board revision, toolchain version, build/boot output |
| Display only | Color/rotation, stable frame updates, power and readability |
| Mic only | Known speech recording, sample rate/format, noise floor and clipping |
| Amplifier + speaker only | Safe electrical verification, clear test audio and bounded volume |
| Buttons and mute | Debounce, activation/stop, capture remains disabled after button release, reboot and power cycling until intentional unmute |
| Wi-Fi/TLS and fault tests | Reconnect after requested disconnect, memory and error metrics |
| Integrated audio/display | No peripheral conflicts, buffer overruns or unsafe temperatures |
| Local activation | Test Spanish wake detection and voice activity detection in representative environments. See [future offline commands](#future-offline-commands) for deferred work. |
| Duplex and acoustics | Evaluate speaker-to-mic echo; test interruption and distance, decide if push-to-stop is needed initially |

Do not assume far-field Alexa-grade pickup from one omnidirectional microphone. Enclosure acoustics, echo cancellation, wake reliability, and conversational interruption are explicit experiments. Record outcomes in docs or ADRs with sanitized logs and no private recordings. Build prototype A first, reproduce for B after successful bench checks and before two-device validation. Complete deployment checks for both units before unattended use.

## Future offline alerts

No battery-backed real-time clock (RTC) is listed. The connected MVP relies on backend scheduling. For RF-31, test time retention after total power loss without internet and evaluate a backed RTC or another trusted clock source. Sounding an alarm during a power cut would also require backup power for the device. Check available flash against the [reminder audio design](ARCHITECTURE.md#future-offline-operation).

## Future offline commands

OD-04 defers offline Spanish command recognition beyond the MVP. Wake detection only starts an interaction. [Espressif WakeNet](https://github.com/espressif/esp-sr) includes a Spanish wake phrase, while [MultiNet](https://docs.espressif.com/projects/esp-sr/en/latest/esp32s3/speech_command_recognition/README.html) documents English and Chinese commands.

If this feature becomes a priority, recheck native Spanish support first. Otherwise evaluate a small on-device keyword spotting (KWS) model for a few phrases such as “pará” and “subí el volumen”. Try an existing model before considering custom training with consented or licensed examples. Test on the ESP32-S3 with the network disconnected. Measure false triggers, missed commands, latency, RAM and flash use with both speakers, background noise and speaker playback. Keep physical controls available.
