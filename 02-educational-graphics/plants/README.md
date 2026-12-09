# VINI AI STUDIO — PLANT LIBRARY

Collection ID: GFX-PLANTS  
Version: 1.0  
Status: Ready for Review  
Scope: 9 plant concepts, 18 PNG files

## Purpose

Reusable educational artwork for PAUD/TK posters, flashcards, worksheets, games, stories and storyboards. Combine with approved CHAR-001 Kaysan artwork without redrawing the character.

## Visual and technical standards

- 1200 × 800 px RGBA PNG, transparent landscape canvas.
- Soft glossy cartoon, representative plant colors, no added background.
- Two variants per concept; both derived from the same Batch 1 source illustration.
- Bilingual labels use Open Sans Bold and Regular, #2B2E30 and #4C3024.
- Preserve aspect ratio and transparency; use light backgrounds for readable labels.
- Illustrations are stylized, not botanical diagrams or scale references. Roots are not shown.

## Asset registry

| Concept ID | Indonesia | English | Illustration | Bilingual | Status |
|---|---|---|---|---|---|
| GFX-PLANT-SUNFLOWER | Bunga Matahari | Sunflower | [PNG](gfx-plant-sunflower-v1.png) | [PNG](gfx-plant-sunflower-bilingual-v1.png) | Ready for Review |
| GFX-PLANT-ROSE | Mawar | Rose | [PNG](gfx-plant-rose-v1.png) | [PNG](gfx-plant-rose-bilingual-v1.png) | Ready for Review |
| GFX-PLANT-CACTUS | Kaktus | Cactus | [PNG](gfx-plant-cactus-v1.png) | [PNG](gfx-plant-cactus-bilingual-v1.png) | Ready for Review |
| GFX-PLANT-COCONUT-TREE | Pohon Kelapa | Coconut Tree | [PNG](gfx-plant-coconut-tree-v1.png) | [PNG](gfx-plant-coconut-tree-bilingual-v1.png) | Ready for Review |
| GFX-PLANT-APPLE-TREE | Pohon Apel | Apple Tree | [PNG](gfx-plant-apple-tree-v1.png) | [PNG](gfx-plant-apple-tree-bilingual-v1.png) | Ready for Review |
| GFX-PLANT-RICE | Padi | Rice Plant | [PNG](gfx-plant-rice-v1.png) | [PNG](gfx-plant-rice-bilingual-v1.png) | Ready for Review |
| GFX-PLANT-BANANA-PLANT | Tanaman Pisang | Banana Plant | [PNG](gfx-plant-banana-plant-v1.png) | [PNG](gfx-plant-banana-plant-bilingual-v1.png) | Ready for Review |
| GFX-PLANT-FERN | Pakis | Fern | [PNG](gfx-plant-fern-v1.png) | [PNG](gfx-plant-fern-bilingual-v1.png) | Ready for Review |
| GFX-PLANT-BAMBOO | Bambu | Bamboo | [PNG](gfx-plant-bamboo-v1.png) | [PNG](gfx-plant-bamboo-bilingual-v1.png) | Ready for Review |

## Educational notes

- **Bunga Matahari / Sunflower:** Bunga matahari memiliki kepala bunga yang terdiri dari banyak bunga kecil.
- **Mawar / Rose:** Mawar memiliki bunga berkelopak dan banyak jenisnya memiliki duri tempel.
- **Kaktus / Cactus:** Banyak kaktus menyimpan air di batang dan memiliki duri.
- **Pohon Kelapa / Coconut Tree:** Kelapa memiliki daun panjang menyirip dan menghasilkan buah kelapa.
- **Pohon Apel / Apple Tree:** Pohon apel menghasilkan buah dari bunga yang berkembang.
- **Padi / Rice Plant:** Bulir padi diolah menjadi beras.
- **Tanaman Pisang / Banana Plant:** Pisang merupakan tumbuhan herba besar dengan batang semu.
- **Pakis / Fern:** Pakis berkembang biak melalui spora dan tidak menghasilkan bunga.
- **Bambu / Bamboo:** Bambu termasuk kelompok rumput dengan batang beruas.

## AI asset selection

Read [asset-index.json](asset-index.json). Match the requested plant by `name_id`, `name_en` or `concept_id`. Select `illustration` for quizzes and compositions, `bilingual` for vocabulary flashcards. Resolve the `file` relative to this directory or use `repository_path` from the repository root. Check the file exists before claiming it was used. Preserve the illustration and do not substitute a newly generated image unless explicitly requested. Do not imply this library is already installed in Claude; it must be packaged into the future skill and tested.

## Validation and version control

- 9 concepts / 18 unique asset IDs.
- Check dimensions, RGBA mode, transparent corners, and SHA-256 against the index.
- Check the Indonesian and English labels and visual clarity before approval.
- Keep existing v1 PNG filenames stable; use a new version for revised artwork.
- Version 1.0: initial release, Batch 1 illustrations and Batch 2 bilingual derivatives; user review pending.
