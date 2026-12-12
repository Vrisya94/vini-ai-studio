# Rights & Release Gate — index integration v1.1

- Document ID: VINI-AUD-RELEASE-GATE-002
- Stage: TAHAP 25 — STEP 13

Extends [STEP 9 rules](audio-release-gate-rules.md); does not replace [rights policy](../../audio-rights-policy.md). Only authorized material may be inspected. Providers remain inactive/conditional; no API integration, no account or personal voice data.

## Preflight
1. Select actual Audio ID and authorized master WAV. Compare version, filename, planned path and measured size/SHA-256 against an independently maintained [master index](../../audio-asset-index.json). Supply the index JSON separately; a manually typed checksum alone is not index evidence. Future actual master entry in `files` must include `variant: master`, `path` relative to 05-audio, `bytes`, `sha256`. Distribution needs separate validation and rights.
2. Require Approved record, Cleared license, matching Rights ID and actual source reference. Verify actual rights evidence outside this tool; source, eligibility, territory, platform, attribution, expiry, conditions and every intended use. Scope check requires local_production, plus editing, sync_with_visuals, finished_product_distribution, commercial_use, repository_storage, standalone_audio_redistribution, skill_package_distribution, third_party_ai_processing as applicable. Select intended destination and additional scopes; review combined destinations manually. No cloning/training.
3. Require measured technical checks and full dated manual AQC results with evidence; VQC additionally for voice samples. v1.1 conservatively requires PASS for all applicable listed checks; legitimate NA exceptions must be adjudicated separately by reviewer (not bypassed in UI). Owner approval and approval date required. Verify target environment playback and actual duration, source and derivative chain. For music/SFX preserve mono/stereo as appropriate; inspect source channel policy manually. Final mix LUFS and true peak remain external measurements.
4. Preflight may only return ELIGIBLE_FOR_MANUAL_REVIEW, never final release. Independent authorized reviewer verifies all evidence, exact file, version, rights, scope, listening, compatibility, dates and final mix where applicable, then records actual decision under change control. Current release status always BLOCKED; tool cannot change registry or approve anything. No fixture may be released.

An imported index is user-supplied data, not authenticated proof. Keep source files, rights evidence and non-sensitive metadata under appropriate access controls. Missing, malformed, ambiguous or mismatched records block preflight.
