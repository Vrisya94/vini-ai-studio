# VINI AI STUDIO — Audio Asset Selection Rules

- Document ID: VINI-AUD-SELECT-001
- Version: 1.0
- Stage: TAHAP 25 — STEP 14
- Status: Ready for Review (documentation only)

## 1. Resolution order
Use `05-audio/audio-asset-index.json` exact audio_id first; then narrow by category, language, voice_id, related_project and scene_id, concept_id, or event_key as appropriate. For pronunciation resolve exact Visual Asset ID using `05-audio/visual-audio-link-index.json` → pronunciation_audio_ids[language]; never treat context_audio_ids as pronunciation. For a game or effect resolve event_map by exact event_key, not list position. Check requested language, transcript/meaning, version, category, and role before selection. Do not use fuzzy match alone as final resolution. Missing/ambiguous IDs produce a missing record or alternatives, not a fabricated ID/path. Keep tentative new script separate from registered identities until approved and registered.

## 2. Worked selection examples (planning only)
| Intent | Lookup | Result |
|---|---|---|
| Bilingual apple flashcard | GFX-FRUIT-APPLE-BILINGUAL | AUD-PRON-FRUIT-APPLE-ID then AUD-PRON-FRUIT-APPLE-EN |
| Cat quiz, answer hidden | GFX-ANIMAL-CAT | AUD-PRON-ANIMAL-CAT-ID only after answer if naming reveals answer |
| TEST-006 question | exact scene SCENE-005 | AUD-NAR-002-SC05-ID |
| Correct feedback | feedback.correct | AUD-SFX-FEEDBACK-CORRECT |
| Calm reading | music.reading | AUD-MUS-004 (optional, disabled in pilot) |

Orange color and orange fruit are separate concepts; do not merge identical spoken spellings. Alphabet entries are letter names, not phonics. Never play answer-revealing pronunciation or narration before the learner has responded. Visual variant rules remain in `11-production-system/asset-selection-rules.md`.

## 3. Availability and release preflight
Selected planned IDs can populate a plan only. For actual use, require matching authoritative current register/index, actual files entry (variant/path/bytes/sha256), status Approved, license Cleared, verified rights for combined use and QC/owner approval. Compare bytes and hashes independently, use the file path in the index relative to 05-audio, not a guessed planned name. Reject absolute paths, traversal and symlink escapes; never modify source files. A package manifest is additional evidence of what is bundled, not a grant of rights. Missing, mismatched, unapproved, unauthorized or ambiguous entries block use. No fixture is a production asset. Required audio missing → plan only for affected audio output; optional audio missing → disclose and omit only with accepted fallback.

## 4. Maintenance
Record chosen ID, source register/version/hash, visual ID or event/scene key, reason, required flag and any fallback. Do not rewrite original metadata from a search result. Source register → reviewed snapshot → validation → rebuild explorers. Existing tools are read-only planning or preflight, not authorization.
