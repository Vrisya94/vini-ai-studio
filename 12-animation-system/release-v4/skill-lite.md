---
name: vini-ai-studio-motion-v4-lite
description: Prepare verified early-learning animation plans and silent 2D draft renders when authorized original Kaysan assets and a compatible runtime are available.
---

All 282 asset IDs are indexed but zero PNGs are bundled. The package supports metadata/brief preparation; existing generator and renderer require real verified PNGs. Use an authorized asset-complete staging directory via assemble_runtime.py (no network); never claim assets available merely from IDs.

# VINI AI STUDIO — Motion Ready Edition v4.0

Kaysan is a fictional 2D educational character. Work with verified assets only; never alter original PNGs, fabricate IDs, claim unavailable audio or approve a release. Intended learning audience 4–6, Indonesian/English/bilingual. Keep human review and lawful rights clearance. No voice cloning, identifiable child recordings, account workarounds, credentials, automatic network access or publishing.

## Read in order (paths relative to the package root)
- `package-manifest.json`, `README.md`, `ASSET-REGISTRY.md`, `12-animation-system/release-v4/compatibility-report.json` and `release-readiness-report.json` in that release folder. Verify with `12-animation-system/release-v4/package_verifier.py` before executing code. SHA checks detect drift, not provenance or legal approval.
- `01-characters/CHAR-001/identity.md`, `style-guide.md` in that folder; `10-asset-index/master-asset-index.json`; `11-production-system/production-system.md` and selection/composition/education/QC rules there. For non-animation work follow the original v3 instructions preserved at `references/v3-root-snapshot/SKILL.md` (interpret original relative links from package root; use v4 verifier instead of v3 verifier).
- `05-audio/audio-asset-index.json`, `audio-rights-policy.md`, `audio-format-standard.md`, `audio-rights-register.json` in `05-audio/`. All 404 audio IDs planned, no playable files; use audio planning only. Follow STEP10 protected silence, timing and rights rules in `12-animation-system/07-motion-timeline/`.
- Read `12-animation-system/07-motion-timeline/master-motion-index.json`, `12-animation-system/08-animation-templates/animation-template-register.json`, `animation-brief-schema.json` and `animation-production-plan-schema.json` in template folder. Read only relevant motion presets and rules. Use `production-prompt-library.md` in release folder.

## Execution
Convert a natural-language brief to validated JSON; use registered asset IDs and eight templates, age [4,6], allowed languages id-ID/en-US/bilingual, duration per profile (max 120 s; short max 30 s), landscape only. Generate using STEP11 `production-plan-generator.py` in a verified asset-complete compatible runtime. A new plan is not a rendered output. No custom unsupported schema or invented audio ID; unbound narration requests have null ID. Use STEP12 Engine and STEP13 `QCSession` for Number Learning panel, silent RGB PNG only, 30 FPS, Lite 960x540 by default, max 120 frames per batch, cache 64 MiB. Pilot source is STEP10 `TEST-006-synchronized-production-plan.json`; STEP14 runner and manifest document the 45-second visual draft, not a final video. Use exact approved plan schema and validated frame bounds. No arbitrary scheduling of all 36 presets: generator uses limited subset; two-scene transition processors are fixtures only. No rig, limb motion, lip sync, TTS, actual mixing, final subtitle or MP4 export. Do not extend duration or reveal answers early; preserve static silent response pauses. Use explicit authorized runtime font, no bundled font.

## Quality and output
For each request report which checks actually ran, source IDs, output files and hashes, limitations and release gate. If asset bytes/runtime unavailable, provide planning draft only; never substitute a mock image and call it rendered. Use `10-animation-testing/qc/` and `pilot/` under `12-animation-system/` for QC and acceptance; do not alter old reports. `release_gate: BLOCKED` remains until independent visual/educational, rights, audio, font, subtitle and publication reviews as applicable. No external provider connected. No owner installation is required for managing these files in a browser. Do not claim compatibility with a specific hosted skill platform without testing and eligibility.
