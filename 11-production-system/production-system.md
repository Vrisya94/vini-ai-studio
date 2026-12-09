# VINI AI STUDIO — Studio Production System

Document ID: SYS-PRODUCTION-001  
Version: 1.0 | Stage 22 | Status: Ready for Review  
Baseline: Master Educational Asset Index v1.0 (282 PNG; 11 collections)  
Registry target: v2.3

## 1. Purpose and scope

Pedoman produksi konten edukasi PAUD/TK bersama karakter fiksi CHAR-001 Kaysan. Gunakan PNG resmi tanpa menggambar ulang karakter atau mengubah aset sumber. Sistem ini adalah aturan dan template deklaratif, bukan mesin rendering, game engine, server, atau Skill Claude yang telah terinstal. Tidak membutuhkan API atau kartu kredit untuk membaca dokumen.

## 2. Source of truth and file locations

All paths are relative to repository root (`vini-ai-studio/`).

| Source | Role |
|---|---|
| [Master Asset Index](../10-asset-index/master-asset-index.json) | Authoritative asset IDs, paths, dimensions, hashes, variants and metadata |
| [Master Registry](../ASSET-REGISTRY.md) | Inventory and approval history |
| [Character Identity](../01-characters/CHAR-001/identity.md) | Fixed fictional character identity |
| [Master Prompt](../01-characters/CHAR-001/master-prompt.md) | Character-specific AI instructions |
| [Style Guide](../01-characters/CHAR-001/style-guide.md) | Visual identity and design rules |
| [Asset selection](asset-selection-rules.md) | Resolve real assets and fallbacks |
| [Scene composition](scene-composition-rules.md) | Layout, coordinates and layer rules |
| [Educational content](educational-content-rules.md) | Pedagogy, accuracy and safety |
| [Templates](production-templates.json) | Seven format presets and worked production plans |
| [Quality control](quality-control.md) | Release gates and evidence |

The latest owner confirmation reports 282 Passed / 0 Failed in Asset Explorer on a local downloaded repository. The source validation report remains historical evidence, not a new live GitHub scan. When sources conflict, use the actual indexed file for technical facts, character identity/style guide for design, and explicit owner approval for release status. Never infer approval from file existence. Preserve the existing index snapshot; reconcile discrepancies before production.

## 3. Production modes

- A — Existing asset composition (default): resolve IDs, load actual PNG bytes, composite and typeset with an available renderer. Do not redraw Kaysan.
- B — New illustration development: only when explicitly requested/approved; separate draft and version; never silently replace official assets.
- C — Plan/prompt only: when rendering or files are unavailable, produce a manifest/storyboard and clearly label it as a plan. Do not claim output exists.

## 4. End-to-end workflow

1. **Brief:** define project ID, output format, audience, topic, language, learning objective, quantity, print/digital dimensions and output location. Defaults: age 4–6, Indonesian first, bilingual if vocabulary is requested, one objective per page/scene. Ask only for material missing constraints.
2. **Content plan:** prepare accurate learning items, instructions, answers and narration if relevant. Select the appropriate template by `template_id`.
3. **Resolve assets:** query the master index by exact ID or concept and variant. Save the returned ID, path and SHA-256 in a production manifest. Check assets against rules. Do not use original reference photo.
4. **Preflight:** check paths, PNG readability, dimensions, file hashes and available fonts. Stop rendering affected pages if an asset is missing or mismatched; report the issue. Use actual assets rather than placeholders for final export.
5. **Layout:** apply normalized slots, safe area, typography, and scene layers. Use contain scaling; preserve alpha. For backgrounds use cover only if no significant scene content is cropped. Keep instructional text editable where tools permit.
6. **Render:** choose the appropriate tool for PNG/PDF/PPTX/HTML. If no tool is available, output plan only. For game/video do not claim execution or motion merely because static graphics are available.
7. **QC:** use `quality-control.md` on each output, including visual inspection, factual checks, usability and technical checks. Revise as necessary without modifying source PNGs.
8. **Review and release:** mark Ready for Review; owner approves before Approved/Released. Archive deliverable, manifest and QC evidence. Record new project outputs in registry only after they actually exist.

## 5. Production brief and manifest contract

Required brief fields: `project_id`, `template_id`, `topic`, `audience_age`, `language`, `learning_objective`, `quantity`, `output_format`, `canvas`, `asset_index_version`. Each page/scene includes `scene_id`, `learning_objective`, `layers` (slot, asset ID or explicit text content), and learning content. Resolved assets record `id`, `repository_path`, `sha256` from the index; output manifest records source index version, renderer if used, file names, QC outcome and limitations. For games include interaction behavior and test evidence; for storyboards include durations, transitions, camera and narration text. Template examples are plans, not completed outputs.

Naming: `VINI-<TYPE>-<TOPIC>-<NNN>-v1.0` (ASCII slug); for example `VINI-FC-ANIMALS-001-v1.0`. Keep project output in a new subfolder under `09-exports/` when actually exporting. Suggested files: `manifest.json`, `qc-report.json`, `output.pdf` or `scene-001.png`. Never overwrite indexed original PNG files or approved documents without version control. Do not store credentials, original child photo or personal data in manifests.

## 6. Format decisions

| Format | Default | Primary asset strategy |
|---|---|---|
| Flashcard | A6 portrait 105 × 148 mm | One concept; bilingual for vocabulary |
| Worksheet | A4 portrait 210 × 297 mm | Unlabeled pictures for guessing; separate answer key |
| Poster | A4 portrait or 16:9 display | One objective; supporting Kaysan |
| Storybook | A4 portrait page | Unlabeled objects, consistent poses and background |
| Game | 16:9 adaptable | Unlabeled prompts, tested controls, retry and feedback |
| Storyboard | 16:9 frame | Static scene plan with timing; no actual video implied |
| Presentation | 16:9 | One objective per slide, readable typography |

Print raster equivalents at 300 ppi: A4 2480 × 3508, A6 1240 × 1748. Full HD 1920 × 1080; square 1080 × 1080; vertical 1080 × 1920 if requested. PDF page dimensions take precedence over rounded pixel equivalents.

## 7. Integration and maintenance

Place these six files in `11-production-system/` at repository root. `production-system.md` is the entry point (no extra README required). Keep Stage 21 files unchanged. For future Skill v2.0 include actual source PNGs, the master index, character documentation and these production rules with paths preserved; explicitly test installed runtime access before claiming success. GitHub does not automatically synchronize to Claude. Existing Skill v1.0 remains untouched. Audio, rigs, parallax layers, animation engine and runtime deployment are outside current scope.

Update versions when rules change; record changes, rerun template validation and review sample outputs. v1.0: initial production specification for 282 indexed assets. Owner approval pending.
