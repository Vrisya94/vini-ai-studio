# Character Motion Library
Document ID: VINI-MOT-CHAR-SYS-001 | Version 1.0 | TAHAP 26 STEP 4

## Scope
Ten reusable whole-sprite transform presets, two loops and eight one-shot motions. Uses original 9 Kaysan poses and transparent master metadata; no additional PNG or audio. Static fallback for Reading, Sitting and transparent master. All proposed motions remain Pending visual review. See [register](02-character-motion/character-motion-register.json), [rules](02-character-motion/character-motion-rules.md), [asset mapping](02-character-motion/kaysan-motion-mapping.json) and [pilot](02-character-motion/TEST-006-character-motion-plan.json).

## Use
Resolve preset ID/version and checksum, source asset path/hash and STEP 3 geometry; check mapping eligibility. Evaluate local frame from absolute scene frame using [reference sampler](02-character-motion/sample-character-motion.py). This is a dependency-free Python reference evaluator, not a renderer. No local execution required; use compatible development environment later. Honor endpoint behavior, camera/framing, quiet pause and rights. Do not claim preview or MP4 generated. STEP 2 and STEP 3 sources remain unchanged.

## Validation
[Tests](10-animation-testing/step04-character-motion-test-plan.md) and [package report](10-animation-testing/step04-package-validation.json) record numerical checks separately from unrun visual/runtime QC. No cloud execution or account changes.
