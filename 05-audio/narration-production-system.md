# VINI AI STUDIO — Narration Production System

- Document ID: VINI-AUD-NAR-SYS-001
- Version: 1.0
- Stage: TAHAP 25 — STEP 10
- Status: Planning implementation; no approved audio; release BLOCKED.

## 1. Scope
Four groups, 34 planned clips: NAR-001 storybook (6), NAR-002 fixed storyboard (6), NAR-003 presentation (8), NAR-004 interactive game (14: four events and ten prompts). No provider API, credentials, TTS, animation or rendering. Authorized local files only. No identifiable child voice or unauthorized imitation. Provider eligibility and actual usage permissions remain mandatory; no account access is needed.

## 2. Sources and roles
Storybook text is verbatim from TEST-004 v1.1 story-plan.json; page IDs newly assigned. TEST-006 timing and text are preserved exactly from STEP 7, whose original storyboard hash matches. TEST-007 and TEST-005 scripts are new proposals based on their source plans; review before recording. Use VOICE-002 for storybook/presentation, VOICE-001 for storyboard, VOICE-004 for game. VOICE-003 remains available for future English narration. English words in NAR-003 require bilingual listening review. Source hashes are provenance, not audio approvals.

## 3. Production workflow
Approve script and rights before production. Import authorized audio under STEP 7 rules, retain original separately, create master only with editing permission. WAV PCM 48 kHz / 24-bit / mono is the voice master target. Register actual file metadata and SHA-256, run STEP 9 QC, review transcript and voice quality, then align actual speech. Keep source, master and distribution variants distinct. Do not add private recordings, consent evidence, or pending audio to GitHub. Proposed master path: 02-narration/<category>/master/<planned_master_filename>; create only when approved for repository storage; otherwise keep local reference. No audio exists in this package.

## 4. Timing and subtitle
NAR-002: fixed 45 s. Place full clip including edge silence at planned narration start; duration must fit window. Preserve 35–40 s response pause in SCENE-005; no speech or distracting cues. No overlap. Other groups use page, slide or event triggers; no invented global time. Slides 5 and 6 wait for learner, game feedback only after choice; cancel stale prompt on state change. SRT template is PLAN ONLY; do not publish. Actual subtitle cues require listened/aligned speech boundaries, readable line breaks, language review and non-overlap. The planner exports DRAFT clip-span SRT, not word alignment. Never use a simulated report as evidence. If clip exceeds window revise text or timeline with approval, not forced speed.

## 5. Local sync planner
Open [narration-sync-planner.html](06-audio-production/scripts/narration-sync-planner.html) in Chrome via Finder. Enter duration measured independently or load matching STEP 9 QC report per scene. Report import checks ID/version/name/master/format and finite duration; it does not verify actual file bytes, rights or report authenticity. Manual numbers are simulation only. Export planning JSON anytime after evaluation; draft SRT only if all six durations fit. No actual audio playback or video rendering. All outputs BLOCKED for release until STEP 13 index and full human approval. No network or storage. Keep exports local.

## 6. Acceptance
Upload only new files. STEP 7 and STEP 9 MacBook runtime NOT_RUN per owner. Follow [test plan](07-audio-testing/runtime-tests/step10-narration-test-plan.md). Do not mark actual voice/audio or runtime approved on documentation acceptance. STEP 11 may proceed as planning.

## References
- [Narration register](02-narration/narration-register.json)
- [Scene map](02-narration/storyboard/scene-audio-mapping.json)
- [STEP 7 plan](06-audio-production/templates/audio-production-plan.json)
- [STEP 9 QC](audio-quality-control-system.md)
- [Rights policy](audio-rights-policy.md)
- [Voice style](voice-style-guide.md)
