# TAHAP 27 — Roadmap v1.0

Owner-approved scope: 12 steps in four phases. STEP 1 technical audit completed; documentation approval pending.

## STEP 1 — Production Audit & Video Architecture
Phase I. Dependencies: v4.0 baseline.

Deliverables: Audit ZIP, source snapshot, baseline, gap, dependency map, standar video.

Acceptance: Checksum dan inventaris cocok; seluruh blocker dicatat; tanpa perubahan v4.

## STEP 2 — Authorized Execution & Runtime System
Phase I. Dependencies: 1.

Deliverables: Capability probe, job manifest, verified staging, batas sumber daya, cleanup.

Acceptance: Fixture encode/decode kecil di runtime berizin; batas disk dan kegagalan teruji. Provider eksternal opsional.

## STEP 3 — Audio Import, Rights & Asset Management
Phase I. Dependencies: 2.

Deliverables: Import register, rights preflight, validator, derivative lineage.

Acceptance: Fixture valid/invalid teruji; file produksi ditolak tanpa hak dan review; bukti privat tetap di luar GitHub.

## STEP 4 — Audio Processing Engine
Phase II. Dependencies: 3.

Deliverables: WAV read, conversion, trim, level, report.

Acceptance: Fixture sintetis teruji; original dipertahankan; tidak memotong suku kata secara otomatis.

## STEP 5 — Actual Kaysan Narration Production
Phase II. Dependencies: 3, 4.

Deliverables: Enam narasi TEST-006, QC pengucapan dan rights.

Acceptance: Enam audio aktual berizin, format, durasi, listening review; jika belum ada, BLOCKED. Fixture bukan narasi.

## STEP 6 — Narration Timing & Audio–Motion Alignment
Phase II. Dependencies: 5.

Deliverables: Measured narration timing, word anchors, conflict checks.

Acceptance: Semua cue masuk budget atau revisi versi yang disetujui; pause 35–40 terlindungi.

## STEP 7 — Final Subtitle Production System
Phase II. Dependencies: 6.

Deliverables: SRT, VTT, segmentation, font/slot review.

Acceptance: Teks dan waktu sesuai ucapan, readable di resolusi target; tanpa bocor jawaban.

## STEP 8 — Audio Mixing & Mastering Engine
Phase III. Dependencies: 4, 6.

Deliverables: Mix WAV stereo, loudness/true peak, silence check.

Acceptance: Master 2.160.000 sample frame/channel untuk pilot 45 s; target house LUFS/true peak dan silence lolos; listening review.

## STEP 9 — Video Encoding & MP4 Export Engine
Phase III. Dependencies: 2, 7, 8.

Deliverables: H.264/AAC MP4, mux, SRT/VTT terpisah, opsi burn-in.

Acceptance: Decode hasil aktual; 1.350 frame 30 FPS, A/V timing dan audio decode diperiksa.

## STEP 10 — Final Video Quality Control
Phase III. Dependencies: 9.

Deliverables: Register VIDQC, integritas, playback, A/V, subtitle, loudness, silence, rights.

Acceptance: Automated checks, human review dan rights dipisahkan; release fail-closed.

## STEP 11 — TEST-006 Final Video Production Pilot
Phase IV. Dependencies: 10.

Deliverables: Video draft 45 s, WAV, SRT, VTT, report.

Acceptance: Semua input aktual sah; decode video/audio, alignment, pause, educational review. Jika audio belum tersedia, pilot final BLOCKED.

## STEP 12 — Custom Skill v5.0 Video Production Edition
Phase IV. Dependencies: 11.

Deliverables: Full Master, Cloud Lite, SKILL, manifests, migration.

Acceptance: Verifier, runtime regression, lisensi redistribusi; bila pilot belum selesai, hanya technical draft, bukan release final.

Progress = owner-approved steps / 12. Never equate roadmap completion or fixture PASS with publication. If actual audio is unavailable, record blocker and only test infrastructure using non-speech fixtures.
