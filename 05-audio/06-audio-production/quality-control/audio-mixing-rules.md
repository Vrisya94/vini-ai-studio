# VINI AI STUDIO — Audio Mixing Rules

- Document ID: VINI-AUD-MIX-001
- Version: 1.0
- Stage: TAHAP 25 — STEP 12
- Status: Proposed mix guidance; no actual mix measured

## 1. Track roles and starting gains

| Track | Initial gain offset | Notes |
|---|---:|---|
| Narration / pronunciation | 0 dB | Reference fader after preparing speech master |
| Background music | −20 dB | Optional; lower further if masking speech |
| Short SFX | −12 dB | Prefer gaps between speech; reduce transients |
| Ambience | −24 dB | Optional; avoid intelligible background conversation |

These are proposed fader offsets, not measured dBFS/LUFS or guaranteed ratios of perceived loudness. Source levels differ. Audition at comfortable volume, set levels per asset; do not normalize every short cue to an identical loudness. When narration is active, optionally apply an additional −6 dB music duck, with initial attack 0.2 s and release 0.5 s, adjusted to avoid audible pumping. Use short fades when appropriate; do not cut spoken syllables. No music, ambience or effects during protected answer pauses in TEST-006. Never use startling or shaming cues. Use only instrumental music, no lyrics or imitations of existing songs.

## 2. Master and final mix standards

Speech master: WAV linear PCM signed 24-bit, 48 kHz mono, edited narration peak <= −3 dBFS. Music stereo when source stereo; SFX mono/stereo as appropriate. Do not upmix mono just to create fake stereo. Distribution music MP3 suggested 192 kbps stereo; SFX lossless WAV where accurate timing/looping is required. Source is preserved; conversion does not restore detail. Separate SHA-256 for each variant, derivative links to master.

Final assembled stereo educational video initial target −16 LUFS integrated ±2 LU (−18 to −14 LUFS), true peak <= −1 dBTP. These are STEP 2 house targets, not external publishing certification. Measure the assembled mix with a suitable loudness/true-peak meter; no clipping or harshness. Sample peak and RMS cannot substitute for true peak and integrated loudness. If a measurement is absent, record NOT_RUN. AQC and listening review required. VQC applies to voice, not music/SFX; AQC-06 for non-speech still checks content suitability and identity, no invented transcript.

## 3. Timeline and game behavior

TEST-006: preserve all six narration windows; proposed SFX cue windows 0–0.4, 5–5.4 and 44.5–45 s. The closing cue placement is an implementation proposal, not an existing recording. Clip tails and fades must fit. Preserve 35–40 s answer pause, and do not introduce music into learning pauses by default. A 10 s opening or closing theme must not be inserted whole in a 0.4/0.5 s cue. Use a separately reviewed excerpt only if editing and sync permission exist, with traceable version/variant and timing. Music is disabled by default for the pilot.

Use event keys for interactive games; one feedback at a time, don't cover the guide or next question. Stop or fade previous ambience/music when changing scenes. Do not loop any asset before checking actual loop points and seam; a planned duration is not an approved loop length.

## 4. Rights and release

Check local production, editing, synchronization, distribution, commercial use, repository storage, standalone redistribution, Skill packaging and external processing separately as applicable. Only Approved audio plus Cleared rights for intended use can enter released products after verified evidence, conditions, exact variant and current review. Original recordings and proof stay outside GitHub. No copying copyrighted songs or unlicensed sound libraries. No account or provider connection is included. STEP 9 validator is voice-focused and recognizes only 30 IDs; STEP 13 must integrate all registers and category-specific audio rules. Do not report music/SFX PASS using the narration-only format target. All STEP 12 records remain Planned, Pending, BLOCKED.

## References
- [Audio Format Standard](../../audio-format-standard.md)
- [Rights Policy](../../audio-rights-policy.md)
- [Release Gate Rules](audio-release-gate-rules.md)
- [Cue Mapping](../templates/audio-cue-mapping.json)
- [Production Template](../templates/sfx-music-production-template.json)
