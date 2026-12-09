# VINI AI STUDIO — ANIMAL LIBRARY

Collection ID: GFX-ANIMALS  
Version: 1.0  
Batch: 1 — Domestic / Pet Animals and Farm Animals  
Status: Ready for Review  
Scope: 6 concepts, 12 PNG files

## Purpose

Reusable illustrated vocabulary for early-childhood posters, flashcards, worksheets, games and storytelling. Independent of CHAR-001 Kaysan; use approved character PNGs separately.

## Visual and technical standards

- Landscape 1200 × 800 px RGBA PNG; transparent background.
- Friendly 2D cartoon, soft glossy shading and recognizable animal silhouettes.
- Two variants per concept, sharing the same source illustration: illustration only and Indonesian/English bilingual.
- Bilingual labels: Open Sans Bold and Regular; #2B2E30 and #4C3024. Font files are not bundled.
- Preserve aspect ratio and alpha channel. Use light backgrounds for label readability.
- Stylized illustrations are not to scale and do not represent every breed or variety.

## Asset registry

| Concept ID | Indonesian | English | Group | Illustration | Bilingual | Status |
|---|---|---|---|---|---|---|
| GFX-ANIMAL-CAT | Kucing | Cat | domestic | [PNG](gfx-animal-cat-v1.png) | [PNG](gfx-animal-cat-bilingual-v1.png) | Ready for Review |
| GFX-ANIMAL-DOG | Anjing | Dog | domestic | [PNG](gfx-animal-dog-v1.png) | [PNG](gfx-animal-dog-bilingual-v1.png) | Ready for Review |
| GFX-ANIMAL-RABBIT | Kelinci | Rabbit | domestic | [PNG](gfx-animal-rabbit-v1.png) | [PNG](gfx-animal-rabbit-bilingual-v1.png) | Ready for Review |
| GFX-ANIMAL-COW | Sapi | Cow | farm | [PNG](gfx-animal-cow-v1.png) | [PNG](gfx-animal-cow-bilingual-v1.png) | Ready for Review |
| GFX-ANIMAL-GOAT | Kambing | Goat | farm | [PNG](gfx-animal-goat-v1.png) | [PNG](gfx-animal-goat-bilingual-v1.png) | Ready for Review |
| GFX-ANIMAL-CHICKEN | Ayam | Chicken | farm | [PNG](gfx-animal-chicken-v1.png) | [PNG](gfx-animal-chicken-bilingual-v1.png) | Ready for Review |

## Educational grouping and notes

Domestic / pet animals here means animals commonly kept as companions. Farm animals are animals commonly kept on farms. These are practical learning groups, not mutually exclusive biological categories; all six may be domesticated, and rabbits may also be farmed.

- **Kucing / Cat:** Orange tabby cat with whiskers and a tail; a pet cat.
- **Anjing / Dog:** A floppy-eared puppy; dogs vary widely in size and appearance.
- **Kelinci / Rabbit:** A rabbit with long ears and a short tail; rabbits may be kept as pets or farm animals.
- **Sapi / Cow:** A black-and-white dairy cow; the illustration depicts an adult female cattle animal.
- **Kambing / Goat:** A goat with horns, hooves and a beard; not all goats have horns or beards.
- **Ayam / Chicken:** A brown hen with feathers, beak and comb; chicken is the general name, hen is an adult female.

Avoid teaching that all individuals of a species look identical. Encourage respectful observation of animals with adult supervision; do not encourage children to approach unfamiliar animals.

## Machine-readable index

[asset-index.json](asset-index.json) records 12 unique asset IDs and 6 concept IDs, group, vocabulary, variants, dimensions, relative file path, repository path, status, educational note and SHA-256 checksum. Resolve `file` relative to this directory. Use `concept_id` to match a plain image with its bilingual variant.

## AI production workflow

1. Identify the animal by name, concept ID or group.
2. Choose `illustration` for identification quizzes, games, stories and compositing; choose `bilingual` for vocabulary and flashcards.
3. Check actual file availability and verify SHA-256 when required.
4. Preserve transparency and aspect ratio; do not regenerate approved artwork unnecessarily.
5. Do not show answer labels in identification questions. Use educational notes when discussing species, breed or sex.
6. For counting exercises, each PNG depicts one animal. Do not use relative graphic size to infer real-life size.
7. Report missing assets and tool limitations; do not claim automated synchronization or runtime access.

## Validation and scope

All 12 PNGs are checked for successful decoding, dimensions, nonempty alpha, transparent corners, unique IDs, paths and checksums. Both variants are composed from the same isolated artwork. Original sheet resolution is 1536 × 1024; upscaling to the collection standard does not add original detail. This batch is pending owner review. It is not included in the existing Skill v1.0 runtime ZIP. Wild animals, marine animals, birds and insects are future batches; no sound files or 3D models are included.

## Version history

| Version | Change |
|---|---|
| 1.0 | Initial six domestic/pet and farm animal concepts |

Developed by VINI AI STUDIO.
