# VINI AI STUDIO — Animation Quality Control v1.0
TAHAP 26 STEP 13. Additive to STEP 12; do not replace any historical files. The 192 earlier animation files, 282 PNG, 404 planned Audio IDs and 36 Motion IDs are unchanged. The renderer remains silent, network-free, draft-only. No MacBook installation required.

## Components
- `09-animation-engine/qc_frame_renderer.py`: QCSession wraps Engine and validates the original plan via Engine.session. It reuses verified loader, sprite affine, screen text and transition compositor. Number panel on by default for eligible Number Learning; optional off for comparison. Original Engine remains unchanged.
- `09-animation-engine/educational_content_panel.py`: Z10 panel for generated TPL-ANIM-NUMBER-001, static camera only.
- `10-animation-testing/qc/quality_validators.py`: projected bounds, background coverage, screen separation, PNG roundtrip, contrast proxy, continuity and protected-state helpers.
- `10-animation-testing/test-animation-qc.py`: repeatable offline QC in a compatible authorized execution environment. Requires complete repository and runtime font, not standalone ZIP. The supplied report records actual tests, not final approval.
- `10-animation-testing/qc/animation-qc-dashboard.html`: standalone read-only report viewer, embedded report, optional local JSON import. No network, no render, no approval action.

## Runtime contract
From the complete repository, an authorized compatible Python/Pillow environment can import Engine and QCSession from the 09-animation-engine directory. `QCSession(engine, plan, profile).render(frame)` returns RGB PIL image and metadata; caller closes image and engine. Use existing runtime config and limits; this is a single-frame API, not a new batch renderer. STEP12 preview CLI still uses the old renderer. STEP14 must explicitly choose QCSession for improved Number Learning. Pilot remains identical on sampled regression frames.

For development only, the QC runner accepts `--font /path/to/approved-font.ttf --output /new/external/output-dir`. No commands need to run on the MacBook. Output directory must be outside repository and new. No external cloud configured. No audio, MP4 or release. See report for exact coverage.
