# STEP 10 — Audio–Motion Synchronization QC
Run `python3 12-animation-system/10-animation-testing/test-audio-motion-sync.py` in a compatible full repository snapshot. No MacBook installation or execution is required. Test uses only synthetic ephemeral PCM, not real voices or music.

| Test | Acceptance |
|---|---|
| AS10-01 | 404 unique Audio IDs, 36 Motion IDs, 282 original PNG hashes |
| AS10-02 | Previous 135 animation paths unchanged and source hashes verified |
| AS10-03 | Exact 9 cue windows and 6 draft subtitles, no extra cues |
| AS10-04 | 1350 frames match STEP 9 visual output |
| AS10-05 | 1600 samples/frame, 2160000 samples total |
| AS10-06 | Exact fit and one sample over/under tested on all cues |
| AS10-07 | 150 protected frames and 240000 sample frames reserved silent |
| AS10-08 | PCM inspection, invalid WAV rejected, no automatic approval |
| AS10-09 | No mutation of cue, subtitle or source allowed |
| AS10-10 | Real word/phrase alignment, pronunciation and listening: NOT_RUN |
| AS10-11 | Actual mixed silence, subtitle layout, output sync, cloud: NOT_RUN |
| AS10-12 | Rights and Release Gate always BLOCKED |

Future actual audio requires independent approval per TAHAP 25. Review reveal timing, closing SFX vs fade, long captions and subtitle slot. Actual mix must be checked for protected sample silence, loudness and peak; no automatic export or approval. Retain full original timeline unless explicitly versioned and reviewed.
