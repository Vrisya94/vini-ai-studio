# VINI AI STUDIO — Educational Object Motion
Document ID: VINI-MOT-OBJ-SYS-001 | Version 1.0 | TAHAP 26 STEP 6

253 original PNG candidates: 91 illustrations, 115 bilingual composites, 47 symbols. Nine single-sprite presets plus one ordered group visibility preset. No new media; original paths and checksums unchanged. Reuse STEP 4 sampler for transforms; group schedule separately evaluated. Keep previous STEP 5 state plan and six narration windows unchanged. Cloud-compatible standard-library numerical tools, not a renderer.

- [Motion register](04-object-motion/object-motion-register.json)
- [Eligibility mapping](04-object-motion/object-motion-eligibility-mapping.json)
- [Motion rules](04-object-motion/object-motion-rules.md), [readability](04-object-motion/bilingual-readability-rules.md), [reveal rules](04-object-motion/reveal-sequence-rules.md)
- [TEST-006 object plan](04-object-motion/TEST-006-object-motion-plan.json), [reference evaluator](04-object-motion/sample-object-motion.py)
- [Test plan](10-animation-testing/step06-object-motion-test-plan.md), [validation](10-animation-testing/step06-package-validation.json)

Run `python3 12-animation-system/10-animation-testing/test-object-motion.py --root /path/to/merged-repository` in a compatible environment only. Optional `--storyboard` points to exact original TEST-006 storyboard JSON for checking the source projection. No need for Python or installation on MacBook. Runtime render, cloud and final audio are NOT_RUN; release BLOCKED.
