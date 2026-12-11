# VINI AI STUDIO — Narration Library

- Version: 1.0
- Stage: TAHAP 25 — STEP 4
- Repository path: `05-audio/02-narration/`
- Status: Initialized — documentation only
- Planned development: STEP 10

## Purpose

Narasi per halaman, slide, instruksi permainan atau scene; bukan satu rekaman tanpa pembagian.

## Planned contents

Lihat fungsi subfolder di bawah.

| Subfolder | Purpose |
|---|---|
| [storybook](storybook/README.md) | Storybook Narration |
| [educational-lessons](educational-lessons/README.md) | Educational Lessons |
| [storyboard](storyboard/README.md) | Storyboard Narration |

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
