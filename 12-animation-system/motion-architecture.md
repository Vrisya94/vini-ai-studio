# VINI AI STUDIO — Motion Architecture

Document ID: VINI-MOT-ARCH-001 | Version 1.0 | TAHAP 26 STEP 1

## Baseline

Read `../10-asset-index/master-asset-index.json`, `../05-audio/audio-asset-index.json`, `../05-audio/06-audio-production/templates/TEST-006-unified-production-plan.json` and `../11-production-system/production-system.md` when available in a full merged repository. Audit source is the local v3.0 ZIP, not live GitHub. Original PNG and historical indexes remain unchanged. No audio generation or external API.

## Architecture

Asset ID resolver → verified source PNG → runtime sprite bounds/pivot (future STEP 3) → layered scene → keyframes → preview player → QC → export adapter (TAHAP 27). Separate camera transform, background, object, character and text layers. Render from absolute timeline time to support pause and seek. Reuse decoded images; do not decode all 282 at startup. No raw personal data or external network in preview. Keep text and subtitles readable; avoid rapid flashes and excessive movement.

## Proposed operating profiles

| Profile | Internal canvas | Target preview | Use |
|---|---|---|---|
| Lite | 960 × 540 | 30 fps or better | Start here |
| Standard | 1280 × 720 | 30 fps or better | Only after Lite test |
| Output target | 1920 × 1080 | 30 fps planned | TAHAP 27, not tested |

These are initial design decisions, not a device compatibility guarantee. Exact MacBook chip, RAM, macOS and free space are unknown. 10-second benchmark draws on each requestAnimationFrame, not a fixed 30 fps renderer. Measure average FPS and p95 interval; provisional screening: avg ≥30, p95 ≤50 ms with uninterrupted foreground tab. If lower, reduce layers/resolution and rerun. No guarantee for 45-second scenes or export. Full HD canvas does not increase original pose detail.

## Asset limitations

9 individual poses and 5 individual expressions have transparency. The transparent master may be used as a whole sprite after review. Five other character PNGs are references (including palette), not sprites. Do not overlay whole expression images as mouths or faces; alignment/segmentation not verified. No rig, independent limb layers or viseme sheet is available in this package. No real walking cycles, waving hand animation or lip sync claimed. Runtime crop transforms preserve original bytes.

## Pilot integration

TEST-006 remains six scenes, 45 seconds. Required narration six IDs unavailable, three SFX optional disabled, music disabled, protect 35–40s from speech/cues/music/ambience. No audio substitution. Preview is silent and clearly labeled. Keep planned audio and measured timing separate. Release gate BLOCKED. See `motion-asset-audit.json` for source hashes and audit details.

## Scope of STEP 1

Roadmap, architecture, inventory and benchmark only. Local HTML demo is standalone and embeds original three PNGs, not part of repository documentation ZIP. No change to v3.0 SKILL.md, master indexes or assets. Subsequent stages require separate implementation and tests.
