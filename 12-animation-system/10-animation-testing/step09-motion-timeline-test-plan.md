# STEP 9 — Motion Timeline Test Plan
VINI-MOT-TEST-009 | v1.0

Run on a compatible Python 3.10+ development/server environment, from the full repository root (not the ZIP alone). `python3 12-animation-system/10-animation-testing/test-motion-timeline.py` uses Python standard library; optional `--storyboard /path/storyboard-plan.json` verifies archived storyboard provenance. Structural schema was separately tested in development with jsonschema; it is not needed at runtime.

| Test | Acceptance |
|---|---|
| TL01 | 123 prior animation file hashes + 3 master documents match |
| TL02 | 282 original PNG hashes; 404 unique planned Audio IDs, zero actual files |
| TL03 | 36 unique preset IDs, correct source register/path/hash/version |
| TL04 | Every fixed preset sampled from zero to endpoint; group reveal 2–6 members, focus resolved from reference envelope |
| TL05 | Source plans compile to identical 6-scene timeline with 33 tracks, seven clips, five cuts, nine disabled cues |
| TL06 | Compare independent unified frame evaluation to STEP 8 for all 1350 frames (camera, bounds, opacity, screen, transition, boundaries) |
| TL07 | Pause 150 frames static, no cue or answer reveal |
| TL08 | Reveal at 660 and 690; camera 240–299, hold from 300; fade 1335–1349, last cream |
| TL09 | Invalid input mutations rejected, including source plan edits |
| TL10 | Random-access evaluation deterministic, invalid frames rejected |
| TL11 | All new paths distinct from prior paths and ZIP CRC intact (package build) |
| TL12 | Visual render, subtitle, actual audio, cloud execution and final rights: NOT_RUN/BLOCKED |

No MacBook installation or execution required. Upload package contents only. Keep source snapshots unchanged until reviewed version updates.
