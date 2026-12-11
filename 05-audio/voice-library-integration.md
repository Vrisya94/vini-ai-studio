# VINI AI STUDIO — Voice Library Integration

- Document ID: VINI-AUD-VOICE-INTEG-001
- Version: 1.0
- Stage: TAHAP 25 — STEP 8
- Status: Documentation ready for owner review; no audio, active provider binding or verified rights.

## 1. Scope

Use the Hybrid manual-import architecture approved in STEP 6–7. This is an additive layer over the four STEP 5 profiles, not a replacement. No TTS installation, cloud connection, account setup, API key, voice cloning or identifiable voice imitation. PROVIDER-001 remains a conditional candidate only (disabled); PROVIDER-002 is a provider-neutral alternative (also disabled until reviewed). Accept only already supplied non-private audio with verified permission for the intended use. Any age-restricted service must remain outside this workflow; independent eligible adult operators must meet all applicable terms and child-directed-use requirements. No bypass or shared account.

## 2. Voice map and planned samples

| Voice ID | Primary language | Primary samples | Optional English pilots |
|---|---|---:|---:|
| VOICE-001 Kaysan / CHAR-001 | id-ID | 5 | 1 |
| VOICE-002 Indonesian Narrator | id-ID | 6 | 0 |
| VOICE-003 English Narrator | en-US | 6 | 0 |
| VOICE-004 Educational Guide | id-ID | 4 | 2 |
| Total | | 21 | 3 |

The [source map](01-voice-library/voice-source-map.json) records references and exact profile SHA-256 values for the supplied STEP 5 release. These are document hashes, not audio hashes. The [sample register](01-voice-library/voice-sample-register.json) preserves all 24 planned Audio IDs, transcripts, language, directions and names. Optional English tests do not count as primary-language completion. No voice source has been selected or approved. A preset voice is not exclusive intellectual property of the studio.

## 3. Integration workflow

1. Identify the existing Voice ID and planned Audio ID; do not invent a new ID for an existing script. Use an original consenting adult performance or other lawfully supplied non-private audio with documented source.
2. Review the rights register and exact use scope before processing. If absent, pending, disputed or restricted, stop; keep the file outside the production workflow. No personal voice recordings, consent documents, secrets or unapproved samples in GitHub.
3. For an eligible file, use the STEP 7 inspector locally after its runtime is verified. Preserve original source bytes in protected storage; record actual metadata and SHA-256. Inspector output is evidence, not approval. No conversion is implemented in STEP 7.
4. When authorized and tools are available, prepare the production master to WAV PCM 48 kHz / 24-bit mono. Preserve provenance; conversion does not improve source quality. Distribution MP3 is a separate derivative with its own hash and parent master hash.
5. Copy the [integration record template](06-audio-production/templates/voice-integration-record-template.json) locally. Record actual measurements, rights reference, exact variant/version, technical and listening evidence. Complete AQC-01–12 and applicable VQC-01–06. Recompute SHA-256 independently before release; a checksum alone is not QC.
6. Review the voice across all required primary-language samples; optional languages separately. Record dated owner decision and precise rights scope. The source map, register and original profile must remain consistent through versioned updates; do not silently overwrite approved bytes or baseline documents.
7. Only approved and cleared variants with explicit relevant permissions may enter the future audio index at STEP 13. Until then, planned or pending entries are not playable production assets. GitHub storage, distribution in a Skill, commercial use and third-party AI processing each require their own permission.

## 4. Paths and timing

JSON paths are relative to `05-audio/`, not the JSON file. Planned master paths in the register do not exist yet; create master/distribution folders only when there is eligible approved content. The voice test `AUD-VOICE-001-QUESTION-ID` retains STEP 5 maximum 3 seconds. TEST-006 production narration `AUD-NAR-002-SC05-ID` is a separate asset, with a stricter window 32.3–35 seconds (2.7 seconds), including clip edges. Keep 35–40 seconds free for the response. A passing voice test is not automatic approval for the narration; revise script/timeline with owner approval if natural speech cannot fit.

## 5. Acceptance and next steps

STEP 8 documentation acceptance: four source map entries, 24 unique planned sample records, one blank integration template, one test plan, and this guide. All existing STEP 1–7 files remain unchanged. STEP 7 inspector MacBook runtime is NOT_RUN according to owner report; STEP 8 has no actual imported voice or QC results. STEP 9 will develop the QC system. No provider, voice or production release is certified by documentation acceptance. Audio Ready Edition v3.0 remains a future package; no live Claude test or video rendering here.

## References

- [Architecture](audio-architecture.md) · [Format](audio-format-standard.md) · [Rights policy](audio-rights-policy.md) · [Rights register](audio-rights-register.json)
- [Voice style guide](voice-style-guide.md) · [Voice test script](06-audio-production/templates/voice-test-script.md) · [Voice QC checklist](06-audio-production/quality-control/voice-quality-checklist.md)
- [Provider config](audio-provider-config.json) · [Import rules](audio-import-rules.md) · [Integration rules](audio-integration-rules.md) · [Narration plan](06-audio-production/templates/audio-production-plan.json)
- [STEP 8 pilot plan](07-audio-testing/runtime-tests/step08-voice-integration-test-plan.md)
