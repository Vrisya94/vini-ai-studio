# Hybrid Cloud-Based Motion Architecture
Document ID: VINI-MOT-CLOUD-001 | Version 1.0 | TAHAP 26 STEP 2

## Decision and scope
Owner approved Hybrid Cloud-Based Production due to storage limits on MacBook M1 (2020), 8 GB, macOS 12.2.1. Storage capacity/free space not independently verified. No OS upgrade, local rendering, local TTS, Python/FFmpeg/Blender install or benchmark required. Local HTML preview optional; MacBook benchmark NOT_RUN. This addendum supersedes only STEP 1 execution profile requirements; the original audit, asset limitations and visual/audio contracts remain valid.

## Responsibilities
1. MacBook: edit brief, review small metadata, manage GitHub commits. No full library re-download needed for each task.
2. Private GitHub: source of truth for versioned assets and rules. Pin an authorized repository snapshot/commit for each job; resolve exact indexed paths and verify SHA-256. Actual private repository not accessed in this audit.
3. Portable motion engine (future STEP 12): evaluate scene at absolute frame time, decode only scene assets, use bounded cache, release memory after use. No hard dependency on a Mac-specific path. Preview and rendering adapters separate from declarative motion data.
4. Cloud execution adapter (candidate only): authorize access to private files with least privilege, read-only inputs, temporary workspace, network disabled where feasible. Check service eligibility, budget, storage limits, retention and permissions before executing any job. No credentials in Git, prompt, logs or package. No public repository conversion required. No provider or billing activated. Cloud runtime and renderer NOT_RUN.
5. Output: review small reports and preview first, store media privately in controlled artifact storage, verify before download, then remove temporary workspace. Retention/cleanup and quota checks are mandatory before a future job. Do not automatically publish, use external processing without appropriate permission, or delete verified backups.

## Editions (future STEP 15)
Full Master: retain 282 original PNG and 404 planned Audio IDs plus all source documentation; snapshot hashes and manifest. Cloud Lite: instructions, index metadata, templates and portable tools, selectively include verified assets; list missing/excluded files and required access. Target ZIP <= 10 MB as an internal design goal, not a service limit or guarantee. Check uncompressed bytes separately against the chosen eligible runtime. A private GitHub path is not an access grant. Without authorized source bytes, stop affected rendering and output plan/missing-assets report. Do not claim upload compatibility or execution success before actual tests.

## Audio and release
Use `../05-audio/audio-production-rules.md` and release gate v1.1. Current audio mode plan_only for voiced pilot. No WAV/MP3 actual. No automatic TTS, audio substitution, lip sync or publication. External processing requires verified scope and rights evidence. Final MP4 and mixing remain TAHAP 27. Cloud execution must not bypass rights/QC. Status BLOCKED for pilot release. Standalone silent visual drafts may be reviewed as drafts, never mislabeled as narrated final video.
