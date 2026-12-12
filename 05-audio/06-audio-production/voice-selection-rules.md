# VINI AI STUDIO — Voice Selection Rules

- Document ID: VINI-AUD-VOICE-SELECT-001
- Version: 1.0
- Stage: TAHAP 25 — STEP 14
- Status: Ready for Review (documentation only)

## 1. Voice routing
| Voice ID | Primary language | Additional planned | Role | Continuous speech target |
|---|---|---|---|---|
| VOICE-001 | id-ID | en-US | Fictional Kaysan dialogue, question, celebration | 100–120 wpm |
| VOICE-002 | id-ID | none | Indonesian narration and pronunciation | 100–130 wpm |
| VOICE-003 | en-US | none | English narration and pronunciation | 100–120 wpm |
| VOICE-004 | id-ID | en-US | Guide, activity instruction, supportive feedback | 100–120 wpm |

Targets are indicative from Voice Profiles STEP 5, not measured. Respect the voice_id already assigned to a registered record (e.g. NAR-002 uses VOICE-001, NAR-001/NAR-003 use VOICE-002, NAR-004 uses VOICE-004). For new English speech use VOICE-003 unless an approved role-specific English pilot exists; no automatic translation or voice substitution. All approved language lists and source bindings currently empty. English pilot planning is not approval. Nonverbal SFX/music have null voice_id/language. Use ordered id-ID then en-US where bilingual teaching is requested; keep separate clips, not mixed-language text in a single pronunciation record.

## 2. Source and quality
Read exact profile, `05-audio/voice-style-guide.md`, voice-source-map and voice-quality-checklist. A fictional character is not an identifiable child's voice. No cloning or imitation, no personal recordings/identity data. Use natural comfortable range, no forced toddler pitch or artificial speed. Audio must be lawfully supplied with verified source and rights; no provider activation or account/API workflow in this system. Voice ID is internal role identity, not an external service voice ID. Check cross-clip consistency, transcript, language, tone, pacing, and intelligibility. Perform applicable VQC-01–06 and AQC-01–12. Voice source/model/settings changes require a reviewed version and new checks; do not carry over approval.

## 3. Missing speech
Return a pending script and exact planned ID when available, or a new script candidate with null audio_id when no record matches. Do not substitute English for Indonesian or a narrator for Kaysan without explicit review. For essential audio block final media; for optional audio use accepted silent/text fallback. Do not claim recorded speech based on text or synthetic test tones.
