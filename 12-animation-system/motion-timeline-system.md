# Motion Timeline & Keyframe System
VINI-MOT-TIMELINE-001 | v1.0 | TAHAP 26 STEP 9

## Scope
Hybrid Cloud-Based Production. 36 indexed presets (10 character, 10 object, 8 camera, 8 transition); no preset bytes duplicated or changed. The fixed TEST-006 compiler unifies STEP 4–8 plans into a deterministic scene-local track model. The resolver can sample all 36 presets in isolation; the integrated evaluator supports only the original TEST-006 schedule, not arbitrary new productions. No cloud job, local installation, pixel rendering, audio synthesis or MP4 creation.

## Read order
`07-motion-timeline/master-motion-index.json` → `timeline-schema.json` → `TEST-006-unified-motion-plan.json` → `track-clip-system.md` → `motion-conflict-rules.md` → `keyframe-resolver.py` → `timeline-evaluator.py`. `source-snapshot.json` pins 123 earlier animation files and three master documents. `10-animation-testing/step09-package-validation.json` is development evidence, not a release authorization.

## Timing
30 fps, 1920×1080 design, 45 s, frames 0–1349. Six scenes, 33 visual/control tracks, seven timed motion clips, five zero-duration cuts, nine disabled audio cues (six narration, three optional SFX). [1050,1200) static and silent. Fade out [1335,1350), last frame fully cream #FFF4E0. Do not add frames, advance answers or activate sound.

## Output and next steps
The evaluator returns JSON render instructions with source path/SHA, virtual crop, fitted bounds, pivot, whole-sprite transform, camera projection, screen layers and transition instructions. No pixel frames. Actual text rendering, subtitle slot and speech alignment, generalized production scheduling, visual QC and cloud runtime are future work. Release BLOCKED. Original PNGs and 404 Audio IDs remain untouched.

## Usage (compatible development/server environment only)
From repository root, `python3 12-animation-system/07-motion-timeline/timeline-evaluator.py 270` prints a single frame. `python3 12-animation-system/07-motion-timeline/keyframe-resolver.py MOT-CAM-ZOOM-001 30` samples a preset. No network or output writes. For all-frame tests see STEP 9 test plan. Do not run on the constrained MacBook; upload files only. Cloud provider not enabled.
