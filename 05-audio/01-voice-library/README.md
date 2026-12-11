# VINI AI STUDIO — Voice Library

- Version: 1.0
- Stage: TAHAP 25 — STEP 4
- Repository path: `05-audio/01-voice-library/`
- Status: Initialized — documentation only
- Planned development: STEP 5, STEP 8–9

## Purpose

Identitas suara fiktif dan sampel suara yang telah disetujui.

## Planned contents

Lihat fungsi subfolder di bawah.

| Subfolder | Purpose |
|---|---|
| [VOICE-001-KAYSAN](VOICE-001-KAYSAN/README.md) | Kaysan / CHAR-001 |
| [VOICE-002-NARRATOR-ID](VOICE-002-NARRATOR-ID/README.md) | Indonesian Narrator |
| [VOICE-003-NARRATOR-EN](VOICE-003-NARRATOR-EN/README.md) | English Narrator |
| [VOICE-004-EDUCATIONAL-GUIDE](VOICE-004-EDUCATIONAL-GUIDE/README.md) | Educational Guide |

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
