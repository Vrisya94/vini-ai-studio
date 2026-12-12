# Character Motion Rules
Document ID: VINI-MOT-CHAR-RULES-001 | Version 1.0 | TAHAP 26 STEP 4

## Transform contract
Inherit [STEP 2 standards](../animation-standards.md) and [STEP 3 geometry](../motion-asset-preparation.md). Resolve exact visual ID through the master index, verify source SHA-256, use alpha>0 crop in memory, contain-fit uniformly in normalized slot. Pivot is the provisional per-asset visible-bounds coordinate, not the PNG center. Scale and clockwise rotation around that pivot, then translate in normalized canvas units, then camera. Do not mirror, stretch, or rewrite PNG. All presets use full-body sprite only. No independent limb, face overlay, rig, or lip sync.

## Keyframe contract
30 FPS, integer local keyframe frames 0..N, strictly increasing. Clip occupies [start,start+N), so N is terminal control state and not an extra exported frame. Sample by absolute scene frame minus clip start. Interpolate all four properties using left key's easing. `linear` = u; `smoothstep` = u*u*(3-2*u); `ease_in_quad` = u*u; `ease_out_quad` = 1-(1-u)^2. Last easing null. Loop uses local_frame modulo N; the start and terminal states must match. Once clamps to terminal for t>=N; no implicit return to identity. Preserve endpoint continuity if chaining clips; explicit static identity only after identity-ending clips. Before a clip, preserve intended prior pose, or hide an entering sprite; do not use a negative time to wrap loops. No concurrent presets on one track in v1.

## Eligibility and visual review
Use [mapping](kaysan-motion-mapping.json) as conservative subset of STEP 3 candidate operations. Reading and sitting and transparent master use static identity in this revision; expression swapping is STEP 5. No preset implies approval. Review contact, clipping, identity, caption separation, and asset sharpness. Idle is at most 0.8% canvas-height translation; bounce max 4.5%; sway ±3 degrees; pop starts 85% scale/opacity 0; celebration two small bounces. No repeated startling or flashing effects. Use static identity for reduced-motion fallback, with explicit visibility schedule for enter/exit. For instructional stills, use the default identity pose without cycling. Do not hide or move correct answer into view during response pause.

## Framing and transitions
Entry/exit offsets ±1.1 canvas widths are defined for identity-camera, contained in-canvas slots only. Offscreen clipping during intentional entry/exit allowed; verify start/end fully offscreen as appropriate; check path does not obstruct educational content. Other motion must stay within safe area including transformed bounds. Horizontal move is a slide, not natural walking. Offset +0.08 is a proposed rightward move; if invalid for a slot, choose a reviewed version/slot or static fallback. Do not silently clamp motion or exceed safe area. Camera interaction needs separate QC. Pose swaps and anchor alignment are later work.

## Execution and pilot
See [pilot](TEST-006-character-motion-plan.json). Six scene boundaries and narration windows unchanged, protected pause [1050,1200) entirely static and silent; SFX/music disabled. Motion does not enable audio. Source and math checks do not certify visual alignment or runtime rendering. Cloud disabled, no credentials, no service signup, no MacBook installation. All presets Pending and release BLOCKED.
