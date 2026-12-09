# VINI AI STUDIO — VEGETABLE LIBRARY

Collection ID: GFX-VEGETABLES  
Version: 1.0  
Status: Ready for Review  
Scope: Nine vegetable concepts, eighteen PNG files

## Purpose

Reusable educational illustrations for early-childhood posters, flashcards, worksheets, games and stories. The collection is independent of CHAR-001 and can be combined with approved Kaysan assets or other characters.

## Visual and technical standards

- 1200 × 800 px RGBA PNG with a transparent canvas and landscape layout.
- Soft glossy cartoon illustrations, recognizable silhouettes and representative natural colors.
- Two variants per concept: illustration only and bilingual label (Indonesian / English).
- Both variants use the same isolated source illustration, not separate generations. Labels are typeset in Open Sans Bold and Regular, using #2B2E30 and #4C3024.
- Preserve aspect ratio and alpha; use light backgrounds for readable labels. Font files are not included.
- Illustrations are stylized and not to scientific scale. Real vegetable varieties can differ in color, shape and size.

## Asset registry

| Concept ID | Indonesia | English | Illustration | Bilingual | Status |
|---|---|---|---|---|---|
| GFX-VEGETABLE-CARROT | Wortel | Carrot | [PNG](gfx-vegetable-carrot-v1.png) | [PNG](gfx-vegetable-carrot-bilingual-v1.png) | Ready for Review |
| GFX-VEGETABLE-BROCCOLI | Brokoli | Broccoli | [PNG](gfx-vegetable-broccoli-v1.png) | [PNG](gfx-vegetable-broccoli-bilingual-v1.png) | Ready for Review |
| GFX-VEGETABLE-TOMATO | Tomat | Tomato | [PNG](gfx-vegetable-tomato-v1.png) | [PNG](gfx-vegetable-tomato-bilingual-v1.png) | Ready for Review |
| GFX-VEGETABLE-POTATO | Kentang | Potato | [PNG](gfx-vegetable-potato-v1.png) | [PNG](gfx-vegetable-potato-bilingual-v1.png) | Ready for Review |
| GFX-VEGETABLE-CORN | Jagung | Corn | [PNG](gfx-vegetable-corn-v1.png) | [PNG](gfx-vegetable-corn-bilingual-v1.png) | Ready for Review |
| GFX-VEGETABLE-CUCUMBER | Mentimun | Cucumber | [PNG](gfx-vegetable-cucumber-v1.png) | [PNG](gfx-vegetable-cucumber-bilingual-v1.png) | Ready for Review |
| GFX-VEGETABLE-EGGPLANT | Terung | Eggplant | [PNG](gfx-vegetable-eggplant-v1.png) | [PNG](gfx-vegetable-eggplant-bilingual-v1.png) | Ready for Review |
| GFX-VEGETABLE-CABBAGE | Kubis | Cabbage | [PNG](gfx-vegetable-cabbage-v1.png) | [PNG](gfx-vegetable-cabbage-bilingual-v1.png) | Ready for Review |
| GFX-VEGETABLE-ONION | Bawang Bombay | Onion | [PNG](gfx-vegetable-onion-v1.png) | [PNG](gfx-vegetable-onion-bilingual-v1.png) | Ready for Review |

## Educational notes

This collection uses culinary categories, not botanical classification. Tomato, cucumber and eggplant are botanically fruits; corn is a grain crop, with sweet corn commonly used as a vegetable.

- **Wortel / Carrot:** One orange carrot with leafy top; the edible root is shown.
- **Brokoli / Broccoli:** One broccoli head with stalk; the clustered florets are visible.
- **Tomat / Tomato:** One red tomato; botanically a fruit, commonly used as a vegetable in cooking.
- **Kentang / Potato:** One brown potato tuber; skin colors may vary.
- **Jagung / Corn:** One ear of sweet corn with partly opened husk; corn is a grain crop and sweet corn is commonly served as a vegetable.
- **Mentimun / Cucumber:** One green cucumber; botanically a fruit, commonly used as a vegetable in cooking.
- **Terung / Eggplant:** One purple eggplant; terong is a common alternative name in Indonesian. Other varieties differ in color.
- **Kubis / Cabbage:** One green cabbage head, also commonly called kol.
- **Bawang Bombay / Onion:** One golden bulb onion (bawang bombay), distinct from shallots and garlic.

## Machine-readable index

[asset-index.json](asset-index.json) contains eighteen unique asset IDs, nine shared concept IDs, variants, vocabulary, dimensions, repository paths, status, educational notes and SHA-256 checksums. Resolve `file` relative to the index directory. Use `variant` or `has_label` to select the correct file. The eggplant entry also includes the alternate Indonesian name Terong.

## AI production workflow

1. Identify the requested vegetable by concept ID or Indonesian/English name.
2. Select `illustration` for quiz questions, stories and compositing; select `bilingual` for vocabulary flashcards.
3. Verify file availability and checksum when integrity checking is required.
4. Preserve PNG transparency and aspect ratio. Use approved character assets separately.
5. Do not show the bilingual label in questions that ask the learner to identify the vegetable.
6. For counting activities, distinguish a corn cob from individual kernels and a broccoli head from individual florets.
7. Use educational notes to avoid confusing culinary categories with botanical facts.
8. Report missing assets and tool limitations. Do not invent file paths or claim installation or synchronization.

## Scope and review

All nine concepts are newly created and await owner review. Each asset version is 1.0. This collection is not part of the existing Custom Skill v1.0 package. Future packaging must include the actual PNGs and index, then verify access and runtime behavior.

## Validation

All eighteen PNGs were decoded as RGBA, checked for 1200 × 800 dimensions, transparent corners, nonempty artwork, and unique IDs. Variant pairs share source art. File paths and SHA-256 checksums were checked. Images originate from an AI-generated nine-object sheet; illustrations were isolated, resized and labeled with programmatic typography. Upscaling does not add original image detail.

## Version history

- 1.0 — Initial release candidate: nine concepts, eighteen PNGs, README and JSON index.

Developed by VINI AI STUDIO.
