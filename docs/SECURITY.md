# Security, Privacy and Safe Operation

Use this document to review the owner's initial design for each feature. Preserve agreed safeguards and distinguish them from candidate implementation details. Discuss unresolved choices when they become relevant and record the resulting decisions.

## Trust boundaries and threats
Two private households share application infrastructure. Treat devices, network packets, external web content, model responses, stored memory and integration results as untrusted at their respective boundaries. Threats include credential theft, device impersonation, cross-user leakage, prompt injection, accidental commands, replay/duplicate writes, unexpected recording, compromised update path and provider outages or unexpected spend.

| Concern | Safeguards and design considerations |
|---|---|
| Device authentication | Provision unique credentials, rotate/revoke, never share a fleet secret; verify TLS certificates and device identity. |
| Authorization | Server resolves profile from authenticated principal (not caller-supplied user ID); enforce resource-level permission on tools, memory, calendar, schedules, admin and sync. |
| Administrator | Remote administration authenticated with least privilege; separate provisioning/operational scopes from private content access. Prefer MFA where available; record administrative changes. Keep outage detection independent of the device and exclude private content from maintenance alerts. |
| Transport/storage | TLS for device/backend/provider traffic; protect local stored credentials; encrypt sensitive persistent data, manage secret rotation and backups. |
| Public repository | No real transcripts, audio, family names/contact details, calendars, Wi-Fi addresses, tokens, production endpoints or device credentials. Use synthetic fixtures and secret scanning. |
| Firmware | Evaluate secure boot, flash encryption and signed OTA, rollback and safe recovery before unattended deployment; verify actual board support. |
| Abuse and cost | Bound request sizes, audio buffers, token/session limits, concurrency, retries, rate and spending. Do not expose unsecured inference or admin ports to the internet. |
| External integration | Use official authorized APIs and minimum OAuth scopes; retain refresh credentials server-side, revoke and reauthorize safely. |

## Repository safeguards

Keep real configuration out of the agent's environment. Use blank credential fields in example files and synthetic calendar entries, audio and device data in tests.

Exclude local data from Git and [enable the pre-commit hook](../README.md#local-secret-scanning) in each clone. Review the staged diff for private content before committing. A calendar entry can reveal a household member's routine without matching a secret pattern. GitHub secret scanning and push protection cover supported patterns. Local hooks can be skipped.

To verify detection, use a disposable local repository with no remote and a synthetic value matching a supported provider format. Check that a clean commit succeeds, the synthetic finding blocks the next commit and neither output stream contains the value. Predictable sequences may go undetected.

### Codex environment file protection

The [owner-only rules](../AGENTS.md#owner-only-data-and-credentials) apply to every agent. For sandboxed Codex commands, the [permission profile template](../.codex/config.example.toml) extends the normal workspace profile and denies reads and writes to `.env` and `.env.*` throughout this checkout. Keep `.env.example` editable and free of secrets.

1. In a trusted checkout, copy the template to the Git-ignored `.codex/config.toml`. If local settings already exist, merge them carefully. Replace the placeholder with the absolute or home-relative path to this checkout. Anchor the rules to the repository so they cover sibling components even when Codex starts in a subdirectory. Repeat after moving the checkout or creating a worktree.
2. Start a fresh session and verify that `assistant-dev` is active. [Codex permission profiles](https://developers.openai.com/codex/permissions/) are in beta. An untrusted project, a different selected profile or legacy sandbox settings can prevent these rules from taking effect.
3. Before using real data, create a disposable folder with synthetic `.env`, `.env.local` and `.env.example` files. From the repository root, check that `codex sandbox -- cat <fixture>` and `codex sandbox -- touch <fixture>` fail with a permission error for the first two files and succeed for the template. Repeat the read checks from a sibling component. Template writes require a writable workspace. Verify `codex sandbox -- just check` succeeds.
4. Repeat the access checks directly in the intended agent session without elevation. A nested CLI sandbox can pass even when the surrounding session can access the files.

Only the owner should supply private values outside the agent environment. Do not approve escalated access to protected files. These rules govern sandboxed commands with this profile. They do not cover inherited environment variables, other tools or credentials exposed by a running service. Keep sensitive data outside the checkout if the active session cannot enforce the rules.

### Handling findings

- **Before committing**, remove the value from the file, stage the corrected version and rerun `just scan-secrets`. If the value is already in an unpublished commit, remove it from every affected commit before pushing. Verify with `just scan-secrets-history`.
- **After exposure**, revoke or rotate the credential at its provider immediately. Update affected services, review access logs for misuse and remove the value from code, logs and artifacts. For personal data or remaining sensitive history, restrict access and coordinate [GitHub cleanup](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository) with the owner before rewriting history. Never paste the value into a ticket or chat.
- **For a false positive**, have the owner verify the match privately. Prefer replacing the example with a blank field. If essential, document a narrowly scoped exception for the verified finding and confirm that other synthetic matches are still detected. Keep redaction enabled.

### Unattended scans

Use the same Gitleaks version and default rules in CI. A clean CI checkout has no staged changes. Fetch the full history and run `just scan-secrets-history` for a full scan. For a PR, use the trusted base and head commit IDs with `gitleaks git --log-opts="$BASE_SHA..$HEAD_SHA" --redact=100 --no-banner` after fetching both commits and their history. Fail the check on any nonzero exit. Keep raw diffs and unredacted reports out of CI logs and artifacts.

## Voice and data privacy
- Local wake detection; no ambient audio continually uploaded. Physical mic mute takes priority over software state and must be obvious to user.
- Provide notice and consent understandable to the intended user. Visiting people may speak near a shared device; device identity is not speaker verification. Resolve spoken access rules under OD-26 before enabling private calendar operations. A spoken confirmation verifies intent but cannot establish the identity of the speaker.
- Minimize audio retention; raw audio and full transcripts are not retained by default. Explicit opt-in for diagnostics, purpose limit and deletion; redact logs. Define approved retention windows and provider data policies prior to deployment.
- Selective memory is inspectable, correctable and deletable; prevent leakage via retrieval, backups or derived indexes. Do not automatically store sensitive information; ask confirmation or avoid it.
- Per-device local-only/remote permission policy applies to all stages including STT, TTS, prompt/context, inference and telemetry. No automatic cloud fallback unless permitted. Provider data terms and residence must be reviewed.
- No camera initially; later camera use requires separate hardware privacy design and consent. Never implement surveillance or silent monitoring.

## Tool safety
Read-only vs state-changing and sensitive tool policies must be explicit and enforced in application code. Resolve ambiguous time, target and recipient; confirmation must bind to exact action, expire and be single-use or idempotent. Calendar changes/deletions, messages and consequential home controls may require confirmation under policy. Reject unauthorized, invalid or maliciously generated operations. Avoid arbitrary tool expansion, financial purchases or high-risk household actuators unless explicitly scoped and separately validated. Never repeat external writes during retry/fallback; when state is ambiguous, query authoritative status instead. Provide accurate spoken completion/failure. Model must not override policy.

## Reliability and accessibility
This is a personal assistant, not an emergency response, medical alarm or safety-critical system. Important appointments and alerts should retain a reliable independent reminder channel when appropriate. Explain during setup that alarms and reminders may be missed if power, internet or backend service is unavailable. Review the local storage and encryption design before enabling RF-31. Ensure a manual stop/mute and accessible physical controls. For older-user installation require owner/user consent, clear operation, tested alarms, quiet-hour policy, volume bounds, safe power supply/enclosure, recovery plan and documented support process.

## Observability boundaries

The Pi and PC are separate processing destinations. Check the originating household policy before sending inference input or exporting telemetry. Restrict access to dashboards, logs and traces. Use synthetic conversations for debugging. Verify that automatic instrumentation and error paths omit sensitive content before enabling exports. Decide retention and forwarding under [OD-27](OPEN_DECISIONS.md).

## Review gates
Before public push: inspect files and history for personal data and secrets, review license/third-party assets. Before remote access: auth/TLS/isolation negative tests and documented credential recovery. Before using a provider: verify official capabilities, privacy and cost terms, opt-in and quotas. Before overnight/unattended deployment: test hardware safety, power, offline time, renewals, restart/reconnect and OTA recovery. No changes to real accounts or home devices during documentation preparation.
