# VINI AI STUDIO — Master Educational Asset Index

Version: **1.0** | Stage 21 | Reference: ASSET-REGISTRY.md v2.2

## Purpose

A central machine-readable catalog for 282 existing PNG assets. It points to real files and does not replace them or grant access to a private repository. Reuse the official files; do not regenerate Kaysan or invent asset paths. This package does not install or update Claude Skills.

## Inventory

| Category | Collection | PNG |
|---|---|---:|
| Character | Kaysan | 20 |
| Educational | Alphabet | 26 |
| Educational | Numbers | 21 |
| Educational | Colors | 12 |
| Educational | Shapes | 12 |
| Educational | Fruits | 20 |
| Educational | Vegetables | 18 |
| Educational | Animals | 102 |
| Educational | Plants | 18 |
| Background | Environments | 9 |
| Props | Educational | 24 |
| Total | 11 collections | 282 |

## Package files

- [master-asset-index.json](master-asset-index.json): primary index with one record per PNG, four categories, 11 collections, actual file paths, dimensions, SHA-256, source and search metadata.
- [asset-explorer.html](asset-explorer.html): offline search page, filters, optional local PNG previews and directory-based file validation. Embedded index is a v1.0 snapshot. No CDN or external service.
- [asset-tools.py](asset-tools.py): Python 3.8+ standard-library CLI for search and validation; no pip packages required.
- [validation-report.json](validation-report.json): initial local source archive verification, not a GitHub audit.
- README.md: this guide.

## Installation on GitHub

At the repository root create `10-asset-index/README.md`. Copy this document into it and commit. Then upload the other four files into `10-asset-index/`. Keep all 282 original PNG files in their existing folders. Do not upload ZIP files, private reference photos or duplicate artwork. No changes to SKILL.md or the original collection JSON files are required. The existing ASSET-REGISTRY.md v2.2 can be retained until the next registry revision. Latest owner approval of props is recorded in the new master index; alphabet source approval remains not separately recorded and Kaysan remains Available per the registry.

## Search with no Terminal

Extract the package and double-click `asset-explorer.html` to open in Chrome. Search Indonesian or English words, ID, or usage. Choose category, collection, group, variant, transparency. Example: search `kucing`, set variant to `bilingual`; the result is `GFX-ANIMAL-CAT-BILINGUAL`. Search `Kaysan membaca` for the reading pose. Search `angka 5` with Numbers. Search `apel` may include both apple fruit and apple tree: use collection to distinguish. Search uses case-insensitive whole-word AND matching, not semantic AI search. To show image previews, put this folder inside a downloaded copy of the complete repository at the correct relative path and check the preview option.

## Validate a downloaded repository on Mac

1. After uploading this folder, open the repository on GitHub, choose Code > Download ZIP, then extract it in Finder.
2. Open `10-asset-index/asset-explorer.html` in Chrome inside the extracted repository. Under validation, choose the **entire repository folder** (e.g. `vini-ai-studio-main`), not the `10-asset-index` folder. Confirm the browser's file selection prompt. The files are read locally, not uploaded to a server.
3. Click Periksa 282 PNG. Expect 282 passed, 0 failed if the downloaded files are identical to the verified archives. Save the local JSON report if needed.
4. If the browser does not support local Web Crypto or directory selection, use the Python CLI below. If a file is missing or its hash differs, verify its path and source version before replacing anything. Do not overwrite approved assets automatically.

## Optional Python CLI

If Python 3 is already installed, open Terminal and type `cd ` (with a space), drag the `10-asset-index` folder from Finder into Terminal, then press Enter. Run:

```sh
python3 asset-tools.py search "kucing" --variant bilingual
python3 asset-tools.py search "Kaysan membaca" --category character
python3 asset-tools.py search "angka 5" --collection GFX-NUMBERS
python3 asset-tools.py search "" --collection GFX-ANIMALS --group marine --variant bilingual
python3 asset-tools.py validate --report local-validation-report.json
```

The default validation root is the parent of `10-asset-index`. For a different local repository, use `python3 asset-tools.py validate --root "/path/to/vini-ai-studio-main"`. `--json` on search returns full records. Exit codes: 0 success, 1 file mismatch/missing, 2 error reading index or folder. The validator checks indexed paths, PNG header/dimensions, length and SHA-256; a matching SHA-256 proves byte identity against the verified PNG source. It does not scan unrelated files or authenticate a remote repository. It never modifies images.

## Data contract and selection rules

`id` is unique per file; `concept_id` groups variants (Kaysan uses CHAR-001). `category` and `collection_id` identify collections; `group` provides finer filtering. `variant` is illustration, bilingual, symbol, background, reference, palette, pose, or expression. `has_label` indicates label/symbol presence when known (null means unspecified reference). `transparent` indicates actual non-opaque pixels, not merely an alpha channel. `status` represents current owner-reported approval/availability; `source_status` preserves previous index values. `verification` and `source_archive`/`source_member` record provenance. `repository_path` is relative to repository root; `sha256` is a lowercase hexadecimal digest of the original bytes. `search_terms`, `aliases`, and `usage` are discovery metadata; notes inherited from source indexes remain intact. For background entries retain `placement_zone_normalized` as guidance, not guaranteed collision-free placement.

For quizzes prefer `illustration` variants, for vocabulary prefer `bilingual`, for alphabet/numbers use `symbol`. For composition choose a transparent character pose or transparent master and an opaque background; reference sheets and palettes are design references, not standalone character sprites. Never claim a missing file is present. Read character identity and style guide before making Kaysan content. Verify access to actual files before generating output. If the private repository is unavailable, use an authorized local asset copy.

## Maintenance

When a collection changes, update its original index and then regenerate the master index from real PNG bytes; preserve IDs and record changed hashes and versions. Update the HTML embedded snapshot at the same time. Re-run validation and reconcile the registry. This stage provides a searchable snapshot and validator, not an automatic GitHub synchronization service, renderer, or animation engine.
