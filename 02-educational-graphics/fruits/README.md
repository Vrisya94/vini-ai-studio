# VINI AI STUDIO — FRUIT LIBRARY

Collection ID: GFX-FRUITS  
Version: 1.1  
Status: Batch 1 Approved; Batch 2 Ready for Review  
Scope: Batches 1–2 — ten fruit concepts, twenty PNG files

## Purpose

Reusable educational fruit graphics for early-childhood posters, flashcards, worksheets, games and stories. Independent of CHAR-001, for use with Kaysan or other characters.

## Visual and technical standards

- 1200 × 800 px RGBA PNG, transparent canvas, consistent landscape format.
- Soft glossy cartoon illustrations with recognizable fruit silhouettes and natural representative colors.
- Two variants per concept: illustration only and bilingual label (Indonesian / English).
- Both variants reuse the same original illustration without regeneration. The labeled version uses Open Sans Bold and Regular, in #2B2E30 and #4C3024.
- Preserve aspect ratio and alpha; use light backgrounds for readable labels. Font files are not included.
- Fruit colors and proportions are illustrative, not a scientific scale or a restriction on real fruit varieties.

## Asset registry

| Concept ID | Indonesia | English | Illustration | Bilingual | Status |
|---|---|---|---|---|---|
| GFX-FRUIT-APPLE | Apel | Apple | [PNG](gfx-fruit-apple-v1.png) | [PNG](gfx-fruit-apple-bilingual-v1.png) | Approved |
| GFX-FRUIT-BANANA | Pisang | Banana | [PNG](gfx-fruit-banana-v1.png) | [PNG](gfx-fruit-banana-bilingual-v1.png) | Approved |
| GFX-FRUIT-ORANGE | Jeruk | Orange | [PNG](gfx-fruit-orange-v1.png) | [PNG](gfx-fruit-orange-bilingual-v1.png) | Approved |
| GFX-FRUIT-GRAPES | Anggur | Grapes | [PNG](gfx-fruit-grapes-v1.png) | [PNG](gfx-fruit-grapes-bilingual-v1.png) | Approved |
| GFX-FRUIT-WATERMELON | Semangka | Watermelon | [PNG](gfx-fruit-watermelon-v1.png) | [PNG](gfx-fruit-watermelon-bilingual-v1.png) | Approved |
| GFX-FRUIT-MANGO | Mangga | Mango | [PNG](gfx-fruit-mango-v1.png) | [PNG](gfx-fruit-mango-bilingual-v1.png) | Ready for Review |
| GFX-FRUIT-PINEAPPLE | Nanas | Pineapple | [PNG](gfx-fruit-pineapple-v1.png) | [PNG](gfx-fruit-pineapple-bilingual-v1.png) | Ready for Review |
| GFX-FRUIT-STRAWBERRY | Stroberi | Strawberry | [PNG](gfx-fruit-strawberry-v1.png) | [PNG](gfx-fruit-strawberry-bilingual-v1.png) | Ready for Review |
| GFX-FRUIT-PEAR | Pir | Pear | [PNG](gfx-fruit-pear-v1.png) | [PNG](gfx-fruit-pear-bilingual-v1.png) | Ready for Review |
| GFX-FRUIT-PAPAYA | Pepaya | Papaya | [PNG](gfx-fruit-papaya-v1.png) | [PNG](gfx-fruit-papaya-bilingual-v1.png) | Ready for Review |

## Machine-readable index

[asset-index.json](asset-index.json) contains twenty unique file IDs, ten shared concept IDs, variant, bilingual vocabulary, dimensions, repository path, status, educational notes and SHA-256 checksums. Resolve `file` relative to the index directory. Use the `variant` or `has_label` field to select the desired file.

## AI production workflow

1. Identify fruit by concept ID or Indonesian/English name.
2. Select `illustration` for quiz questions, compositing and stories; select `bilingual` for vocabulary cards.
3. Verify actual file availability and checksum if integrity checking is needed.
4. Reuse the PNG, preserve the aspect ratio and transparency, and keep character art in a separate layer.
5. Do not reveal quiz answers prematurely or treat pictured colors as the only possible natural colors.
6. For counting, distinguish a bunch of grapes, a slice of watermelon, and a papaya half from individual grapes and whole fruits.
7. Use approved Kaysan assets when requested. Do not claim missing fruit assets or runtime integration exist.

## Scope and review

Batch 1 (apple, banana, orange, grapes, watermelon) is approved by the owner. Its ten PNG files are unchanged. Batch 2 adds mango, pineapple, strawberry, pear and papaya (ten PNGs), pending owner review. Collection version 1.1; individual file versions remain 1.0. These assets are not bundled in Skill v1.0; repackaging and runtime testing are required.

## Validation

All twenty PNGs are decoded as RGBA, 1200 × 800, with transparent corners and nonempty artwork. IDs, paired variants, file names and SHA-256 checksums are checked. The new illustrations are AI-generated and isolated from a shared sheet; labels are typeset rather than generated. The ten earlier PNG checksums remain unchanged. The update ZIP contains ten new PNGs and two replacement documentation files; its merged index references all twenty PNGs, including the ten already present in the repository.

## Version history

- 1.0 — Batch 1, five concepts and ten PNGs.
- 1.1 — Batch 1 approval recorded; Batch 2 adds five concepts and ten PNGs.

Developed by VINI AI STUDIO.
