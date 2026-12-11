# VINI AI STUDIO — Rights & Release Gate Rules

- Document ID: VINI-AUD-RELEASE-GATE-001
- Version: 1.0
- Stage: TAHAP 25 — STEP 9

## 1. Scope preflight (not permission)
The local validator reads a user-selected non-sensitive `audio-rights-register.json` (STEP 3 schema). Exactly one matching Rights ID is required, linked to the selected actual Audio ID, version and master variant. Only Cleared, verified evidence references, known source, verified license identifier, effective/expiry and current review dates, reviewer role, conditions met, and intended scope fields explicitly Allowed are accepted. Missing, expired, ambiguous or unknown metadata blocks preflight. Require local_production for every use; sync_with_visuals for video; finished_product_distribution for publication; commercial_use for commercial publishing; repository_storage for GitHub; standalone_audio_redistribution and skill_package_distribution for reusable Skill packages. If uploading to a third-party AI environment, separately require third_party_ai_processing and any repository/package/redistribution permissions that apply. Editing also needs editing Allowed. No training/cloning.

The tool checks recorded fields, not private proof or legal validity. An authorized reviewer must verify actual terms, identity of the source, territory, channels, restrictions, attribution, exact file identity, derivative rights, and current permissions. A matching checksum is not proof of ownership. Do not send audio to providers with unmet eligibility or service conditions.

## 2. Final release requirements (manual now; index integration STEP 13)
- Actual production status Approved; matching rights record Cleared for all intended uses and variants.
- Full AQC-01–12 and, for voice, VQC-01–06 with dated evidence, required checks PASS, legitimate NA only with reason and reviewer approval; never NA for critical checks.
- Actual file checksum and bytes independently rechecked against approved Master Audio Asset Index, correct filename/version and source/derivative links.
- Dated owner approval, target playback and final timing, confirmed compliance with platform terms.
- Final mix LUFS/true peak where applicable measured using suitable tools; this validator does not measure them.

v1.0 never emits final release approval. It emits BLOCKED even when all implemented technical and scope subchecks pass because the independent index and full manual review are not integrated. No button changes rights or asset status. Never publish fixture audio. Never change a Pending or Unknown field just to pass a test. Keep original consent/evidence and unapproved audio outside GitHub.

## References
- [Rights policy](../../audio-rights-policy.md)
- [Rights register](../../audio-rights-register.json)
- [Voice Quality Checklist](voice-quality-checklist.md)
- [QC system](../../audio-quality-control-system.md)
