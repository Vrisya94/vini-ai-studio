# VINI AI STUDIO — Audio Integration Rules

- Document ID: VINI-AUD-INTEGRATION-001
- Version: 1.0
- Stage: TAHAP 25 — STEP 7
- Status: Proposed documentation; no source clearance or actual audio approval.

## 1. Contract
A voice profile defines intended identity, not actual licensed voice. Match `voice_id`, `audio_id`, `version`, `language`, project and scene ID. Use actual visual IDs from the storyboard and the existing Master Visual Asset Index. Do not edit the 282 PNG baseline or the existing index. The future `05-audio/audio-asset-index.json` stores approved variants and traceable rights records; this step does not create that index.

## 2. Release gate (manual now)
- Rights record exists, linked asset/version/variant matches; license status Cleared, evidence verified, current review and conditions met.
- Required permissions explicitly Allowed for intended actions; local production and editing as applicable, sync_with_visuals for video, finished_product_distribution for release, commercial_use if commercial, repository_storage for audio stored in GitHub, skill_package_distribution for audio packaged in a Skill, third_party_ai_processing for external AI processing. Check each separately; no assumption that an export is redistributable.
- Audio status Approved only after actual AQC and relevant VQC, dated owner review and verified file metadata/hash. Missing or disputed data blocks final use.
- Do not use provider-specific API, credentials, private media, or clone any identifiable voice. No automatic authorization by this document or inspector.

## 3. TEST-006 timing
Use `06-audio-production/templates/audio-production-plan.json` as a planned timing contract, derived from the approved static storyboard. Keep scene starts and ends unchanged until an explicit revised version. Each clip includes leading/trailing silence in measured duration. Place its beginning at the planned narration start; actual end = start + duration. Require actual end <= planned narration end; otherwise block assembly and revise script/timeline with approval. Scene 5 must leave 35–40 s silent for the response; no speech or distracting cue there. No overlapping narration or accidental answer reveal. Preserve SFX/music cue space. Never accelerate unnaturally to fit.

## 4. Future subtitle/video contract
Subtitle timing uses actual aligned speech, not estimated timing alone; SRT must be ordered and non-overlapping. Animation, mixing and MP4 rendering require separate implemented tools and tests in TAHAP 26–27. Audio Ready Edition may accept approved files as inputs only where permissions and runtime permit. A Skill is not a TTS API and cannot guarantee local program or renderer availability. Never report an MP4 or audio file that has not actually been produced. No external AI upload is required by STEP 7.

## 5. Related documents
[Workflow](external-audio-workflow.md) · [Import](audio-import-rules.md) · [Rights](audio-rights-policy.md) · [Style](voice-style-guide.md) · [QC](06-audio-production/quality-control/voice-quality-checklist.md).
