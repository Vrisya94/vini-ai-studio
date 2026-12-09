# VINI AI STUDIO — SHAPE LIBRARY

Collection: GFX-SHAPES  
Version: 1.0  
Status: Ready for Review  
Category: Early childhood educational graphics

## Purpose

A reusable bilingual 2D shape-recognition library for preschool posters, flashcards, worksheets, stories and interactive learning. The assets are independent of CHAR-001 and preserve the established studio design direction.

## Visual and technical standards

- 12 PNG assets, each 1200 × 800 px, RGBA with transparent background.
- Open Sans Bold (Indonesian) and Open Sans Regular (English). Labels use `#2B2E30` and `#4C3024`; thin outline uses `#626862`.
- Solid fills use representative Kaysan palette colors: Polo Blue `#89B6C6`, Golden Mustard `#EDAB4E`, Soft Teal `#8EC6BE`, and Muted Rose `#F0BCAB`.
- Preserve aspect ratio, transparency and legibility; prefer light backgrounds. Shape identity does not depend on its color, size or rotation.
- Shapes are 2D, not solids or 3D models. The graphic includes labels; no separate unlabeled asset or font file is bundled.

## Asset registry

| Asset ID | Indonesian | English | Straight edges | Vertices | File |
|---|---|---|---:|---:|---|
| GFX-SHAPE-CIRCLE | Lingkaran | Circle | 0 | 0 | [gfx-shape-circle-v1.png](gfx-shape-circle-v1.png) |
| GFX-SHAPE-SQUARE | Persegi | Square | 4 | 4 | [gfx-shape-square-v1.png](gfx-shape-square-v1.png) |
| GFX-SHAPE-RECTANGLE | Persegi Panjang | Rectangle | 4 | 4 | [gfx-shape-rectangle-v1.png](gfx-shape-rectangle-v1.png) |
| GFX-SHAPE-TRIANGLE | Segitiga | Triangle | 3 | 3 | [gfx-shape-triangle-v1.png](gfx-shape-triangle-v1.png) |
| GFX-SHAPE-OVAL | Oval | Oval | 0 | 0 | [gfx-shape-oval-v1.png](gfx-shape-oval-v1.png) |
| GFX-SHAPE-RHOMBUS | Belah Ketupat | Rhombus | 4 | 4 | [gfx-shape-rhombus-v1.png](gfx-shape-rhombus-v1.png) |
| GFX-SHAPE-TRAPEZOID | Trapesium | Trapezoid | 4 | 4 | [gfx-shape-trapezoid-v1.png](gfx-shape-trapezoid-v1.png) |
| GFX-SHAPE-PARALLELOGRAM | Jajar Genjang | Parallelogram | 4 | 4 | [gfx-shape-parallelogram-v1.png](gfx-shape-parallelogram-v1.png) |
| GFX-SHAPE-PENTAGON | Segi Lima | Pentagon | 5 | 5 | [gfx-shape-pentagon-v1.png](gfx-shape-pentagon-v1.png) |
| GFX-SHAPE-HEXAGON | Segi Enam | Hexagon | 6 | 6 | [gfx-shape-hexagon-v1.png](gfx-shape-hexagon-v1.png) |
| GFX-SHAPE-OCTAGON | Segi Delapan | Octagon | 8 | 8 | [gfx-shape-octagon-v1.png](gfx-shape-octagon-v1.png) |
| GFX-SHAPE-STAR | Bintang | Star | 10 | 10 | [gfx-shape-star-v1.png](gfx-shape-star-v1.png) |

## Geometry notes

- **Circle:** One closed curved boundary; no straight edges or vertices.
- **Square:** Four equal straight sides and four right angles.
- **Rectangle:** Four right angles; this example has unequal adjacent side lengths. Squares also satisfy the rectangle definition.
- **Triangle:** Three straight sides and three vertices; equilateral example.
- **Oval:** An ellipse example with one closed curved boundary and no vertices.
- **Rhombus:** Four equal sides; this example has non-right angles. A square is also a rhombus.
- **Trapezoid:** This example has exactly one pair of parallel sides; US English label. Definitions may vary.
- **Parallelogram:** Two pairs of parallel sides; slanted non-rectangular example.
- **Pentagon:** Regular five-sided polygon.
- **Hexagon:** Regular six-sided polygon.
- **Octagon:** Regular eight-sided polygon.
- **Star:** Five-point filled star outline: five outer tips and five inner vertices, ten boundary segments; not a self-intersecting pentagram.

The edge column counts straight segments only; circles and ovals have curved boundaries. The star has five outer tips and ten total vertices. The examples are not exclusive mathematical categories; a square is also a rectangle, rhombus and parallelogram. Use age-appropriate explanations.

## Machine-readable index

[asset-index.json](asset-index.json) includes global asset IDs, bilingual labels, geometry notes, edge and vertex counts, fill HEX, dimensions, transparency, repository paths, version, status and SHA-256 checksums. Resolve `file` relative to this index directory. The `outer_tips` value is only specified for the star.

## AI production instructions

1. Identify the requested shape by name or ID; for example GFX-SHAPE-CIRCLE.
2. Check that the exact PNG is available. Reuse it rather than regenerate the shape or labels.
3. Preserve its aspect ratio and transparent background. Avoid stretching a square into a rectangle or a circle into an ellipse.
4. Use Kaysan's approved transparent pose as a separate element when requested.
5. Do not reveal the answer in a quiz. Use a separately generated unlabeled derivative or programmatic geometry, clearly identified as such; none is bundled here.
6. Teach shape recognition across colors and orientations. Verify facts and distinguish straight edges from curved boundaries.
7. Report unavailable tools and assets. These files are not included in the existing Skill v1.0 ZIP until repackaged and tested.

## Local validation

- All 12 PNGs decoded as RGBA at 1200 × 800; transparent corners and opaque fill samples verified.
- Polygon vertex counts verified against construction coordinates; bilingual labels and geometry reviewed in the preview.
- JSON IDs, file references and SHA-256 checksums validated; archive integrity checked.
- Owner approval and GitHub upload pending at creation.

## Version history

| Version | Change | Status |
|---|---|---|
| 1.0 | Initial 12-shape bilingual collection | Ready for Review |

Developed by VINI AI STUDIO.
