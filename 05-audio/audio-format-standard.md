# VINI AI STUDIO — Audio Format Standard

- Document ID: VINI-AUD-FMT-001
- Version: 1.0
- Stage: TAHAP 25 — STEP 2
- Status: Proposed baseline — pending owner approval
- Repository path: `05-audio/audio-format-standard.md`
- Companion: [Audio Architecture](audio-architecture.md)

## 1. Scope

Internal studio targets for educational media and future video production. These are proposed house standards, not a claim of an external platform's mandatory specifications. Preserve source audio in its actual original format in protected storage; exporting to a higher sample rate or bit depth does not restore lost detail.

## 2. Master and distribution formats

| Property | Production master | Distribution / preview |
|---|---|---|
| Container / codec | WAV, linear PCM signed 24-bit | MP3, or WAV PCM when needed |
| Sample rate | 48,000 Hz | Prefer 48,000 Hz; target-specific exceptions documented |
| Speech channels | Mono | Mono |
| Music channels | Stereo when source is stereo | Stereo |
| SFX channels | Mono or stereo according to content | Same as appropriate |
| Bit depth | 24-bit PCM | MP3: not applicable; WAV: 16 or 24-bit |
| MP3 bitrate | Not applicable | Suggested 128 kbps mono speech, 192 kbps stereo music |
| Integrity | SHA-256 per file | Separate SHA-256 per derivative |

Do not repeatedly encode lossy formats. Derive MP3 from approved WAV master whenever possible. Use a lossless WAV variant for sample-accurate timing or seamless looping where needed. For tools limited to 16-bit, preserve original resolution and document the limitation; a 24-bit export is a workflow format, not improved original quality. Use dither once when reducing PCM bit depth where appropriate. Do not convert mono to fake stereo merely to meet a target.

## 3. Recording and loudness targets

- Capture speech in a quiet environment with stable microphone distance. Use a comfortable speaking/listening level.
- Suggested raw recording peak range: -18 to -6 dBFS for speech; never clip at 0 dBFS. Quiet raw recordings can be adjusted later if noise permits.
- For edited narration masters, retain headroom; suggested sample peak at or below -3 dBFS. Remove distracting clicks, unintended long silence and excessive noise without damaging articulation.
- Final assembled educational stereo video/preview mix: initial house target -16 LUFS integrated, tolerance ±2 LU, true peak at or below -1 dBTP. This is a starting mix target, not a broadcast or platform certification; re-evaluate when publishing requirements are known.
- For short pronunciation clips or very short effects, integrated loudness may be unreliable. Use peak checks and compare perceived level against an approved reference. Do not force every sound effect to the same loudness.
- Music and effects must not mask the narration. Start with music well below speech, listen to the full mix, and reduce further as necessary. Avoid abrupt loud sounds or startling feedback. No negative or shaming sound cues.
- Measure actual values if available; distinguish sample peak (dBFS), true peak (dBTP), and integrated loudness (LUFS). If not measured, report `Not tested`, not PASS. Listening QC remains required even if numerical checks pass.

## 4. Speech, language and timing

| Category | House target |
|---|---|
| Character voice | Friendly, expressive, clearly articulated fictional voice |
| Narration | Natural pace; pilot around 100–130 words/minute, adjust after listening |
| Indonesian | `id-ID` |
| English | `en-US` as provisional consistency choice; other accents may be approved later |
| Pronunciation | One concept per clip, clear letter name or word; separate phonics variants |
| Leading/trailing silence | Trim unintended silence; suggested 0.10–0.25 s on each side when useful |
| Storyboard timing | Measure actual clip duration including silence; preserve explicit response pauses |
| Transitions | Short gentle fades where needed; avoid cutting phonemes |

Initial narration pilot is TEST-006, six scenes with planned windows 5, 7, 10, 10, 8 and 5 seconds. Scene 5 has a planned five-second answer pause, leaving about three seconds for its spoken prompt and any other within-scene cue. If a natural reading does not fit, flag the scene and revise script/timeline with owner approval. Do not certify 45-second synchronization before assembling and measuring it.

## 5. File naming and versioning

| Role | Example filename |
|---|---|
| Character sample | `voice-001-kaysan-greeting-id-v1.wav` |
| Narration | `nar-002-sc01-id-v1.wav` |
| Pronunciation | `pron-animal-cat-id-v1.wav` |
| Feedback effect | `sfx-feedback-correct-v1.wav` |
| Background music | `mus-001-opening-v1.wav` |
| Distribution | `nar-002-sc01-id-v1.mp3` |

Lowercase ASCII, hyphens, no spaces; use stable IDs in metadata. New content revisions get new versions (`v2`, `v3`); file-format variants retain the content version but have individual checksums. Do not overwrite approved masters. Store files under their appropriate library path and master/distribution subfolder when created.

## 6. Storage estimates

Uncompressed PCM payload = sample rate × bytes per sample × channels × seconds. At 48 kHz / 24-bit, 45 seconds is approximately 6.48 MB mono or 12.96 MB stereo; MP3 at 192 kbps is about 1.08 MB. Actual sizes include container headers/metadata and may vary. MB here means 1,000,000 bytes. Long recordings and multitrack sources may be held in local backed-up storage rather than GitHub; choose storage policy in later steps.

## 7. Technical QC checklist

| ID | Check | Required evidence |
|---|---|---|
| AQC-01 | Source and rights | Non-sensitive rights reference and approved scope |
| AQC-02 | Decoding | File opens and plays end to end |
| AQC-03 | Codec, sample rate, bit depth, channels | Actual measured metadata; documented exceptions |
| AQC-04 | Signal integrity | No clipping, audible glitches or unexpected truncation |
| AQC-05 | Level | Peak / loudness where applicable, plus listening check |
| AQC-06 | Content and pronunciation | Transcript/word matches approved script |
| AQC-07 | Child-friendly audio | Comfortable tone, no startling effects, clear speech |
| AQC-08 | Timing | Measured duration, intended pauses, scene fit |
| AQC-09 | Identity and naming | Correct IDs, paths, version and derivative relation |
| AQC-10 | Integrity | File size and SHA-256 recomputed against index |
| AQC-11 | Compatibility | Test target playback or production environment |
| AQC-12 | Owner approval | Dated listening acceptance; exceptions documented |

For every check use PASS, FAIL, NOT_RUN or NA with reason. Rights clearance, critical signal integrity, educational accuracy and owner approval cannot be skipped for release. Technical pass does not substitute for rights clearance. No checks are marked PASS by this template.

## 8. Rights and privacy guardrails

Use only original or appropriately licensed material with documented permission for the intended use. Prefer adult performers or licensed synthetic fictional voices; do not imitate or clone an identifiable child's voice. Keep raw private audio and consent evidence outside GitHub, with controlled access and backup. Do not upload passwords, tokens or personal documents. STEP 3 will define the detailed rights policy before recording or generation begins.

## 9. STEP 2 completion and change control

Review and approve this standard alongside `audio-architecture.md`. No audio files, index entries or technical QC results are created in this step. If the later tool or listening tests require a different format or loudness target, record the exception and increment this document's version rather than silently changing the baseline. Existing visual library and FULL EDITION v2.0 remain untouched.
