# STEP 12 Animation Engine integration test plan
VINI-MOT-ENGINE-TEST-PLAN-001 | v1.0

Run `test-animation-engine.py` only in an authorized compatible runtime with the complete verified repository, an available licensed font, and an existing temporary output parent outside repository. The test creates `pilot` and `number` subdirectories; choose a fresh parent. Test runner requires Python/Pillow; no MacBook run required.

| ID | Test | Expected |
|---|---|---|
| EN01 | Source snapshot + all original PNG hashes | 177/177 source, 282/282 PNG |
| EN02 | Audio and motion index count | 404,36; no audio activation |
| EN03 | Pilot samples at scene boundaries, zoom, reveal, fade | RGB PNG valid, expected changes |
| EN04 | All 8 example plans, each scene start/motion/end samples | 20 scenes, valid PNG |
| EN05 | Protected pause (pilot + quiz) | 450 numeric checks; 15 pixel comparisons equal within pause |
| EN06 | Output profiles | Lite, Standard, Full HD sizes correct |
| EN07 | All eight transition presets on synthetic RGB | Correct blend/partition, 116 samples |
| EN08 | Asymmetric sprite fixture | Clockwise 90° and opacity .5 correct |
| EN09 | Last frame fade | RGB #FFF4E0 entire canvas |
| EN10 | Repeat absolute seek | Pixel hash identical within same runtime |
| EN11 | Negative cases + output report | Reject invalid frame/schema/rights/digest/path/crop/profile/output; PNG hashes match |
| EN12 | Cache and source preservation | Bounded decoded cache, no prior file writes; ZIP safe paths/integrity |

Full contiguous animation, visual motion comfort, real subtitle layout, actual audio mixing, cloud deployment, MacBook performance and MP4 NOT_RUN. Release BLOCKED. Compare actual report rather than assume pass on another runtime.
