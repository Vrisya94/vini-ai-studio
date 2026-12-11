# VINI AI STUDIO — STEP 8 Voice Integration Test Plan

- Document ID: VINI-AUD-VOICE-INT-TEST-001
- Version: 1.0
- Stage: TAHAP 25 — STEP 8
- Scope: proposed pilot, not actual test results
- Prior STEP 7 MacBook inspector: NOT_RUN (owner reported documentation accepted; app not tested)

## Planned test cases

| ID | Test | Pass evidence | Initial status |
|---|---|---|---|
| VI-01 | Four source mappings | Unique Voice IDs, matches baseline profile hashes; no active bindings | NOT_RUN |
| VI-02 | Sample register | 24 exact IDs, texts and paths; 21 primary, 3 optional | NOT_RUN |
| VI-03 | Source rights gate | Actual current evidence and applicable permissions; missing/unknown blocks | NOT_RUN |
| VI-04 | Inspector local | Previously supplied synthetic test tone and local JSON report, no external connection | NOT_RUN |
| VI-05 | Eligible voice import | Actual file decodes; measured format/duration/hash and source reference | NOT_RUN |
| VI-06 | Voice review | AQC and VQC recorded for actual asset/version | NOT_RUN |
| VI-07 | Timing | TEST-006 SC05 actual duration <= 2.7 s, silence 35–40 s; otherwise blocked | NOT_RUN |
| VI-08 | Scope release | Approved and Cleared with exact permissions; no pending asset released | NOT_RUN |

VI-01 and VI-02 are owner/repository checks; packaging validation is separate. VI-03–08 cannot pass on planning metadata. VI-04 uses the original STEP 7 synthetic test tone only, not a voice sample. If Chrome local Web Crypto or decoding fails, record the error; do not disable browser protections. No mandatory check may be skipped to claim release. Record test date, evidence reference, actual outcome and limitations separately. Keep unapproved samples and sensitive evidence outside GitHub.

## Pilot order

1. Check four profiles and register; verify inspector with the STEP 7 test tone (optional now, required before relying on inspector).
2. When authorized non-private voice files become available, start with required primary-language samples for VOICE-001 (5), then VOICE-002 (6), VOICE-003 (6), VOICE-004 (4). Test the 3 optional English samples separately.
3. No file available: keep Planned/Pending. No approved pilot, source or runtime claim.
4. Complete STEP 9 QC implementation and later actual tests before final audio library release.

References: [Integration guide](../../voice-library-integration.md), [Source map](../../01-voice-library/voice-source-map.json), [Sample register](../../01-voice-library/voice-sample-register.json), [Voice QC](../../06-audio-production/quality-control/voice-quality-checklist.md), [Import inspector](../../06-audio-production/scripts/audio-import-inspector.html).
