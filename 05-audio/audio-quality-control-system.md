# VINI AI STUDIO — Audio Quality Control System

- Document ID: VINI-AUD-QC-SYS-001
- Version: 1.0
- Stage: TAHAP 25 — STEP 9
- Status: Implementation candidate; MacBook runtime NOT_RUN

## 1. Scope
Provider-neutral manual inspection of authorized external audio; no TTS, provider calls, conversion, or automatic publication. Use only synthetic fixtures or audio already permitted for local inspection. Do not upload private recordings, identifiable child voices, consent evidence, credentials or private links. STEP 7 inspector remains intact; this is a separate, more detailed tool.

## 2. How to run
Open [audio-qc-validator.html](06-audio-production/scripts/audio-qc-validator.html) locally in Chrome. Select a planned Audio ID (24 voice samples and six TEST-006 narration clips, embedded from STEP 8 and 7), or Test fixture. Select a local authorized file, optional independent expected SHA-256 and intended destination. Optionally load the non-sensitive rights register. Click Inspect, review results, play only at a comfortable level if desired, export JSON. Do not use a fixture for production. No network requests; no local storage persistence. The report stays local until reviewed for permission and privacy.

## 3. Automated checks
- Read WAV RIFF little-endian integer PCM, including supported WAVE_FORMAT_EXTENSIBLE PCM with equal valid/container bits. Validate chunk bounds, block alignment, byte rate and sample frames. Unsupported codecs/containers fail master validation, not necessarily corrupt files.
- For voice/narration, master target 48 kHz, signed 24-bit PCM, mono. MP3 can be decoded for intake only; original sample rate, channels, bit depth and bitrate are not inferred from browser decoding. WAV 16-bit and other non-target formats need approved processing/review; no conversion is performed.
- SHA-256 computed over exact source bytes; compare to independent expected hash. No reference means NOT_RUN, not PASS. Maximum file size 50 MiB; intended for short clips.
- PCM sample peak and RMS in dBFS, exact rail hits, silence; null dBFS represents digital silence. Edited speech target peak <= -3 dBFS (house target); rail hits fail signal screening. A quiet clip may require listening, and no rail hits does not prove no distortion. MP3 decoded metrics are informational only. No LUFS, true peak, noise detection, or pronunciation automation.
- TEST-006 timing: compare full measured WAV duration including edge silence against the exact STEP 7 narration window, including SCENE-005 2.7 s and protected response pause 35–40 s. Pass only means this clip fits the allocated window, not rendered synchronization. Other samples have no embedded scene timing; review applicable timing manually.

## 4. QC report and release
The report records automated subchecks separately from AQC/VQC. All 18 full checks remain NOT_RUN unless independently reviewed (a separate human record); a failed subcheck may flag the related AQC as FAIL. Format/peak/timing checks do not certify listening. See [release rules](06-audio-production/quality-control/audio-release-gate-rules.md) and [report template](06-audio-production/templates/audio-qc-report-template.json). No automatic modification of rights register, index, voice profiles or GitHub. Release always BLOCKED in v1.0 because Master Audio Asset Index and full verified review are not integrated. A scope preflight may be eligible for manual review, never permission by itself.

## 5. Acceptance
Upload only new files. Execute fixture tests in [test plan](07-audio-testing/runtime-tests/step09-audio-qc-test-plan.md). Record actual MacBook results separately; STEP 7 remains NOT_RUN until independently tested. Existing FULL EDITION v2.0 and visual assets unchanged. STEP 10 may proceed as documentation, but runtime and release are not approved until evidence exists.

## References
- [Audio Format Standard](audio-format-standard.md)
- [Rights policy](audio-rights-policy.md)
- [Rights register](audio-rights-register.json)
- [Voice Quality Checklist](06-audio-production/quality-control/voice-quality-checklist.md)
- [Voice Integration](voice-library-integration.md)
- [Production plan](06-audio-production/templates/audio-production-plan.json)
