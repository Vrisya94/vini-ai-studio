# VINI AI STUDIO — Scene Composition Rules

Document ID: SYS-COMPOSITION-001 | Version: 1.0 | Ready for Review

## 1. Canvas and layout contract

Use template canvas dimensions and output format. Coordinate system: normalized `[x,y,w,h]`, top-left origin, x/w relative to width, y/h to height. Values range 0–1; x+w and y+h must not exceed 1. Background alone may fill canvas. Other content stays inside safe area unless a deliberate full-bleed decoration is approved. `placement_zone_normalized` in the background index uses **corners** `[left,top,right,bottom]`, not width/height; convert to `[left,top,right-left,bottom-top]`. It is a suggestion, not a requirement to cover important objects. Inspect actual image before positioning.

Digital safe margins approximately 5% on each edge; A4 print 10–15 mm; A6 default 10 mm. Respect binding or printer bleed instructions. For print use clean or white background if appropriate. Full HD backgrounds 1920×1080 are opaque and must be placed first. Do not crop them for portrait without checking; favor simple cream/white background on print pages, or fit scene in a landscape panel.

## 2. Layers (back to front)

| z | Role | Treatment |
|---:|---|---|
| 0 | Background | Fill canvas, or solid light color; never stretch |
| 10 | Content panel | Optional opaque/near-opaque readable backdrop |
| 20 | Objects | PNG with alpha, preserve aspect ratio |
| 30 | Character | Transparent full body or independent expression close-up |
| 40 | Text | Title, labels, instructions, narration captions |
| 50 | Controls/feedback | Only when functional interface is implemented |

Use contain fit for foreground; remove transparent padding only in memory using alpha bounds, never alter source PNG. Keep all visible pixels inside slot. Anchor feet near the ground plane; do not float unintentionally. Respect real visual scale in scene unless a clearly educational enlarged object is intended. Avoid intersecting silhouettes, accidental duplicate props, clipped hats/shoes, distorted limbs or obscured text. Separate character and learning object; preserve breathing room. Reading order title → objective/object → instruction → response. Keep characters supportive, not dominant on worksheets. Do not overlay a face onto another pose. Preserve scene continuity across pages and camera direction; pose swapping is not smooth animation.

## 3. Visual style and readability

Use the approved Kaysan style guide. Palette: Polo Blue #89B6C6, Woodland Cream #FBECD2, Forest Green #357061, Soft Teal #8EC6BE, Golden Mustard #EDAB4E, Dark Hair Brown #4C3024, Charcoal #2B2E30, Sneaker White #FBF6F0. Deep green #234A40 or charcoal for text; prefer light backgrounds. Original PNG colors and built-in labels remain unchanged. Heading Nunito ExtraBold or Fredoka Bold; body Nunito or Open Sans. Use up to two families. Fonts are not bundled; use available licensed alternatives and document substitutions.

Starting size per style guide: A4 title 30–44 pt, instructions 16–22 pt, body 14–18 pt, labels 12–16 pt. Full HD title 80–120 px, subtitle 48–72 px, main text 40–60 px, labels 28–40 px. For A6 use readable title/label scaled to physical print size; test actual print. Aim for contrast 4.5:1 normal text and 3:1 qualifying large text when measured. No color-only instructions or feedback. Inspect at actual display and print size; split pages rather than shrink text too far.

## 4. Format-specific composition

- Flashcard: one main concept, central visual, optional small Kaysan, bilingual labels below or built into asset. Do not duplicate embedded label.
- Worksheet: sparse print page; title/instructions, large activity/answer area, optional small writing/reading pose, separate answer key.
- Poster: strong title, dominant learning visual, supporting character, short call to action.
- Storybook: one clear event per page, consistent scene perspective, short text on simple panel.
- Game: adaptive layout; large tap/click targets, keyboard focus, explicit correct/try again feedback; no static mockup labeled playable.
- Storyboard: one panel per scene, time, camera, movement intention, narration and transition stored as metadata; no motion implied from PNG.
- Presentation: 16:9, one main concept per slide; concise headline, visual and short explanation.

## 5. Worked layout convention

For a 1920×1080 scene, example box `[0.32,0.35,0.36,0.57]` becomes x≈614, y=378, width≈691, height≈616 px. Rounding should preserve canvas boundaries. The normalized placement zone may be adjusted to accommodate a two-column layout (character left, educational asset right), after checking actual background. Templates provide slots, not a rendered design; review overlaps after typesetting.
