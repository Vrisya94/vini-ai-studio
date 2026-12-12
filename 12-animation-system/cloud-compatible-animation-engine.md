# Cloud-Compatible Animation Engine v1.0
VINI-MOT-ENGINE-001 | TAHAP 26 STEP 12

This delta implements actual silent RGB PNG rendering using the original 282-asset library. It supersedes only the "future engine" implementation note in `09-animation-engine/README.md`; do not overwrite that historical file. It does not change any visual, audio, motion or template index. All releases remain BLOCKED. No network calls, provider activation, TTS, audio mixing, MP4, automatic publishing or local MacBook installation.

## Supported input
- Fixed TEST-006 synchronized plan from STEP 10, checked for exact equality and validated via STEP 9/10. Supports the six scenes, sprite transforms, reveal visibility, zoom/hold, hard cuts and closing fade.
- STEP 11 generated plan: the draft plan must exactly reproduce the deterministic compiler from its embedded brief; geometry QC is rerun. All eight template profiles tested. Static camera, Idle/Pulse, Hard Cut; title/body text only. The separate transition processor implements all eight transition presets on RGB buffers, tested synthetically. Two-world effects are not wired into either production schema and are rejected by the production frame renderer. Pan/Focus are not present in tested project schedules; camera affine supports a valid supplied camera state but no new schedule authoring.
- 960x540 Lite default for pilot, 1280x720 Standard and 1920x1080 Full HD. Higher resolution does not add source detail. STEP11 plan's profile used unless explicitly overridden for preview.

## Run boundary
Use only an eligible, authorized environment with a trusted, complete, read-only repository snapshot and compatible Python/Pillow. The tested runtime was Python 3.13.5 and Pillow 12.3.0 on Linux; MacBook and any named cloud provider are untested. No dependency installation is necessary on the owner's MacBook. See engine architecture and cloud execution rules. The delta alone is not standalone.

## Workflow
1. Pin source snapshot and confirm access rights. Verify 177 source checksums (174 STEP 1–11 files and three index/rights documents). STEP 9–11 also apply their own dependency checks.
2. Validate plan, resolve absolute frame, load only referenced PNGs with exact ID/path/hash and alpha bounds. Compose world layers, camera, screen text, transition.
3. Generate at most 120 selected frames per job to a new output folder outside repository. Review the report, checksums and visual output. No file overwrites.
4. STEP 13 will expand quality control; STEP 14 will perform the full pilot rendering exercise; final audio/video production is not included in STEP 12.

Actual sample output is a draft image, not approved content. Text uses a runtime-supplied font with documented hash, no embedded font. Draft subtitle tracks are not drawn. Protected pause compares static visual state; actual mixed audio silence cannot be verified because there is no audio track. See step12-package-validation.json for observed test scope and limits.
