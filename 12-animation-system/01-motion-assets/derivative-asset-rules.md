# Derivative Asset Rules
Document ID: VINI-MOT-DERIV-001 | Version 1.0 | TAHAP 26 STEP 3

## Preserve the source
The 282 source PNG files, their Visual Asset IDs, SHA-256 and source index remain immutable. STEP 3 writes metadata only. Never crop, resize, overwrite or replace an original PNG on GitHub. Do not alter the 404 planned Audio IDs. A changed source hash blocks reuse until explicitly reviewed.

## Virtual crop first
Use alpha > 0 bounding rectangle in memory (right/bottom exclusive). Include every semitransparent pixel; alpha >=128 is diagnostic only. Background and opaque reference use full rectangle. Preserve transparency, colors, aspect ratio and embedded labels. Avoid converting transparent source to JPEG. Fit the cropped rectangle uniformly into its slot. No need to save a cropped PNG.

## Physical derivatives (future, only with approval)
Reserve `12-animation-system/01-motion-assets/derivatives/` (not created in STEP 3). A derivative is separate and has a stable ID e.g. `DER-CHAR-001-POSE-001-CROP-001`, filename `der-char-001-pose-001-crop-001-v1.png`. Record source ID/path/version/SHA-256, operation, parameters (crop rectangle and/or scale), tool and version, output path, dimensions, alpha mode, output SHA-256, purpose, rights scope, owner review and visual QC. Do not invent derivative file hashes; status Pending until actual bytes and rights reviewed. Keep references linked to source. Full Master retains originals; Cloud Lite includes only task-required verified files if authorized, otherwise reports missing assets. Do not expose private repo or credentials. Cloud storage/processing must be authorized, with cost and retention reviewed before activation.

## Resize and pose alignment
Prefer no upscale or choose larger approved source where appropriate; source resolution does not improve from canvas size. If upscaling is needed, review edge quality and identity; record resampling. Do not automatically mirror characters, rotate labels away from reading orientation, recolor, generate limbs, split facial features or create visemes. Expression PNGs are standalone images, not face overlays. Different pose crops/scale may produce jumps; calibrate contact and relative size in STEP 5 before swapping. Sitting bottom anchor is geometric, not a verified seat/foot contact. No walking cycle, rig or lip sync implied. Render checks, rights and release remain pending.
