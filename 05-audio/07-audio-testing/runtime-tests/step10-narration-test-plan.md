# STEP 10 — Narration Sync Test Plan

Version 1.0. All MacBook tests NOT_RUN. No actual audio approval.

| ID | Action | Expected |
|---|---|---|
| N10-01 | Open HTML locally in Chrome | Six rows, no network required |
| N10-02 | Load simulation 1 s per scene and evaluate | 6 PASS, RELEASE BLOCKED |
| N10-03 | Change scene 05 to 4 s and evaluate | 5 PASS, 1 FAIL; pause intrusion 1.3 s; SRT disabled |
| N10-04 | Clear one duration and evaluate | NOT_RUN on that row; SRT disabled |
| N10-05 | Load STEP 9 QC report from fixture with null audio ID | Rejected as not matching production record |
| N10-06 | Return to 1 s simulation and evaluate; save JSON and draft SRT | Two files; six ordered cues; status BLOCKED; draft only |
| N10-07 | Edit any duration after evaluation | Exports disabled until re-evaluation |
| N10-08 | Repeat offline | Same planning results |

Keep reports local. Do not upload synthetic fixtures or draft outputs. Real project review must compare exact audio bytes/hash, license, QC evidence, actual speech alignment and rendered playback. This planner does not do any of those independently.
