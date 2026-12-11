# VINI AI STUDIO — Sound Effects Library

- Version: 1.0
- Stage: TAHAP 25 — STEP 4
- Repository path: `05-audio/04-sound-effects/`
- Status: Initialized — documentation only
- Planned development: STEP 13

## Purpose

Efek suara original atau berlisensi yang lembut, dengan volume nyaman dan tidak menutupi narasi.

## Planned contents

Lihat fungsi subfolder di bawah.

| Subfolder | Purpose |
|---|---|
| [interface](interface/README.md) | Interface SFX |
| [feedback](feedback/README.md) | Learning Feedback SFX |
| [transitions](transitions/README.md) | Transition SFX |
| [environment](environment/README.md) | Environment SFX |

## Storage and production rules

- `master/` and `distribution/` are deferred until approved audio is available; no empty asset directories or dummy audio files are created now.
- Master target: WAV PCM 48 kHz / 24-bit; mono speech, stereo music when appropriate, mono/stereo SFX. Distribution files use separate hashes and link to their masters.
- Record actual audio ID, version, variant, measured duration, byte size, SHA-256 and rights reference. Never invent missing metadata.
- Store only approved, rights-cleared audio variants here when repository storage is explicitly allowed. Keep raw sources, unapproved takes and private evidence outside GitHub in protected storage.

## Governing documents

- [Audio Architecture](../audio-architecture.md)
- [Audio Format Standard](../audio-format-standard.md)
- [Audio Rights & License Policy](../audio-rights-policy.md)
- [Audio Rights Register](../audio-rights-register.json)
- [License Metadata Template](../audio-license-metadata-template.json)

## STEP 4 acceptance

This README establishes the folder only. No audio is produced, licensed, validated or approved by this file. Do not modify the six existing root documents. Later release requires Approved production status, Cleared rights for the intended scope, verified evidence, applicable conditions and owner acceptance.
