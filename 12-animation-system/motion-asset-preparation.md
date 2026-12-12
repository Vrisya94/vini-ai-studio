# Motion Asset Preparation
Document ID: VINI-MOT-ASSET-PREP-001 | Version 1.0 | TAHAP 26 STEP 3

## Sources and scope
Uses full local v3.0 archive and STEP 2 animation standards. 282 original PNG files were decoded; size, mode, bytes, SHA-256 and alpha transparency matched the Master Visual Asset Index. Source metadata hashes match animation-config.json. No modification of original files, audio, or earlier steps. No live GitHub verification or runtime execution. This is geometry preparation, not approved animation.

## Lookup order
Use [Master Visual Asset Index](../10-asset-index/master-asset-index.json) to resolve asset ID and source bytes; [Motion Asset Register](01-motion-assets/motion-asset-register.json) to find metadata; [Alpha Bounds](01-motion-assets/alpha-bounds-index.json), [Anchor/Pivot](01-motion-assets/anchor-pivot-mapping.json), and [Eligibility](01-motion-assets/motion-eligibility.json) by the same exact asset_id. Verify SHA-256 on use; reject missing/mismatched bytes. See [Animation Standards](animation-standards.md) and [Derivative Rules](01-motion-assets/derivative-asset-rules.md). Source index is canonical, these are derived snapshots; rebuild/review when source changes.

## Geometry contract
Coordinate system y-down. Bounds [l,t,r,b) in pixel edges, width r-l, height b-t. Crop to alpha>0 in memory; keep original bytes. Alpha>=128 core is diagnostic. Foreground contain-fit uniformly into normalized slot [x,y,w,h] using actual pixel dimensions of target canvas. Use centered fitted rect by default, with explicit placement target when needed. Anchor identifies point of placement, pivot is transform origin; defaults coincide but may diverge after review. Source point = [l+u*(r-l),t+v*(b-t)] (pixel edges, not pixel indices). For a fitted rect [X,Y,W,H], pivot=[X+u*W,Y+v*H]. Apply scale and rotation around pivot then translation then camera. Use source crop only once, no double offset. Screen-space text/controls bypass world camera. Test bounds after transforms. Preserve safe area 5% and layer order from STEP 2. No pose-fit normalization based only on height; relative pose scale/contact requires visual review.

## Classification
268 transparent foreground candidates: 10 full-body (9 poses + transparent master), 5 standalone expressions, 91 unlabeled illustrations, 115 bilingual composites and 47 symbols. 9 opaque backgrounds for framing/camera and 5 opaque references not eligible as runtime sprites. 277 geometric anchor/pivot candidates; five references have null anchor/pivot. None are visually approved. For full-body use [0.5,1] geometric bottom center, for objects/symbols/expressions/background [0.5,0.5]. Labels are fused with image. Preserve orientation and legibility; no hidden answer reveal. No skeletal/limb/face rig or speech-synced movement.

## Pilot and execution
All six original TEST-006 scene asset references resolve. No change to 45s, 30 FPS, 1350 frames, quiet pause [35,40) seconds / [1050,1200) frames, planned narration, disabled SFX/music. STEP 2 scene template remains provisional, not replaced. Cloud execution remains disabled and local install/preview optional; no provider or credentials added. All 404 audio records are Planned/Pending; no actual audio or rendered media. Release BLOCKED.

## Reproducible check
`01-motion-assets/verify-motion-assets.py` is a read-only verifier for a compatible Python environment with Pillow already available; accepts original master ZIP or extracted repository directory and compares source bytes and all four metadata tables. No installation needed on MacBook. See [test plan](10-animation-testing/step03-motion-assets-test-plan.md) and [validation](10-animation-testing/step03-package-validation.json).
