# VINI AI STUDIO — Production Quality Control

Document ID: SYS-QC-001 | Version: 1.0 | Ready for Review

## 1. Status and evidence

Use `PASS`, `FAIL`, `NOT_RUN`, or `NA` (reason required). Do not infer pass from a planned check. Any applicable FAIL or NOT_RUN in release gates blocks release. If only a plan exists, mark output tests NOT_RUN and status `Plan Only`. Technical checks are not owner approval. Release only after required checks pass and owner approves actual output. Never edit old source hashes or reports to hide a mismatch.

## 2. Gate checklist

| ID | Gate | Acceptance evidence |
|---|---|---|
| QC-01 | Brief and objective | Format, age, language, quantity, clear goal |
| QC-02 | Index resolution | All IDs/path pairs exist in v1.0 master index; no guessed path |
| QC-03 | Source files | Valid PNG, exact dimensions/bytes/SHA-256; no path escapes |
| QC-04 | Variant selection | No answer leak; correct bilingual/illustration/symbol roles |
| QC-05 | Kaysan identity | Official PNG, unchanged costume/face; no photo or invented rig |
| QC-06 | Layout | No visible clipping, overlaps or distortion; correct safe areas |
| QC-07 | Typography | Spelling, readable text, contrast target checked, no duplicate labels |
| QC-08 | Content | Independently verify facts, visible counts, questions and answers |
| QC-09 | Safety/accessibility | Age-appropriate, respectful, no unsafe instructions/personal data; non-color-only cues |
| QC-10 | Output | Correct actual format, dimensions/page count; file opens and inspect each page |
| QC-11 | Functional behavior | If game: correct/wrong/retry/restart/keyboard/touch tested; if video: actual playback/audio sync if applicable |
| QC-12 | Packaging | Only authorized files, manifest, evidence, no credentials or child photo; ZIP integrity if applicable |
| QC-13 | Owner review | Explicit approval of current output version before release |

## 3. Format gates

Print: inspect physical-size or print preview, correct PDF page sizes, sufficient writing area, separate answer key, no excessive ink. Flashcards: exactly one main concept, uniform labels and dimensions. Story: sequence and character continuity. Storyboard: durations and transitions complete; do not mark as rendered video. Game: test all correct/wrong response branches, score reset and accessibility; do not claim tests if runtime unavailable. Video: only call rendered if playable output exists; audio rights, narration alignment, actual duration/resolution verified. Presentation: open slideshow and inspect every slide.

## 4. Validation tools

Use existing `10-asset-index/asset-explorer.html` locally in Chrome, choose complete repository folder, run validator. Python CLI alternative: from repository root use `python3 10-asset-index/asset-tools.py --help` and follow documented syntax in `10-asset-index/README.md`. Asset validation does not validate a final design. Stage 21 source report is historical; owner reports 282/282 local pass. For changed files rerun validation; keep local evidence separate from initial report.

## 5. QC report template (copy to project export)

```json
{
  "project_id": "VINI-FC-ANIMALS-001-v1.0",
  "index_version": "1.0",
  "template_version": "1.0",
  "output_status": "Plan Only",
  "reviewer": null,
  "checks": [
    {"id": "QC-01", "result": "NOT_RUN", "evidence": null},
    {"id": "QC-02", "result": "NOT_RUN", "evidence": null}
  ],
  "issues": [],
  "owner_approval": "Pending"
}
```

Expand to QC-01 through QC-13. Include test timestamp, paths and output hashes once available, screenshots or page-level notes, revisions, and limitations. `NA` requires explanation. Never treat empty issues as evidence of passed tests. Record approval only when received.

## 6. Stage 22 acceptance boundary

This stage delivers documentation and declarative template examples. Validate JSON parse, exact IDs and paths, role compatibility, bounds, source hash matching and ZIP integrity. Actual render, browser/game testing, Claude installation, final output visual QC and owner review remain separate tasks. Stage 22 does not add PNGs or overwrite the existing Skill v1.0.
