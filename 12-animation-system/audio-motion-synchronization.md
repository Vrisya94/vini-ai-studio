# Audio–Motion Synchronization v1.0
TAHAP 26 — STEP 10 | VINI-MOT-AUD-SYNC-001

Hybrid Cloud-Based Production, planning only. The 404 Audio IDs and 36 Motion IDs are indexed without duplicating media. The 33 tracks, seven clips and five cuts of STEP 9 remain unchanged. Six required narration cues and three optional SFX cues retain their exact windows. All actual audio and subtitles remain disabled. Music candidate AUD-MUS-004 remains unscheduled. No provider, cloud job, local installation, or payment configuration is enabled.

## Integration
Read `07-motion-timeline/TEST-006-synchronized-production-plan.json`; validate source snapshot and components, then use `sample-audio-motion-sync.py` to augment STEP 9 frame output with scheduled cue and draft subtitle metadata. It is not a mixer, editor, renderer, or speech aligner. `audio-duration-validator.py` accepts simulated durations or an authorized PCM master WAV for inspection only. Run scripts in a compatible Python 3.9+ development environment using stdlib, with the complete unchanged repository snapshot. No need to run on MacBook. Do not upload private recordings or rights evidence. Source changes need reviewed new versions, never edited checksums to force a pass.

## Reading order
Sync register → cue timeline → narration mapping → subtitle timing system → conflict rules → protected silence → rights and release gate → synchronized plan → reference evaluator → tests. See `10-animation-testing/step10-audio-motion-test-plan.md`. Actual audio, listening, subtitle layout, cloud, and video runtime remain NOT_RUN. Final release BLOCKED.
