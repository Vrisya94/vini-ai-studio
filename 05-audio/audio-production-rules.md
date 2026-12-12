# VINI AI STUDIO — Audio Production Rules

- Document ID: VINI-AUD-PROD-RULES-001
- Version: 1.0
- Stage: TAHAP 25 — STEP 14
- Status: Ready for Review (documentation only)

## 1. Scope and authority
This is the STEP 14 entry point and additive audio extension to `11-production-system/production-system.md` (Stage 22). All paths quoted here are repository-root relative unless specified. Visual rules and source files remain unchanged. The source of truth for design is the character identity/style guide; for actual assets it is the index plus verified bytes; for rights it is verified evidence and the rights register, not a user-entered label. The five audio registers are authoritative planning records; the master index is a derived snapshot. Resolve discrepancies before production. No file or status may be changed just to pass validation.

Current baseline: 282 visual PNGs, 404 planned Audio IDs (24 voice, 34 narration, 324 pronunciation, 16 SFX, 6 music); 0 imported, 0 approved, 0 released audio. A plan is not a media file. Existing visual templates TPL-FLASHCARD, TPL-WORKSHEET, TPL-POSTER, TPL-STORYBOOK, TPL-GAME, TPL-STORYBOARD and TPL-PRESENTATION remain in effect. The video profile in STEP 14 is future-only, not a renderer.

## 2. Production modes
- Preserve original visual modes A (existing composition), B (new illustrations only on explicit approval), C (plan/prompt only). Audio is an independent mode: `none`, `plan_only`, or `authorized_import`. Default `none` for static print; use `plan_only` when audio requested but unavailable. `authorized_import` requires actual eligible files and verified scopes before use. No audio generation, network, API, account access or automatic installation. No voice cloning, training, impersonation, or identifiable child recordings. No service age/eligibility circumvention. Preferred conditional provider is not an approved source; provider config stays disabled. Do not produce provider-specific instructions or credentials.
- If optional audio missing, offer a clearly disclosed silent version with equivalent written instruction, only when suitable and accepted; if audio is essential, return plan/missing list, block affected deliverable. Never silently replace requested spoken language, voice, or exact content. Do not export a silent MP4 as a narrated video.
- Before inspecting/importing, verify authorization for the intended processing. Before using an asset, verify actual bytes, identity, version, source, permissions, technical and manual QC. No unapproved audio in final media or Skill; no private source/consent evidence in repository/package.

## 3. Input, output and versioning
Brief inherits the original production contract: project_id, template_id, topic, audience_age, language, learning_objective, quantity, output_format, canvas, asset_index_version. Add audio_template_id, audio_mode, audio_index_version, intended uses/destinations, commercial flag, audio required/optional, and target environment. Convert id/en/id-en to id-ID/en-US ordered languages only for audio; do not alter original visual brief fields. Each cue records exact audio ID/version, category, language, voice, event or scene/page/slide ID, required flag, planned window (if fixed), actual duration (null before measured), source and rights references, actual variant/path/bytes/hash (null before available), and status. Planned paths relative to 05-audio are not actual files. Keep source masters read-only; reviewed content changes increment version, new content identity requires a controlled new ID, separate derivative hashes. Update source registers then rebuild index and snapshots; never silently patch them.

Output contract: brief, visual manifest, audio production plan, missing assets list, QC report, optional draft SRT and timeline for timed projects. Actual media outputs only after real rendering/inspection with supported tools; no unsupported formats claimed. Store new project outputs separately under 09-exports (or protected local workspace if permissions restrict storage). Package only permitted files. Actual release is independent manual decision; all planned assets remain BLOCKED. See rules and templates below.

## 4. Companion files
- [Audio asset selection](06-audio-production/audio-asset-selection-rules.md)
- [Voice selection](06-audio-production/voice-selection-rules.md)
- [Audio–visual composition](06-audio-production/audio-visual-composition-rules.md)
- [Production templates](06-audio-production/templates/audio-production-templates.json)
- [Production QC](06-audio-production/quality-control/audio-production-qc.md)
- [Unified workflow](06-audio-production/unified-production-workflow.md)
- [Pilot plan](06-audio-production/templates/TEST-006-unified-production-plan.json)
- [Master audio index](audio-asset-index.json), [visual–audio links](visual-audio-link-index.json), [visual production system](../11-production-system/production-system.md), [rights policy](audio-rights-policy.md), [format standard](audio-format-standard.md).
