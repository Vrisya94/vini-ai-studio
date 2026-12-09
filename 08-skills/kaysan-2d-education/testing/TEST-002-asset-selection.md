# TEST-002 — Character Asset Selection

**VINI AI STUDIO | CHAR-001 | Skill v1.0**

Date: 2026-12-09  
Environment: ChatGPT, applying SKILL.md and asset index rules  
Result: PASS — local selection and file availability

## Objective

Confirm that educational requests map to appropriate existing character poses, and that the selected files are present and readable in the tested final archive.

## Test cases

Asset directory: `01-characters/CHAR-001/2D/poses/` (relative to Skill root).

| Case | Request / purpose | Asset ID | Filename | Result |
|---|---|---|---|---|
| S01 | Greeting / welcome | POSE-001 | pose-waving.png | PASS |
| S02 | Explain a learning object | POSE-002 | pose-pointing.png | PASS |
| S03 | Reading / literacy | POSE-003 | pose-reading.png | PASS |
| S04 | Writing / worksheet | POSE-004 | pose-writing.png | PASS |
| S05 | Listening / sitting | POSE-005 | pose-sitting.png | PASS |
| S06 | Walking / exploration | POSE-006 | pose-walking.png | PASS |
| S07 | Celebrate progress | POSE-007 | pose-celebrating.png | PASS |
| S08 | Thinking / quiz | POSE-008 | pose-thinking.png | PASS |
| S09 | Present a topic | POSE-009 | pose-presenting.png | PASS |

## Production evidence

- TEST-003: the pointing asset was used in the alphabet poster from the initial portable package.
- TEST-005: writing and celebrating assets were used in the counting worksheet from the final package.
- Static expression files are not interchangeable facial rig components.
- Preserve aspect ratio and use existing PNGs rather than regenerating the character when appropriate.

## Limitations

The mapping and existence checks were performed locally. These are not nine independent Claude runtime invocations. No automatic activation, voice generation, 3D rig or video renderer has been tested. Individual pose source dimensions range from 164–310 px wide and 307–360 px tall; large printed reproductions may look soft.

[Testing overview](README.md) | [Consolidated results](test-results.md)
