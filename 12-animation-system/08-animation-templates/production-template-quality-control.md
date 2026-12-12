# Production Template Quality Control
ID: VINI-MOT-TPL-QC-001 | v1.0

## Automatic planning checks
Source snapshot hashes, 8 profile hashes, visual/audio/motion inventory counts, exact selected PNG byte hashes, strict brief fields, IDs/collection/variant/language/minimum and maximum time. Regenerate from brief and compare entire plan, so changed cues, slots, motion, enabled flags, pause or answers are rejected. Numeric every-frame geometry uses original STEP4/6 resolver, identity camera and AABB including screen boxes. Verify safe margin and non-overlap, contiguous scene ranges, exact total frames and audio sample clock. Schema validation is tested separately in development. No claim of arbitrary edited plan acceptance.

## Human/runtime review still required
Educational correctness and reading pace, actual embedded label spelling, source visual alignment, typography/text wrapping, perceived motion and contrast, decoded PNG composition, actual WAV inspection and rights, pronunciation/listening, subtitle timing/placement, protected silence of mixed audio, engine compatibility and MP4 output. No automatic approval. Cloud provider not configured; no benchmark, actual render, lip sync or deployment. Release BLOCKED. Before STEP12 implement schema adapter or restrict engine to fixed TEST-006. Use review gates for any new project. No live repository check; compare commit changes manually.
