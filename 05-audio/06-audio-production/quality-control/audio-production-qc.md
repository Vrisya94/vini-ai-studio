# VINI AI STUDIO — Audio Production QC

- Document ID: VINI-AUD-PROD-QC-001
- Version: 1.0
- Stage: TAHAP 25 — STEP 14
- Status: Ready for Review (documentation only)

## 1. Three separate gates
Preserve visual QC-01–13, per-asset AQC-01–12 and VQC-01–06 for applicable voice review. STEP 14 adds project-level APQC (below) without replacing prior checks. All checks begin NOT_RUN. PASS requires evidence for exact version/variant and scope; FAIL or NOT_RUN on applicable required check blocks affected release; NA requires documented reason and reviewer decision, not a bypass of mandatory rights/quality/approval. A plan-only deliverable does not claim production acceptance. Use `audio-qc-validator-v1.1.html` for technical preflight, not final release. STEP 13 validator uses a frozen snapshot; refresh with reviewed index if changed. Verify source and file bytes independently; manually check evidence, expiration and scope. Rights preflight alone never grants rights.

| ID | Project check | Evidence |
|---|---|---|
| APQC-01 | Brief and mode | correct format, language, audience, required/optional audio, intended scopes |
| APQC-02 | Asset resolution | exact Audio/Visual IDs, category, language, role, source versions, no ambiguity |
| APQC-03 | Availability and integrity | actual files, hash, path, master/derivative chain; no fixture |
| APQC-04 | Rights and privacy | current evidence and combined permissions; no private evidence or secrets in output |
| APQC-05 | Content and voices | accurate scripts, language, VQC consistency, no answer leakage |
| APQC-06 | Timing and triggers | measured durations, no overlap/overrun, pauses protected, replay/mute/navigation tested |
| APQC-07 | Subtitle and accessibility | actual text/audio alignment, readable captions, equivalent instruction, no autoplay assumption |
| APQC-08 | Mix and playback | full listening, no masking/clipping, actual LUFS/true peak when final stereo video, target environment |
| APQC-09 | Output and packaging | actual media opens, duration/format, hashes, manifest, allowed distribution only |
| APQC-10 | Review and release | dated independent reviewer + owner decision, actual version and scope |

## 2. Rights scopes
Require local_production plus every applicable permission (editing, sync_with_visuals, finished_product_distribution, commercial_use, repository_storage, standalone_audio_redistribution, skill_package_distribution, third_party_ai_processing). Unknown, Not allowed, expired, missing conditions or uncertain evidence block that use. Do not assume license of provider software implies license of voice or output; no provider access or personal data transfer. No cloning/training. Follow STEP 3 rights policy and STEP 13 release gate v1.1. Keep raw evidence in controlled local storage.

## 3. Evidence and current status
Record timestamp, actual file, checksum, tool/version, check ID, result, evidence ref, notes, reviewer role, owner decision. Visual QC report uses id/result; per-asset AQC/VQC template uses check_id/status; project APQC uses check_id/status. Never merge statuses across levels. Owner screenshot in conversation showed four technical PASS (format, signal, peak, SHA-256), filename/timeline NOT_RUN, Index/Rights BLOCKED on STEP 13 fixture only. Latest completion message says applications not tested; record screenshot evidence separately, no claim that report saved, Explorer tested, full suite passed or any production audio approved. No new MacBook runtime tested by STEP 14. Final release remains BLOCKED; no audio approved.
