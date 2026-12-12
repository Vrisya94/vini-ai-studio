# Audio Import QC v1.0
Namespace VID-AIQC (distinct from historical AQC/VQC).

| ID | Check | Scope |
|---|---|---|
| VID-AIQC-01 | Pinned source baseline | 10 v4 sources + 30 prior video files |
| VID-AIQC-02 | Audio inventory | 404 unique Planned IDs, empty rights register |
| VID-AIQC-03 | Input format and decode | WAV PCM / MP3 synthetic fixtures only |
| VID-AIQC-04 | Source integrity | SHA-256, bytes, exact PCM sample counts |
| VID-AIQC-05 | Signal and master candidate | Sample peak, full-scale samples, silence, target format and timing |
| VID-AIQC-06 | Rights scope | Simulated metadata checks, not clearance |
| VID-AIQC-07 | Fixture staging | Private copy, no overwrite, checksum |
| VID-AIQC-08 | Derivative lineage | Structural validator; invalid fixture chain tested; positive real chain NOT_RUN |
| VID-AIQC-09 | Human content and listening review | NOT_RUN |
| VID-AIQC-10 | Production audio and rights release | BLOCKED |

Sample peak is not true peak or integrated loudness. Full-scale samples are a warning, not proof of all clipping. Silence flag detects exact zero only. MP3 decoded signal may include codec effects. Not a forensic validator. Decoder limits are internal, not OS-enforced sandboxing; use trusted authorized sources and bounded runtime. WAV strict RIFF length and Python wave reader may reject otherwise valid files; review in STEP 4 rather than renaming. No automatic gain, trim, resampling, conversion of production source, voice generation, subtitle alignment or publication. Production files must not be stored in GitHub until the separate repository_storage permission is cleared and explicitly authorized.
