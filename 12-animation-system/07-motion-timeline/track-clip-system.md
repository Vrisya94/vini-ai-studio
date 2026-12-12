# Track & Clip System
VINI-MOT-TRACK-001 | v1.0

## Timebase and hierarchy
Scene intervals and clip intervals are half-open [start_frame,end_frame_exclusive); the exclusive endpoint is a control time, not another exported frame. Every frame has exactly one scene. 30 FPS; integer project frame; seconds = frame/30. No accumulated wall-clock transforms. The 33 tracks are occurrences scoped to a scene, not 33 unique visual assets. Track and clip IDs are unique within this pilot. Order by z ascending then original array order.

## Track kinds
- background z0: one full-canvas source per scene, camera coverage mandatory.
- object z20: preserve original slots and contain fit; seven occurrences; one optional sprite clip per track. Sample first keyframe before clip, hold terminal after. Reveal group overrides opacity only on members that have no sprite clip.
- character z30: one original state per scene. Identity-return clips only; loop counts integral; after the clip use identity. Enter/exit/pop/move remain sampleable in isolation, not integrated in this fixed pilot.
- screen z40: original title text and box; no camera transform. No final subtitle slot; do not invent one.
- camera: one control track per scene, not drawable; before clip use base camera, after hold terminal, reset at new scene.
- reveal: group control, 2–6 unique member tracks, 30-frame steps; remain visible once revealed; no parallel sprite clip for members.
- transition: composition control, not drawable. Five cuts stored as instantaneous boundary events, closing fade stored as timed clip. No new duration.
- audio: separate disabled cue records with exact source metadata and frame-aligned planned windows, not measured audio.

## Evaluation order
Select scene → resolve active character/object state → group visibility → fit alpha crop, pivot, uniform scale, clockwise rotation, translation → camera (world) → transition composition → screen policy. For final fade apply effect to complete composed scene including screen. For cut present current scene only. General two-scene effect implementation is deferred; preset resolver returns numerical instructions.

All parameters use original STEP 2–8 semantics. `timeline-schema.json` defines structure for this fixed pilot. `validate_plan` enforces exact source projection, not just schema compliance. Changes require a new reviewed plan/version.
