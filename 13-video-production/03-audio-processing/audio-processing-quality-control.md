# Audio processing QC — VID-APQC

| ID | Check | Current scope |
|---|---|---|
| VID-APQC-01 | Source and import preflight | Fixture |
| VID-APQC-02 | PCM decode, source peak and silence | Fixture |
| VID-APQC-03 | Explicit boundary trim | Fixture |
| VID-APQC-04 | Channel conversion and severe cancellation guard | Fixture |
| VID-APQC-05 | Resample count and duration budget | Fixture |
| VID-APQC-06 | Gain and full-scale/peak rejection | Fixture |
| VID-APQC-07 | PCM24 master roundtrip and quantization | Fixture |
| VID-APQC-08 | Fixture lineage and repeat checksum | Fixture |
| VID-APQC-09 | Human listening / content / voice | NOT_RUN |
| VID-APQC-10 | True peak and integrated loudness | NOT_RUN |
| VID-APQC-11 | Actual rights, production import and release | BLOCKED |

PASS in the technical report means only the explicitly executed fixture tests passed. No fixture is approved for production. See actual source/master measurements in audio-processing-qc-report.json; source WAV/MP3 and processed WAV are not shipped in the GitHub package.
