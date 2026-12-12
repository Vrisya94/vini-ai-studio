# VINI AI STUDIO — Master Audio Asset Index

- Document ID: VINI-AUD-MASTER-SYS-001
- Version: 1.0
- Stage: TAHAP 25 — STEP 13

## 1. Inventory and provenance
404 unique planned Audio IDs: 24 voice, 34 narration, 324 pronunciation, 16 SFX, 6 music. All files arrays empty, status Planned, license Pending; zero released. Six TEST-006 narration IDs count once, not again from STEP 7. The source registers remain authoritative planning documents; this is a derived snapshot.

Visual index: `10-asset-index/master-asset-index.json` (repository root), SHA-256 `3a474d1df47200cc0d5d7340b54ac57f2116a3eddb8a65d8162929e526744232`. The 282 PNG checksums were verified in the local FULL EDITION v2.0 archive, not in the live repository. [Visual audio link index](visual-audio-link-index.json) contains 282 visual records, 253 direct pronunciation mappings for 162 concepts, contextual associations separately and 22 event keys. No invented pronunciation for backgrounds or characters.

## 2. Paths and version control
[Master index](audio-asset-index.json) contains full source records plus register references/hashes, master targets and planned paths. All audio paths are relative to `05-audio/`. Paths introduced in this step: missing narration masters under storybook/storyboard/educational-lessons (game uses educational-lessons), missing speech distribution paths under sibling distribution. These are proposed, not existing files. Original records remain unchanged on disk. New actual master/distribution directories are created only when permission and approval allow storage. No private evidence, secret keys, unapproved audio or test fixtures in repository.

Update reviewed source records before rebuilding a new snapshot; preserve stable IDs, increment versions when content changes, recompute hashes, resolve conflicts explicitly. Never edit statuses just to pass preflight. Explorer and validator embed v1.0 inventory and require controlled update on changes.

## 3. Local tools
[Audio Asset Explorer](06-audio-production/scripts/audio-asset-explorer.html): open extracted HTML in Chrome, filter and export planning selection; not a player or audio generator. [QC Validator v1.1](06-audio-production/scripts/audio-qc-validator-v1.1.html): 404 IDs, WAV PCM channel-specific master check, SHA-256, peak/RMS, rail hits, timeline and pilot cue fit, optional independent index and rights register preflight. MP3 is source candidate only. No LUFS/true peak measurement or conversion. Previous v1.0 file stays as archive.

[Offline validation script](06-audio-production/scripts/validate-audio-index.py) is optional for an existing Python 3 environment, run with repository root as argument. It checks inventory, source hashes, visual index and PNG checksums, link integrity and planning status. It does not approve actual audio. No Python installation needed for the browser workflow.

## 4. Release gate
[Release gate v1.1](06-audio-production/quality-control/audio-release-gate-v1.1.md) describes independent index metadata checks and human approval. Current snapshot cannot release any asset. The application never authorizes publication even if preflight metadata passes. Rights register remains empty. All runtime tests on owner MacBook remain NOT_RUN.

## 5. Acceptance
Review 404 IDs, 282 visual rows and 253 pronunciation mappings. Confirm six fixed timeline windows and 22 event keys. Use [test plan](07-audio-testing/runtime-tests/step13-master-index-test-plan.md) and [validation report](07-audio-testing/validation/step13-package-validation.json). Preserve all existing files. STEP 14 integrates production rules; STEP 15 packages Audio Ready Edition.
