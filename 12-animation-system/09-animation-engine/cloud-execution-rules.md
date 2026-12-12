# Cloud execution rules — v1.0
VINI-MOT-ENGINE-CLOUD-001

Cloud-compatible does not mean connected to or deployed on a cloud service. Configuration keeps cloud_enabled=false. No API keys, billing, networking, external provider, credential handling or publication is implemented. This engine accepts an authorized local filesystem snapshot inside a compatible execution environment only. Owner's MacBook remains a browser/file-management device. No need to download the full library again for this delta.

Before any later remote job, review service eligibility and applicable age requirements, account authorization, asset and font rights (including third-party processing), costs, time/storage/memory quota and retention. Use an authorized private read-only source snapshot; never expose credentials or personal files, make the repository public, or bypass access restrictions. Only a trusted operator/environment may supply the snapshot. Keep private outputs separate from source and clean temporary files only after verifying outputs and backups. Do not upload raw personal recordings. No automatic speech generation, audio activation or approval; TAHAP 25 rights rules remain in force.

## Compatible environment invocation (reference, not a MacBook step)
Use the complete repository snapshot, Python 3.13.5 / Pillow 12.3.0 (observed test versions; other versions untested) and an authorized, available Unicode TrueType font. No font binary supplied. Set FONT and OUTPUT to an existing readable font file and a new output path outside the repository, respectively. These commands are documentation for an already authorized runtime; they do not provision cloud resources or request credentials.

```sh
python -B 12-animation-system/09-animation-engine/preview_renderer.py --pilot --frames 0 270 690 1050 1349 --profile lite --font "$FONT" --output "$OUTPUT"
```

For STEP 11 example 1 (number learning, zero-based index), use `--plan 12-animation-system/08-animation-templates/example-production-plans.json --example 1` instead of `--pilot`. For a new generated plan, use `--plan /path/to/validated-plan.json` without `--example`. Select integer frame list, unique, within range, <=120. Use a new output directory every time. Do not run this command on MacBook for this step.

Report `preview-report.json` includes frame files, byte/pixel SHA-256, profile, font SHA, runtime versions, timing, decoded cache peak and BLOCKED gate. Partial output is not a completed job. No automatic upload or media playback. For further QA, compare reports and inspect frame images at full size. Full contiguous pilot, external cloud execution and final video are out of scope for STEP12.
