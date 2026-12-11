# VINI AI STUDIO — Voice Quality Checklist

- Document ID: VINI-AUD-VOICE-QC-001
- Version: 1.0
- Stage: TAHAP 25 — STEP 5
- Status: Template only — no tests performed

## 1. Apply per actual sample and version

Copy this checklist for each produced sample; do not edit baseline evidence or mark planned samples PASS. Record voice ID, audio ID, version/variant, file reference, date and reviewer role (non-identifying), rights reference, actual measurements and listening notes. Use PASS, FAIL, NOT_RUN or NA (with reason); initial results are NOT_RUN. NA is not a substitute for a failed or mandatory check. Review at a comfortable comparable playback level. No voice cloning or collection of identifiable children's recordings.

| ID | Required evidence / pass condition | Initial |
|---|---|---|
| AQC-01 | Verified evidence and permission scopes for actual source, asset/version/variant and intended use; conditions met | NOT_RUN |
| AQC-02 | Decode and play entire clip | NOT_RUN |
| AQC-03 | Actual codec, sample rate, bit depth, channels measured; documented approved exception if needed | NOT_RUN |
| AQC-04 | No clipping, audible artifacts, unexpected truncation or distracting noise | NOT_RUN |
| AQC-05 | Measured sample peak and listening; final mix LUFS/true peak only when applicable, record unmeasured values | NOT_RUN |
| AQC-06 | Correct transcript, language, natural pronunciation; language reviewer if needed | NOT_RUN |
| AQC-07 | Clear, age-appropriate delivery, comfortable tone, no startling or shaming cues | NOT_RUN |
| AQC-08 | Actual duration including edges, required pauses and scene fit when applicable | NOT_RUN |
| AQC-09 | Correct voice/audio IDs, filename, version, variant and master linkage | NOT_RUN |
| AQC-10 | Actual byte size and SHA-256 recomputed; before index exists compare against recorded baseline and recheck index at STEP 15 | NOT_RUN |
| AQC-11 | Actual playback and target environment test, scope stated | NOT_RUN |
| AQC-12 | Dated owner listening approval and exceptions documented | NOT_RUN |

## 2. Voice-specific listening review (additional, not a replacement for AQC)

| ID | Test | Initial |
|---|---|---|
| VQC-01 | Matches role identity and approved tone; no identifiable imitation | NOT_RUN |
| VQC-02 | Consistency across greeting, explanation, question and feedback as applicable | NOT_RUN |
| VQC-03 | Natural pace, pauses and breathing; no forced pitch or speed | NOT_RUN |
| VQC-04 | Language-specific pronunciation; English accent reviewed separately | NOT_RUN |
| VQC-05 | Clear and supportive question, retry or praise; no answer leakage before response window | NOT_RUN |
| VQC-06 | Comparable perceived volume and intelligibility across samples | NOT_RUN |

## 3. Voice-level decision

A primary-language pilot includes all required (non-optional) samples for that voice; do not count optional language pilots as completed unless separately tested. Evaluate cross-clip consistency using the same role profile. If changing voice source, model, material settings or content, version the relevant sample/profile and repeat applicable checks. Technical and listening failures require revision or rejection; mandatory checks may not be NA. Record pending checks accurately. Document scope, conditions, approved sample IDs and exact versions, source and rights reference, and review date. No actual audio may be released until Approved and Cleared with verified intended-use permission, applicable conditions and all required QC completed. Repository upload additionally requires repository_storage Allowed. Unapproved samples and personal evidence remain in protected local storage. Any mandatory index verification not yet possible must be completed before release using the index.

## 4. Blank decision record (copy locally)

| Field | Actual result |
|---|---|
| Voice ID / primary language | |
| Required samples passed / total | |
| Optional languages tested / scope | |
| Approved sample IDs, versions and variants | |
| Rights ID / applicable permissions | |
| AQC / VQC findings and exceptions | |
| Technical and listening evidence reference | |
| Source and model / tool version | |
| Reviewer role / date | |
| Owner decision | Pending |
| Asset status / license status | Planned / Pending |

## 5. References

- [Audio Architecture](../../audio-architecture.md)
- [Audio Format Standard](../../audio-format-standard.md)
- [Audio Rights & License Policy](../../audio-rights-policy.md)
- [Rights Register](../../audio-rights-register.json)
- [License Metadata Template](../../audio-license-metadata-template.json)
- [Voice Style Guide](../../voice-style-guide.md)
- [Voice Test Script](../templates/voice-test-script.md)
