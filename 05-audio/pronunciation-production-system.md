# VINI AI STUDIO — Pronunciation Production System

- Document ID: VINI-AUD-PRON-SYS-001
- Version: 1.0
- Stage: TAHAP 25 — STEP 11
- Status: Proposed documentation; audio not produced

## 1. Scope and audit

Master Visual Asset Index v1.0 in FULL EDITION v2.0 contains 282 PNGs. 253 PNGs are educational graphics or props. Grouping by the exact collection ID and concept ID yields 162 concepts; 91 additional PNGs are visual variants. All source PNG hashes match the packaged index. Character (20) and background (9) are excluded. The previous estimate of 362 clips is superseded by 324 planned clips (162 id-ID + 162 en-US), not completed audio. Live GitHub has not been checked.

| Category | PNG | Concepts | Planned audio |
|---|---:|---:|---:|
| alphabet | 26 | 26 | 52 |
| numbers | 21 | 21 | 42 |
| colors | 12 | 12 | 24 |
| shapes | 12 | 12 | 24 |
| fruits | 20 | 10 | 20 |
| vegetables | 18 | 9 | 18 |
| animals | 102 | 51 | 102 |
| plants | 18 | 9 | 18 |
| props | 24 | 12 | 24 |

## 2. Voice and language

VOICE-002 for id-ID; VOICE-003 for en-US. No active provider binding. Keep exact indexed labels for vocabulary; letter names and cardinal number readings are proposed spoken forms, not phonics. Distinguish color Orange (Jingga) from fruit Orange (Jeruk) by concept ID. Keep separate Audio IDs even where spoken forms match. Review pronunciation, e.g. English Z uses the en-US letter name, before production. No cloning or personal recordings. Audio must be independently authorized for its intended use; external provider restrictions apply. No service connection, credentials, or synthesis in this package.

## 3. Register and lookup

Use [Pronunciation Register](03-pronunciation/pronunciation-register.json) as canonical records and [Audio ID Mapping](03-pronunciation/pronunciation-audio-id-mapping.json) for exact asset ID to concept to language lookup. Use `AUD-PRON-ANIMAL-CAT-ID` for Indonesian cat, `AUD-PRON-ANIMAL-CAT-EN` for English, both shared by visual variants. Language queues are derived snapshots, not separate approvals. Refresh them from the register on revisions; preserve stable IDs and version changed content. Paths are relative to 05-audio unless noted; only plan master/distribution paths until approved files exist. Never fabricate checksums or durations.

## 4. Production and QC

1. Verify concept, transcript, voice profile and intended scope with the owner; all language review is Pending.
2. Verify permissions under the [Audio Rights Policy](audio-rights-policy.md) before importing authorized external audio. No account/service setup is required or included.
3. Keep original source private; one spoken concept per clip, no filler, no music. Use 0.10–0.25 s edge silence as a flexible starting point. Avoid cutting phonemes.
4. Follow [Audio Format Standard](audio-format-standard.md): master WAV PCM 48 kHz / 24-bit / mono; MP3 distribution target 128 kbps mono. Record actual measurements. Upsampling does not improve original quality. Short clip loudness needs listening comparison, not forced LUFS.
5. Use [Audio QC System](audio-quality-control-system.md) and [Voice Quality Checklist](06-audio-production/quality-control/voice-quality-checklist.md). STEP 9 validator embeds only the original 30 IDs; new pronunciation IDs are not selectable there. Technical nonproduction checks can be performed separately, but are not asset-bound QC or release approval. Update ID-aware validator with master index in a later step.
6. Rights register, listening/educational review, technical evidence, exact file hash, scope and owner approval are required. Release remains BLOCKED for all planned entries. Index integration is STEP 13 on revised roadmap.

## 5. Local explorer

Open [Pronunciation Explorer](06-audio-production/scripts/pronunciation-explorer.html) with Chrome from Finder. It includes a read-only snapshot of 324 planned entries. Search and filter, then export a draft JSON of visible entries. It never generates, uploads, plays or approves audio. No file input needed. For production always use the canonical register and verified audio metadata, not the snapshot export.

## 6. Acceptance

Confirm 9 new files, 162 concepts, 324 audio records, 253 exact visual mappings and no overwrites. Optional local explorer test: filter Indonesian + animals, expect 51 rows; search Kucing, expect one result, export JSON. All audio and MacBook runtime remain untested until actual evidence is supplied. Previous STEP 7, 9 and 10 runtime tests NOT_RUN per owner reports. See [test plan](07-audio-testing/runtime-tests/step11-pronunciation-test-plan.md).
