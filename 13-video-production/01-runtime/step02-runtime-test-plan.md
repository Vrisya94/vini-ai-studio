# STEP 2 runtime test plan
1. Compare all 13 STEP 1 source hashes to runtime-source-snapshot.
2. Probe Linux, Python, Pillow, FFmpeg and FFprobe; check memory/disk.
3. Stage pinned Full Master and hydrated Lite with verified Full Master source. Verify both memberships and 282 PNG checksums.
4. Check exact job schema and 12 half-open pilot batches.
5. Estimate resource needs and reject insufficient disk/memory or budget.
6. Generate 7 RGB fixture PNGs over three batches. Commit first batch, interrupt second at frame 4, resume from frame 3; rerun complete job with zero new frames.
7. Reject altered manifest, malformed PNG, corrupt checkpoint, orphan partial and expired deadline.
8. Encode 2-second non-speech pattern plus low-level 440 Hz tone in H.264/AAC; decode both streams and count 60 video frames, inspect audio sample count and padding.
9. Check JSON and Python syntax, additive ZIP membership and CRC.
Scope: no actual narration, full pilot encoding, external deployment or final release. The test script uses extracted exact v4 distributions, STEP 1 source files and a new output path. It is not a command the MacBook owner must run.
