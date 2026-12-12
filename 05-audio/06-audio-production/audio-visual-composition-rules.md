# VINI AI STUDIO — Audio–Visual Composition Rules

- Document ID: VINI-AUD-AV-COMP-001
- Version: 1.0
- Stage: TAHAP 25 — STEP 14
- Status: Ready for Review (documentation only)

## 1. Composition and triggers
Keep visual canvas, xywh slots, layer order, character identity, alpha/aspect ratio and readability from `11-production-system/scene-composition-rules.md`. Audio is a separate track manifest; no implication of mouth rigs, lip sync, motion or rendered video from static PNG. Voice/narration, pronunciation, SFX, ambience and music tracks use independent IDs and gains. Pronunciation on explicit learner request, after answer where necessary; narration on page/slide/scene entry or replay; interactive effects by event ID only. Stop old audio on navigation/restart, avoid competing voices, offer mute/replay and equivalent text. Do not reveal answers via speech, SFX or captions before response.

## 2. Timeline and subtitle
For fixed scene timing, use half-open windows [start,end), measure actual clip duration including silence and fades. Verify scene_start <= cue_start < cue_end <= scene_end; cue_start + actual_duration <= cue_end. Check all overlapping tracks; no spoken overlap unless explicitly designed and reviewed, no additional audio in protected pauses. If clip does not fit, block cue and review script/timing with owner; never silently cut or accelerate speech. Nonfixed page/slide/event timing remains null until actual durations and behavior known. Subtitle timing from actual utterances only after audio review; planned SRT is draft, no claim of word-level alignment. Use UTF-8 SRT, increasing nonoverlapping timestamps, accurate readable lines, safe position, no duplicate labels or answer leak.

## 3. TEST-006 baseline
Preserve 45 s, 1920×1080, six narration windows: 0.4–4.6, 5.4–11.5, 12.5–20.5, 22.4–30.5, 32.3–35, 40.2–44.5. Preserve 35–40 s fully silent response pause. Proposed SFX: ui.start 0–0.4, transition.page_turn 5–5.4, transition.sparkle 44.5–45; all disabled until approved. MUS-004 candidate disabled; do not squeeze 10-second themes into short gaps. See exact scene map and cue mapping STEP 10/12. New worked plan copies IDs and source timing, not actual audio placement. Review pace when recordings exist.

## 4. Mix and measurement
Follow STEP 12 audio-mixing-rules.md: gain offsets voice/phrases 0 dB, music -20 dB, short SFX -12 dB, ambience -24 dB; optional additional music duck -6 dB with attack 0.2 s/release 0.5 s. These are starting faders, not measured loudness. Keep speech intelligible, avoid startling audio, verify actual loop points/fades and track overlap. WAV 48 kHz/24-bit mono speech; music/SFX mono/stereo according to source; no fake stereo. Edited narration peak <= -3 dBFS, final stereo mix target -16 LUFS integrated ±2 LU and true peak <= -1 dBTP. Measure actual assembled mix with suitable tool; sample peak/RMS are not LUFS/true peak. No conversion or rendering supplied by STEP 14. Record NOT_RUN for unmeasured results.
