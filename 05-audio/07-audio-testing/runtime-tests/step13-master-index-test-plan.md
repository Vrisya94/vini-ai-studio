# STEP 13 — Master index test plan

Owner MacBook status: NOT_RUN for all tests; prior STEP 7/9/10/11 runtime also NOT_RUN. Local package checks are separate.

| ID | Procedure | Expected | Owner status |
|---|---|---|---|
| MI-01 | Open audio-asset-index.json | 404, imported/approved/released 0 | NOT_RUN |
| MI-02 | Open visual-audio-link-index.json | 282 rows, 253 direct pronunciation mappings, 22 event keys | NOT_RUN |
| MI-03 | Open Explorer HTML locally | 404 results | NOT_RUN |
| MI-04 | Choose music | 6 results | NOT_RUN |
| MI-05 | Filter pronunciation, id-ID, search AUD-PRON-ANIMAL-CAT-ID | 1 result | NOT_RUN |
| MI-06 | Export selection | master-audio-index-selection.json, 1 record | NOT_RUN |
| MI-07 | Open QC v1.1 | 404 IDs plus fixture option | NOT_RUN |
| MI-08 | Reuse STEP 9 clean-1s.wav, fixture mode and expected hash; empty rights register | format/signal/peak/hash PASS; release BLOCKED | NOT_RUN |
| MI-09 | Select music ID with authorized synthetic stereo fixture | format PASS if 48 kHz/24-bit; fixture name mismatch, release BLOCKED | NOT_RUN |
| MI-10 | Select SC05 and long-4s.wav test fixture | timeline FAIL; no release | NOT_RUN |
| MI-11 | Select actual planned ID, attach shipped index + empty rights register | index and rights BLOCKED | NOT_RUN |
| MI-12 | Export QC report | audio-qc-report-v1.1.json | NOT_RUN |

No fixture is production audio. Do not play clipped fixture; no upload to GitHub. Save reports locally.
