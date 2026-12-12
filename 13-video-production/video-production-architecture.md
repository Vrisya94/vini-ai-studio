# Final Production Architecture — v5.0 target

## Baseline (verified in STEP 1)
Full Master 680 files, Cloud Lite 398 files (no PNG), 282 original visual IDs, 404 planned Audio IDs, 36 motion presets, 8 templates. The archived repository reconstruction is separate from both editions. v4 generator uses the deterministic brief/plan contract; pilot adapter supports TEST-006. Use QCSession, not the older renderer for the Number Learning panel. Do not enable arbitrary motion scheduling or two-scene production transitions merely because processors exist. Source snapshot pins bytes; live commit remains unknown.

## Target pipeline
1. Verify archived input or authorized staged checkout against its manifest; retain original bytes. Lite requires all 282 source PNGs under current generator contract.
2. Validate brief and plan with existing v4 generator or pilot adapter. Keep original 30 FPS and 45-second timeline. Separate a new version for approved timing/visual modifications.
3. Render visuals in batches <=120 frames with bounded decoded cache; write ordered manifest with file and pixel hash. Read sequence sequentially; no all-frame RAM buffer. Current silent WebM is evidence only, not a lossless master.
4. Import authorized audio by exact ID, variant, SHA-256, rights scope, actual duration; maintain overlay register, do not overwrite immutable v4 baseline. Preserve source; derivatives get new identity/checksum. No private recordings, proof or tokens in GitHub.
5. Measure actual speech anchors, allocate sample windows and verify no clipping of utterances or intrusion into protected pause. Bind motion timing to measured speech when required. Do not auto-speed narration or shorten response time. Keep SFX/music disabled for first pilot.
6. Create SRT/VTT from reviewed speech. Subtitle layout must be screen-space, tested for collision and readability; font must be authorized and separately tracked. Burn-in optional only after review.
7. Mix authorized audio at 48 kHz; validate master PCM samples, loudness, true peak, listening. Exact silence on master during protected interval. Check decoded AAC boundary artifacts separately using an explicit measured tolerance to be approved in STEP 10, not assumed identical.
8. Encode/mux H.264/AAC MP4. Decode output, compare frame count, timestamps, audio sample timeline accounting for encoder delay and padding, subtitle sync, protected pause. Never rely only on filename or container duration.
9. Technical QC + human education/visual/audio review + rights and release approval. Fail closed. Outputs are private drafts until independently cleared.

## Data contracts (planned)
Job manifest: project ID, input hashes, commit if available, exact versions, resource limits, profile, frame interval, output paths, status and cleanup policy. Audio import overlay: ID, source/variant SHA, sample rate, bit depth, channels, samples, rights reference, QC status. Alignment: cue ID, measured sample start/end, word anchors, measurement method and reviewer. Mix report: cue placements, gain, sample count, LUFS/true peak, silence evidence. Export report: input manifest hashes, codec, timestamps, decode evidence, video/audio QC. Implement schemas in their designated steps.

## Non-goals
No provider activation, voice cloning, automatic lip sync, 3D rig, portrait re-layout, hosted custom skill compatibility, arbitrary scheduling of all 36 presets or live GitHub verification in STEP 1.
