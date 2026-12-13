# Animation QC rules
PASS is limited to the reported scope. REVIEW requires human judgment. NOT_RUN is no evidence. BLOCKED prevents release. AQC-01–13 are new animation-specific IDs, not replacement of TAHAP25 audio QC IDs.

Visual: independently project all visible layer rectangles through pivot, scale, rotation, translation and camera. Safe margin 5% for foreground; background must cover canvas. Screen slots must not intersect foreground; foreground pair overlaps counted for review. For number panel, object must remain at least 0.005 normalized inside panel; panel must not intersect character or screen slots. Raster rounded corners reviewed in samples.

Continuity: same-scene adjacent frame transforms only, delta translate <=0.02 normalized, scale <=0.03, rotation <=3 degrees, zoom <=0.01 per frame. Visibility changes allowed only planned reveal at pilot frame 690. Hard cuts excluded from continuity. Not optical-flow analysis and not a perceptual jerk detector. Transitions tested with two uniform synthetic RGB buffers; full scheduled two-scene compositing not implemented.

Frame integrity: RGB single-frame PNG, dimensions, file SHA-256, verify/decode and pixel SHA-256. Report records only selected raster frames; no claim of full frame sequence. Text fit and minimum size follow STEP12; palette ratio computed for #24463A on #FFF4E0. Actual subtitle not enabled.

Protected pause: compare complete numeric world, screen, camera, transition state, require no planned cue, disabled audio; compare three RGB samples per interval. This is not verification of actual audio silence. Pilot answer allowed at 1200; quiz plans preserve two separate pauses. Full sequence and manual content review still needed.

Runtime: cap decoded cache 64 MiB; peak process RSS separate (Linux). No throughput target or cloud cost claim. Report elapsed wall time includes numeric/raster checks; not FPS benchmark.
