# VINI AI STUDIO — Voice Style Guide

- Document ID: VINI-AUD-VOICE-STYLE-001
- Version: 1.0
- Stage: TAHAP 25 — STEP 5
- Status: Proposed specification — no voice source or recording approved
- Repository path: `05-audio/voice-style-guide.md`

## 1. Scope

Define repeatable fictional character, narrator and educational guide voice specifications for early childhood learning, including the initial age 4–6 presentation and storyboard pilots. These are creative directions, not an actual voice model or audio. Existing visual CHAR-001 design remains unchanged.

## 2. Voice roles

| ID | Role | Language | Delivery | Continuous narration target |
|---|---|---|---|---|
| VOICE-001 | Kaysan / CHAR-001 | id-ID; en-US planned | Cheerful, curious, warm | 100–120 wpm |
| VOICE-002 | Indonesian narrator | id-ID | Calm, clear storytelling | 100–130 wpm |
| VOICE-003 | English narrator | en-US (provisional) | Friendly, clear vocabulary | 100–120 wpm |
| VOICE-004 | Educational guide | id-ID; en-US as needed | Patient, concise instructions | 100–120 wpm |

WPM is a pilot target for connected speech, not a mandatory rate for isolated words. Use natural breath, pauses and phrasing. Do not force high pitch, change identity, or imitate any real person. A performer may cover multiple roles if each is distinct and approved separately.

## 3. Expression direction

| Expression | Delivery | Avoid |
|---|---|---|
| Greeting | Welcoming, light lift at the start | Shouting |
| Curious | Gentle rising question tone | Startling gasps |
| Explaining | Emphasize one learning word at a time | Rapid listing |
| Question | Clear prompt, then actual response opportunity | Answer leakage |
| Encouragement | Warm appreciation of effort | Shame, pressure, comparisons |
| Storytelling | Smooth pacing, natural variation | Excessive drama |
| Closing | Calm, reassuring cadence | Sudden loud transitions |

Keep background music and effects below intelligible speech. Use brief sentences and avoid patronizing children. Read only the transcript, not delivery cues or filenames.

## 4. Language consistency

- id-ID: clear Indonesian; use standard word forms and verify local pronunciation with a competent speaker.
- en-US: provisional consistent English accent; verify with a competent English speaker. Do not rely on spelling alone; keep consonants and word endings clear.
- Letter names and phonics are distinct concepts. Count lists can use pauses; isolated vocabulary is one concept per clip. Approve bilingual samples separately. Confirm names and unfamiliar words before recording.
- Do not mix languages in a sample unless explicitly scripted; bilingual media may use separate clips.

## 5. Voice source and reproducibility

Choose an authorized adult performer or licensed synthetic voice, no cloning or imitation of identifiable people and no collection of identifiable children's recordings. Keep raw private recordings and consent evidence in protected local storage; GitHub stores non-sensitive references and approved variants only when explicitly permitted. Record source type, provider/model/version and settings where applicable, voice ID, script revision, and rights reference; never invent values. For a changed source or settings, create a new version and repeat relevant listening QC. Verify every intended use against the rights register before production or release. No AI training or cloning.

## 6. Audio targets

Master speech: WAV linear PCM, 48 kHz, 24-bit, mono. Preserve actual original format; conversion does not add source detail. Suggested raw sample peaks -18 to -6 dBFS, edited narration at or below -3 dBFS. Final assembled stereo mix target -16 LUFS ±2 LU, true peak ≤ -1 dBTP, not a target for each isolated voice clip. MP3 distribution 128 kbps mono when suitable. No clipping; keep speech natural. Preserve intentional pauses, trim only unwanted silence (suggested 0.10–0.25 s edges where useful). Follow Audio Format Standard v1.0 for exceptions and actual measurement.

## 7. Workflow

STEP 5: approve documentation only. STEP 6: choose source/method and verify rights for intended activities. STEP 7: prepare toolchain. STEP 8: generate/record separate pilot clips locally; store actual measured metadata. STEP 9: evaluate AQC and voice-specific checks, select approved takes, document approval. Optional language pilots remain Planned until separately tested. Do not register planned samples as actual audio assets. Master Audio Asset Index is STEP 15.

## 8. Profiles and governing documents

- [VOICE-001 identity](01-voice-library/VOICE-001-KAYSAN/voice-identity.md) · [JSON profile](01-voice-library/VOICE-001-KAYSAN/voice-profile.json)
- [VOICE-002 identity](01-voice-library/VOICE-002-NARRATOR-ID/voice-identity.md) · [JSON profile](01-voice-library/VOICE-002-NARRATOR-ID/voice-profile.json)
- [VOICE-003 identity](01-voice-library/VOICE-003-NARRATOR-EN/voice-identity.md) · [JSON profile](01-voice-library/VOICE-003-NARRATOR-EN/voice-profile.json)
- [VOICE-004 identity](01-voice-library/VOICE-004-EDUCATIONAL-GUIDE/voice-identity.md) · [JSON profile](01-voice-library/VOICE-004-EDUCATIONAL-GUIDE/voice-profile.json)
- [Audio Architecture](audio-architecture.md)
- [Audio Format Standard](audio-format-standard.md)
- [Audio Rights & License Policy](audio-rights-policy.md)
- [Rights Register](audio-rights-register.json)
- [License Metadata Template](audio-license-metadata-template.json)
- [Voice Test Script](06-audio-production/templates/voice-test-script.md)
- [Voice Quality Checklist](06-audio-production/quality-control/voice-quality-checklist.md)
