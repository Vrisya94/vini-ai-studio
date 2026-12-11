# VINI AI STUDIO — Sound Effects & Background Music Library

- Document ID: VINI-AUD-SFX-MUS-SYS-001
- Version: 1.0
- Stage: TAHAP 25 — STEP 12
- Status: Planned library; documentation only

## 1. Scope
16 original or appropriately licensed sound effects across interface, feedback, transitions and environment (four each), plus six original or appropriately licensed instrumental music tracks. This follows STEP 4 folder purposes. All 22 IDs are planned; no audio is supplied, no license or provider is activated, no audio is approved. No changes to previously approved documents or visual assets.

## 2. Registers and identity
Use [Sound Effects Register](04-sound-effects/sound-effects-register.json) and [Music Register](05-background-music/music-register.json) as canonical records. Category `sfx` or `music`; language, voice_id and transcript null because there is no spoken content. Stable Audio IDs, lowercase versioned filenames, separate master/distribution variants. Planned paths relative to 05-audio are reserved only; create master/distribution folders when assets are approved for storage. Actual duration, source, file hashes and rights remain unknown until measured and reviewed.

## 3. Production and mixing
Use the [production template](06-audio-production/templates/sfx-music-production-template.json) for an authorized source. Preserve original privately, measure and listen, edit only within scope, record exact variant and SHA-256. Follow [mixing rules](06-audio-production/quality-control/audio-mixing-rules.md) and [cue mapping](06-audio-production/templates/audio-cue-mapping.json). Do not overwrite approved masters. No unlicensed audio or sensitive evidence in the repository. Only register data is added here.

## 4. Pilot TEST-006
Retain 45-second storyboard and six speech windows from [Scene Audio Mapping](02-narration/storyboard/scene-audio-mapping.json). Three proposed SFX placements: start 0–0.4 s; page turn 5–5.4 s; sparkle ending 44.5–45 s. All disabled until actual approved cues exist. Optional Calm Reading music remains disabled. Keep 35–40 s response pause free of audio. Other project events use stable event keys, not question ordering.

## 5. Acceptance and next step
Review 16 SFX and 6 music records, all planned, 22 unique events, no fabricated approval or file metadata. Read [test plan](07-audio-testing/runtime-tests/step12-sfx-music-test-plan.md). STEP 13 integrates 24 voice + 34 narration + 324 pronunciation + 16 SFX + 6 music = 404 planned IDs, deduplicating any repeated source views. STEP 9 QC validator still covers only 30 IDs and a speech-master target; it must be extended with category-specific format/QC rules. No new runtime application or audio generation in STEP 12. Prior runtime checks STEP 7/9/10/11 are NOT_RUN on owner's MacBook according to owner confirmations. Final production and release remain blocked pending actual authorized files, QC, rights and index integration.

## References
- [Architecture](audio-architecture.md)
- [Audio Format Standard](audio-format-standard.md)
- [Audio Rights Policy](audio-rights-policy.md)
- [External Audio Import Rules](audio-import-rules.md)
- [Audio QC System](audio-quality-control-system.md)
