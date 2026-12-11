# VINI AI STUDIO — Kaysan / CHAR-001

- Version: 1.0
- Stage: TAHAP 25 — STEP 4
- Repository path: `05-audio/01-voice-library/VOICE-001-KAYSAN/`
- Status: Initialized — documentation only
- Planned development: STEP 5, STEP 8–9

## Purpose

VOICE-001; bahasa id-ID, en-US direncanakan. Gunakan pengisi suara dewasa berizin atau suara sintetis berlisensi; tanpa kloning suara anak atau identitas seseorang.

## Planned contents

Spesifikasi identitas suara, sampel uji yang disetujui, dan referensi izin.

## Storage and production rules

- `master/` and `distribution/` are deferred until approved audio is available; no empty asset directories or dummy audio files are created now.
- Master target: WAV PCM 48 kHz / 24-bit; mono speech, stereo music when appropriate, mono/stereo SFX. Distribution files use separate hashes and link to their masters.
- Record actual audio ID, version, variant, measured duration, byte size, SHA-256 and rights reference. Never invent missing metadata.
- Store only approved, rights-cleared audio variants here when repository storage is explicitly allowed. Keep raw sources, unapproved takes and private evidence outside GitHub in protected storage.

## Governing documents

- [Audio Architecture](../../audio-architecture.md)
- [Audio Format Standard](../../audio-format-standard.md)
- [Audio Rights & License Policy](../../audio-rights-policy.md)
- [Audio Rights Register](../../audio-rights-register.json)
- [License Metadata Template](../../audio-license-metadata-template.json)

## STEP 4 acceptance

This README establishes the folder only. No audio is produced, licensed, validated or approved by this file. Do not modify the six existing root documents. Later release requires Approved production status, Cleared rights for the intended scope, verified evidence, applicable conditions and owner acceptance.
