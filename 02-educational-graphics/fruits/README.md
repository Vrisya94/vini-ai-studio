# VINI AI STUDIO — FRUIT LIBRARY

Collection ID: GFX-FRUITS  
Version: 1.0  
Status: Ready for Review  
Scope: Batch 1 — five fruit concepts, ten PNG files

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

| Concept ID | Indonesia | English | Illustration | Bilingual |
|---|---|---|---|---|
| GFX-FRUIT-APPLE | Apel | Apple | [PNG](gfx-fruit-apple-v1.png) | [PNG](gfx-fruit-apple-bilingual-v1.png) |
| GFX-FRUIT-BANANA | Pisang | Banana | [PNG](gfx-fruit-banana-v1.png) | [PNG](gfx-fruit-banana-bilingual-v1.png) |
| GFX-FRUIT-ORANGE | Jeruk | Orange | [PNG](gfx-fruit-orange-v1.png) | [PNG](gfx-fruit-orange-bilingual-v1.png) |
| GFX-FRUIT-GRAPES | Anggur | Grapes | [PNG](gfx-fruit-grapes-v1.png) | [PNG](gfx-fruit-grapes-bilingual-v1.png) |
| GFX-FRUIT-WATERMELON | Semangka | Watermelon | [PNG](gfx-fruit-watermelon-v1.png) | [PNG](gfx-fruit-watermelon-bilingual-v1.png) |

## Machine-readable index

[asset-index.json](asset-index.json) contains ten unique file IDs, five shared concept IDs, variant, bilingual vocabulary, dimensions, repository path, status, educational notes and SHA-256 checksums. Resolve `file` relative to the index directory. Use the `variant` or `has_label` field to select the desired file.

## AI production workflow

1. Identify fruit by concept ID or Indonesian/English name.
2. Select `illustration` for quiz questions, compositing and stories; select `bilingual` for vocabulary cards.
3. Verify actual file availability and checksum if integrity checking is needed.
4. Reuse the PNG, preserve the aspect ratio and transparency, and keep character art in a separate layer.
5. Do not reveal quiz answers prematurely or treat pictured colors as the only possible natural colors.
6. For counting, distinguish a bunch of grapes and a slice of watermelon from individual grapes and whole fruits.
7. Use approved Kaysan assets when requested. Do not claim missing fruit assets or runtime integration exist.

## Scope and review

This first batch contains apple, banana, orange, grapes and watermelon. Mango, pineapple, strawberry and pear are not bundled. New concepts should be registered separately. These PNG files are not yet part of the existing Skill v1.0 ZIP; repackaging and runtime testing are required for integration. Owner approval is pending.

## Validation

All ten PNGs are decoded as RGBA, with dimensions 1200 × 800, transparent corners and nonempty artwork. File names, IDs, paired variants and checksums are verified against the JSON index. ZIP integrity is verified. Visual review of the catalog is performed separately.

Developed by VINI AI STUDIO.
