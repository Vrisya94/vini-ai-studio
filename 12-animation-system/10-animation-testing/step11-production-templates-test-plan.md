# STEP 11 Production Template Test Plan
ID: VINI-MOT-TEST-011 | v1.0

Test on complete verified source repository (not delta ZIP). Run `python3 12-animation-system/10-animation-testing/test-production-templates.py`. Standard library only; schema validation separately optional if jsonschema installed in development. No MacBook run required.

| Test | Expected |
|---|---|
| T01 | Snapshot, profile and master index hashes match |
| T02 | 282 visual IDs, 404 audio IDs, 36 motion IDs; 8 templates |
| T03 | Eight example briefs generate identical plans to stored example outputs |
| T04 | All scene intervals contiguous, exact duration, no extra frames |
| T05 | Each registered pronunciation cue exact language/visual link and within scene |
| T06 | Story/presentation/quiz question narration unbound; no invented IDs |
| T07 | Quiz protected intervals 150 frames, no motion/audio/subtitle, label-free question |
| T08 | Every-frame geometry safe, no AABB overlap |
| T09 | Invalid brief inputs rejected; mutations to plans rejected |
| T10 | Original PNG checksums, source file preservation and ZIP path uniqueness |
| T11 | Actual subtitle, visual/audio playback and engine integration NOT_RUN |
| T12 | Cloud execution, MacBook runtime and MP4 NOT_RUN, release BLOCKED |
