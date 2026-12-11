# VINI AI STUDIO — STEP 9 Audio QC Test Plan

- Document ID: VINI-AUD-QC-TEST-009
- Version: 1.0
- MacBook status: NOT_RUN

Use the separate local-only fixture package. Fixtures are original synthetic sine tones, not voice assets. Do not upload fixture audio or exported reports to GitHub. Do not play the clipping fixture (analysis only). Expected hashes are in the fixture README. Select SCENE-005 for timing; filenames intentionally differ from actual planned masters, so identity must fail. Test fixture mode has no production timing. An empty rights register is expected to block. All outputs remain BLOCKED.

| Test | Input | Expected |
|---|---|---|
| QC09-01 | clean-1s.wav, fixture mode, correct expected SHA-256 | PCM format PASS; peak about -12 dBFS; rail hits 0; SHA PASS; release BLOCKED |
| QC09-02 | clean-1s.wav, expected hash 64 zeros | SHA FAIL |
| QC09-03 | wrong-format-1s.wav | Master format FAIL (44.1 kHz / 16-bit) |
| QC09-04 | clipped-1s.wav | Signal FAIL, rail hits >0; do not play |
| QC09-05 | clean-1s.wav, SCENE-005 | Timeline PASS; actual end 33.3 s; filename FAIL |
| QC09-06 | long-4s.wav, SCENE-005 | Timeline FAIL, actual end 36.3 s; response pause intruded by 1.3 s |
| QC09-07 | broken.wav | Format/read FAIL; release BLOCKED |
| QC09-08 | empty STEP 3 rights register / no rights ID | Scope BLOCKED, release BLOCKED |
| QC09-09 | Download report | Valid JSON, actual file hash/measurements, no fake approvals, all full human checks NOT_RUN except flagged failures |
| QC09-10 | Disconnect internet and repeat QC09-01 | Same technical result, no network dependency |

Record actual MacBook browser, date, test status PASS/FAIL/NOT_RUN, report file reference and observations. Do not mark STEP 7 runtime PASS unless that separate inspector is tested. Document browser unsupported formats or unavailable Web Crypto; do not bypass security settings. Keep private evidence outside GitHub.
