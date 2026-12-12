# Pose and Expression Rules
Document ID: VINI-MOT-STATE-RULES-001 | Version 1.0 | TAHAP 26 STEP 5

## Resolution and state
Resolve exact Visual Asset IDs using STEP 3 registers and verify SHA-256 before rendering. Use one character state at each frame; full-body pose OR standalone close-up, never both as one composite. Preserve original alpha and aspect. A state occupies a half-open integer interval [start,end), at 30 fps. At the exclusive end of project there is no frame. Never infer walking cycle, limb animation, or lip sync from stills. Use STEP 4 eligible presets unchanged; expression tracks static only. No automatic crossfade or morph. Same asset holds without transition.

## Transitions
Use hard cuts (zero extra frames). All 72 distinct directed pose pairs and 20 distinct directed expression pairs are candidates at scene boundaries. Standing-to-standing and closeup-to-closeup may also be proposed as an in-scene static cut, only when both adjoining states have no motion clips (conservative static-only policy), slot/alignment are identical, and the cut is explicitly planned. Require explicit human review of continuity and instructional purpose. Other groups (seated, walking_single, celebrating_airborne) and full-body/close-up representation changes require scene boundary and explicit reframe; no automatic insertion. Do not use these as approval or auto-assign shots.

## Alignment
Default follows STEP 2 centered contain; existing TEST-006 STEP 4 geometry untouched. Optional group common-visible-height mode: for slot pixels (X,Y,W,H), group max aspect r, choose h=min(H,W/r), w=assetAspect*h. Standing uses common bottom center (X+W/2,Y+H); expressions common center (X+W/2,Y+H/2). Compute source crop from alpha>0 bounds; transform pivot from fitted rect and original UV. Other groups use separate framing and never imply equal anatomical height. Review head, feet, ground contact, prop position, sharpness and safe area; geometric alignment is not anatomical alignment. Flag any source magnification >1. Never alter original pixels or create derivatives automatically.

## Pause and audio
Preserve six scenes, six narration windows and all STEP 4 clips in pilot. No switch at or inside protected pause [1050,1200), no active motion and no audio. Same state across pause start. Scene 006 at frame 1200 is allowed. No expression is inserted into pilot. Audio actual unavailable, SFX and music disabled. Release BLOCKED. Cloud not enabled, no local installation required.

## Reference evaluator limitation
STEP 5 reference sampler supports only identity-start and identity-return motion clips (including pilot Idle and Celebrate). Enter, Exit, Move and Pop remain STEP 4 presets; combining them with state transitions requires explicit visibility and terminal-state handling in STEP 9. Reject unsupported combinations, never reset them silently. Validate before sampling.
