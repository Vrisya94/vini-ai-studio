# STEP 1 — Motion readiness test plan

Document ID: VINI-MOT-TEST-001 | Version 1.0

| ID | Test | Expected | Initial status |
|---|---|---|---|
| MOT01-01 | ZIP CRC and 282 original PNG hashes/dimensions | All match | PASS (local package) |
| MOT01-02 | 404 unique audio IDs and no actual audio files in records | Counts match | PASS (local package) |
| MOT01-03 | Six pilot scene asset references | All resolve | PASS (local package) |
| MOT01-04 | MacBook model/chip, RAM, macOS, free space | Record non-sensitive specs | NOT_RUN |
| MOT01-05 | Open standalone HTML offline in Chrome | Three original layers display | NOT_RUN on MacBook |
| MOT01-06 | Run Lite for 10 seconds in foreground | Motion visible; FPS/interval reported | NOT_RUN on MacBook |
| MOT01-07 | Save JSON report outside repo | Report matches measured run | NOT_RUN on MacBook |
| MOT01-08 | Optional Standard trial | Compare observed timings | NOT_RUN on MacBook |

Screening only: average FPS ≥30 and p95 frame interval ≤50ms; not a release pass. Stop or switch tab invalidates run. No audio, no MP4, no API and no account required. Save reports locally. Do not include device serial number or Apple ID. If no test performed, mark NOT_RUN; documentation can be accepted independently.
