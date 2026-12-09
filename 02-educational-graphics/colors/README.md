# VINI AI STUDIO — COLOR LIBRARY

Collection: GFX-COLORS  
Version: 1.0  
Status: Ready for Review  
Category: Early childhood educational graphics

## Purpose

A reusable bilingual color-recognition library for preschool posters, flashcards, worksheets, games and storybooks. Each asset contains a solid circular sample with Indonesian and English labels. These graphics are independent of CHAR-001 and do not modify Kaysan's approved palette.

## Visual and technical standards

- 12 PNG assets, 1200 × 800 px, RGBA, transparent outside the artwork.
- Open Sans Bold for Indonesian labels; Open Sans Regular for English labels, consistent with the studio typography direction.
- Label colors: Charcoal Black `#2B2E30` and Dark Hair Brown `#4C3024`. Circle outline: `#626862` (supporting design color).
- Each sample uses the representative HEX and RGB values in the index. The circular interior is flat, without gradients; a thin outline makes white and light colors distinguishable on light backgrounds.
- Use on light backgrounds to preserve label contrast. Keep the original aspect ratio and transparency. No character image, font file or separate unlabeled swatch is included.
- HEX values are chosen digital teaching examples, not universal definitions of color names. Display and printing may change perceived colors. Jingga is also commonly called oranye in Indonesian.
- Use simple examples and introduce a few colors at a time according to learner readiness. Support labels, symbols, spoken instructions and other cues rather than relying on color alone for important instructions or feedback.

## Asset registry

| ID | Indonesian | English | HEX | File | Status |
|---|---|---|---|---|---|
| GFX-COLOR-RED | Merah | Red | `#D93434` | [gfx-color-red-v1.png](gfx-color-red-v1.png) | Ready for Review |
| GFX-COLOR-ORANGE | Jingga | Orange | `#F28C28` | [gfx-color-orange-v1.png](gfx-color-orange-v1.png) | Ready for Review |
| GFX-COLOR-YELLOW | Kuning | Yellow | `#F4D03F` | [gfx-color-yellow-v1.png](gfx-color-yellow-v1.png) | Ready for Review |
| GFX-COLOR-GREEN | Hijau | Green | `#2E9B50` | [gfx-color-green-v1.png](gfx-color-green-v1.png) | Ready for Review |
| GFX-COLOR-BLUE | Biru | Blue | `#2563C9` | [gfx-color-blue-v1.png](gfx-color-blue-v1.png) | Ready for Review |
| GFX-COLOR-LIGHT-BLUE | Biru Muda | Light Blue | `#70C7F2` | [gfx-color-light-blue-v1.png](gfx-color-light-blue-v1.png) | Ready for Review |
| GFX-COLOR-PURPLE | Ungu | Purple | `#8E49B5` | [gfx-color-purple-v1.png](gfx-color-purple-v1.png) | Ready for Review |
| GFX-COLOR-PINK | Merah Muda | Pink | `#F28AB2` | [gfx-color-pink-v1.png](gfx-color-pink-v1.png) | Ready for Review |
| GFX-COLOR-BROWN | Cokelat | Brown | `#8B573A` | [gfx-color-brown-v1.png](gfx-color-brown-v1.png) | Ready for Review |
| GFX-COLOR-BLACK | Hitam | Black | `#171717` | [gfx-color-black-v1.png](gfx-color-black-v1.png) | Ready for Review |
| GFX-COLOR-WHITE | Putih | White | `#FFFFFF` | [gfx-color-white-v1.png](gfx-color-white-v1.png) | Ready for Review |
| GFX-COLOR-GRAY | Abu-abu | Gray | `#929292` | [gfx-color-gray-v1.png](gfx-color-gray-v1.png) | Ready for Review |

## Machine-readable index

[asset-index.json](asset-index.json) contains each asset ID, Indonesian and English names, HEX, RGB, filename, repository path, dimensions, transparency, version, status and SHA-256 checksum. Resolve `file` relative to the index directory and verify actual access before use.

## AI production instructions

1. Identify the requested color by ID or label. Example: GFX-COLOR-RED for Merah / Red.
2. Verify the actual file and reuse the existing PNG instead of regenerating its swatch or labels.
3. Preserve its color, outline, aspect ratio and transparency. Keep the bilingual labels readable.
4. Use an existing transparent character PNG separately if Kaysan or another character is requested.
5. For color quizzes, do not reveal the answer in a visible label. Create a separate approved unlabeled derivative or use a clearly described programmatic swatch; do not claim an unlabeled asset already exists in this collection.
6. Use the correct color names, clear educational instructions and supportive feedback. Do not use color alone to indicate correct or incorrect answers.
7. Report missing assets or tools honestly. This collection is not part of the existing Custom Skill v1.0 ZIP until explicitly packaged and tested.

## Local validation

- 12 unique color IDs, labels and representative HEX values.
- All PNGs decode as RGBA at 1200 × 800 with alpha range 0–255.
- Every swatch center checked for exact intended RGB and full opacity; corners verified transparent.
- Every JSON filename, repository path and SHA-256 checksum checked against actual files.
- ZIP archive integrity and expected file inventory verified.
- Owner review and GitHub upload pending at creation.

## Version history

| Version | Change | Status |
|---|---|---|
| 1.0 | Initial 12-color bilingual asset library | Ready for Review |

Developed by VINI AI STUDIO.
