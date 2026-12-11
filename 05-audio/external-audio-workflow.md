# VINI AI STUDIO — External Audio Workflow

- Document ID: VINI-AUD-EXT-WF-001
- Version: 1.0
- Stage: TAHAP 25 — STEP 7
- Status: Proposed documentation; no source clearance or actual audio approval.

## 1. Approved change of direction
STEP 6 decision: Hybrid Audio & Video Production, skip local TTS installation. External audio can enter a provider-neutral local workflow. This addendum changes the implementation route, not the baseline format or rights policy. STEP 1–5 files and FULL EDITION v2.0 remain unchanged. ElevenLabs is a conditional candidate, disabled; no direct connection or service usage instructions. An independently eligible adult operator must obtain all required permissions before any provider use. Do not share or borrow accounts or bypass age limits. The import workflow works equally with original authorized recordings.

## 2. Local workflow
1. Prepare a script and timing request from the approved voice profiles; keep it provider-neutral.
2. Obtain a lawful, already supplied non-private audio file with verified source and permission for local production and inspection. Do not import a personal recording or a file of unknown origin.
3. Keep source and evidence outside GitHub in protected storage. Suggested local folders `01-INCOMING`, `02-INSPECTION`, `03-MASTER`, `04-DISTRIBUTION`, `05-QC`, `06-PRIVATE-RIGHTS` inside a new local `VINI AUDIO WORKSPACE` (not the repository). Use opaque evidence references, no private paths in reports.
4. Open `06-audio-production/scripts/audio-import-inspector.html` in Chrome; select one eligible file. Preview at a comfortable level, compute SHA-256, inspect measured duration and available format fields; save JSON inspection report locally. This is inspection only, not release approval.
5. If needed, later convert using a compatible editor/renderer. Preserve source bytes and checksum. Verify output independently; never label an MP3-to-WAV conversion as lossless source quality. Record any edits and derivative lineage.
6. Use `06-audio-production/templates/audio-metadata-template.json` to record actual metadata. Review rights against the STEP 3 template/register, complete AQC and VQC, and approve separately. The tool never edits the register or the profile.
7. Link approved master to its project and scene. Verify duration against the planned narration window before mixing. No file is uploaded or published by this workflow.

## 3. Roadmap crosswalk
Revised STEP 7 import; STEP 8 voice integration; STEP 9 QC; STEP 10 narration; STEP 11 pronunciation; STEP 12 effects/music; STEP 13 Master Audio Asset Index (original STEP 15); STEP 14 production rules/templates; STEP 15 proposed Audio Ready Edition v3.0. Animation and video remain TAHAP 26–27. STEP 7 creates a local inspector and documentation, not a complete renderer or live Claude skill.

## 4. Acceptance
Verify eight added files and no changes to previous 47 files, read templates, open inspector. Optional local test only with an authorized non-private sample. No audio source, voice or license is approved by documentation acceptance.

## Governing documents
[Architecture](audio-architecture.md) · [Format](audio-format-standard.md) · [Rights](audio-rights-policy.md) · [Register](audio-rights-register.json) · [Voice style](voice-style-guide.md) · [Import rules](audio-import-rules.md) · [Integration rules](audio-integration-rules.md).
