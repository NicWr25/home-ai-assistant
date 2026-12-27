# Product Definition

## Vision and users

Build an original voice-first physical AI assistant, inspired by Troko, that makes information and digital services accessible without memorizing commands or navigating phone interfaces. The project owner's device also acts as an engineering learning/test platform; the older family member's device emphasizes simple, predictable, accessible operation. Both use the same product and codebase, not separate forks.

| Goal | Meaning |
|---|---|
| Voice-first | Speak naturally, ask follow-up questions and receive audible answers |
| Accessible | Clear speech, adjustable volume, obvious state feedback and simple physical controls |
| Connectivity | Show connection loss and reconnect automatically. Explain the dependency on internet access during setup. |
| Independent | Data, permissions and identities separated by user/household |
| Adaptable | Swap models, providers and complete conversation engines without changing firmware |
| Learn and deliver | Give product delivery and learning equal weight (50/50). Focus learning on how AI components and model inference work together. |

## Professional portfolio

The owner wants to showcase the project on a professional profile. As features become usable, highlight the problem solved, design decisions and measured results in the README. Use synthetic examples for public demonstrations. Commercialization and support for external installations remain optional.

## Family priorities

After setup, the user should be able to complete three everyday tasks entirely by voice, without reaching for a phone.

- Ask general questions and search the web for current information.
- Set alarms and reminders.
- Check the calendar and add events.

The family MVP requires live web search (RF-18). Prioritize it over reminders and calendar management.

## Scope

**Mac prototype.** Use the Mac microphone and speakers to talk to the assistant in Spanish, ask follow-ups and interrupt replies. Run the everyday tasks above through the shared backend, including connected alerts. Integrate our own inference service as a selectable provider. See the [first demonstration](ROADMAP.md#first-working-version-on-the-mac).

**Physical prototype.** Connect the ESP32-S3 to the same API. Start with button activation, then verify wake-word activation, animated states, follow-ups and interruption on hardware. Measure natural voice interruption separately from explicit stop controls.

**Personal MVP.** Verify live search, alarms, reminders and Google Calendar on the physical device, together with volume controls and physical microphone mute. Both MVPs require internet access and a reachable backend. Alerts can be missed during an outage.

**Future offline operation (RF-31).** Defer all disconnected use, including commands, stored prompts, local scheduling and reminder playback. See [future offline operation](ARCHITECTURE.md#future-offline-operation).

**Family MVP.** Deliver the personal functions in both homes with independent identities, settings and accounts. Verify the family tasks and remote support before unattended use. The timing of a second calendar provider remains open under OD-09.

**Next:** persistent selective memory, home automation, music, recurring schedules and personalization.

**Family deployment.** The household user should need no routine technical maintenance. Recover automatically whenever possible. Alert the owner when intervention is needed and support remote diagnosis, configuration and recovery while preserving household privacy. Identify faults that require an on-site visit.

**Later:** official messaging integration (especially voice access to WhatsApp), camera/vision, and additional event/notifiable integrations. WhatsApp personal-inbox access is not assumed to be possible via a business API; verify official capabilities, consent, permissions and costs first. No unsupported personal-account automation.

**Not planned initially:** model training, custom GPU kernels, independent product forks, general surveillance, always-on cloud audio, unsolicited social conversations, emergency/medical monitoring, multi-user voice identification.

## Experience
- Spanish is the only supported spoken language on every client. Prefer Rioplatense vocabulary and pronunciation. Verify recognition with both intended speakers.
- Wake word or button starts a session; no repeated wake word within the active conversation. Provide clear listening/processing/speaking feedback and a way to end the session.
- Use the small display exclusively for an animated face whose expressions communicate device states. Use Troko as a style reference and design original artwork and animations. Speak answers, confirmations and instructions so everyday tasks require no reading.
- States: idle, listening, processing, speaking, offline, microphone muted, and recoverable error. Offline and muted may be flags alongside other states; do not rely on color alone.
- Notification events can play while idle according to configurable priority and quiet-hours rules (details pending). Proactivity is limited to configured events, not spontaneous conversation.
- Confirm ambiguous or sensitive actions aloud before execution; never claim successful changes before the service confirms.
- Show loss of connectivity through the animated face and retry automatically. Resume service without requiring technical steps.

## Example scenarios
| Request (Spanish) | Expected outcome |
|---|---|
| ¿Va a llover mañana? | Check a current forecast for the intended location or explain why it cannot be verified |
| ¿Por qué llueve? | Spoken explanation with follow-up allowed |
| Despertame mañana a las ocho | Alarm created after resolving date/time ambiguity |
| Recordame llamar a María a las cinco | Persistent reminder confirmed and delivered |
| ¿Qué tengo para mañana? | Authorized calendar events read aloud |
| Pasá la cita del martes al jueves | Correct event identified, ambiguity resolved, updated |
| Acordate de que prefiero el café sin azúcar | Eligible preference saved and later editable |
| Apagá las luces del dormitorio | Authorized home action, confirmed actual result |
| Poneme música de Gardel | Playback via permitted provider (future) |
| Mandale a Alex que venga a casa | Future: resolve recipient, confirm exact message, send through approved channel |

No calendar, email, messaging or home-control access is assumed until the corresponding integration is explicitly configured by the owner.
