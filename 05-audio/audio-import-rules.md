# VINI AI STUDIO — Audio Import Rules

- Document ID: VINI-AUD-IMPORT-001
- Version: 1.0
- Stage: TAHAP 25 — STEP 7
- Status: Proposed documentation; no source clearance or actual audio approval.

## 1. Scope and gate
Only already supplied, non-private, authorized WAV or MP3 for local inspection. Unknown or restricted source remains outside the workflow. No uploads to external services, account access, voice cloning, training or personal recordings. Source permission does not automatically cover editing, synchronization, commercial release, repository storage, Skill packaging or third-party AI processing. Check exact scope using the [rights policy](audio-rights-policy.md).

## 2. Inspector behavior
Open the standalone HTML from Finder in Chrome; no installation, server, model or API. File stays in browser memory; no network requests by design. Requires local Web Crypto and browser audio decoding. Maximum 50 MiB per file (inspector design limit, not a provider limit). Reject unsupported extensions, unreadable files and invalid WAV headers. MP3 checks include an ID3 or MPEG sync signature and browser decode; this is not a complete codec forensic validator. Decoded duration is a browser measurement and may vary slightly across decoders. WAV RIFF PCM (format tag 1) or extensible PCM with valid PCM GUID, mono/stereo, 8/16/24/32-bit supported by inspector subject to browser decode; other WAV codecs are not accepted by this version. For MP3, source sample rate, channels, bitrate and bit depth are not inferred from the browser resampled buffer. Bit depth is not applicable to MP3. Use an independent metadata tool later. No resampling or conversion is written to disk. The inspector measures duration and SHA-256 only, with limited WAV header inspection and optional playback. It does not measure clipping, loudness, pronunciation or rights. It does not perform automatic AQC pass.

## 3. Naming and variants
Example `nar-002-sc01-id-v1.wav` from architecture. Stable Audio ID `AUD-NAR-002-SC01-ID`; version `1.0`. Preserve original file as source in protected storage, track source hash in provenance. Only approved `master` and `distribution` variants go into the future audio index; each variant has separate checksum, relative path or opaque storage reference. Never overwrite approved bytes. Master speech target PCM 48 kHz/24-bit mono, distribution MP3 128 kbps as specified by [format standard](audio-format-standard.md). A WAV header matching target does not establish quality or permission.

## 4. Report and privacy
Inspection JSON contains sanitized filename, bytes, SHA-256, duration, available WAV metadata and Pending status. It contains no private full path, account identifier, transcript, or rights evidence. Review filename for personal data before sharing; keep reports locally until cleared. Use the metadata template separately and actual AQC evidence. AQC-10 requires independent recomputation against registered checksum, not merely a hash created on import.

## 5. Error handling
Unsupported or failed decode: do not publish or rename extension to force acceptance. Check original format using a trusted local tool. If Web Crypto is unavailable, stop and use a supported local environment; do not weaken browser security. No conversion, automatic moving of files, final approval or GitHub writes occur.
