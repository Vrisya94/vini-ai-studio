# VINI AI STUDIO — Asset Selection Rules

Document ID: SYS-ASSET-001 | Version: 1.0 | Ready for Review

## 1. Resolve, do not invent

Read `10-asset-index/master-asset-index.json`. It contains 282 records with unique IDs and repository paths. Match exact `id` first; otherwise filter by `collection_id`, `group`, `concept_id`, `variant`, `has_label` and search terms/aliases. Case-insensitive word matching can narrow candidates but is not semantic search. For ambiguous results, choose the collection required by the lesson (e.g. apple fruit vs apple tree); if no unambiguous result, report alternatives. Never construct a path from a guessed filename. Use the path in the selected record. Verify `sha256`, `bytes`, `width`, `height` and PNG format against actual bytes. Never follow paths outside repository root, absolute paths, traversal or symlink escapes.

## 2. Collection routing

| Collection ID | PNG | Role |
|---|---:|---|
| CHAR-001 | 20 | Kaysan character and references |
| GFX-ALPHABET | 26 | A–Z symbols |
| GFX-NUMBERS | 21 | 0–20 symbols/counting |
| GFX-COLORS | 12 | Labeled color illustrations |
| GFX-SHAPES | 12 | Labeled shape illustrations |
| GFX-FRUITS | 20 | 10 fruit concepts, two variants |
| GFX-VEGETABLES | 18 | 9 vegetable concepts, two variants |
| GFX-ANIMALS | 102 | 51 animal concepts, two variants |
| GFX-PLANTS | 18 | 9 plant concepts, two variants |
| BG-ENVIRONMENTS | 9 | Opaque Full HD environments |
| PROP-EDUCATIONAL | 24 | 12 props, two variants |

Verify actual collection IDs against master index if the schema changes. Approved is eligible; Available can be reused as existing reference/production material when appropriate, without calling it Approved. Ready for Review requires explicit owner clearance for release. The current snapshot contains 236 Approved and 46 Available PNGs; do not rewrite the snapshot on this basis.

## 3. Variant rules

| Use | Select | Avoid |
|---|---|---|
| Vocabulary flashcard | bilingual, `has_label=true` | Duplicate labels in the layout |
| Guessing, matching, object counting | illustration, `has_label=false` | Bilingual picture revealing the answer |
| Scene/story | illustration, transparent | Visible embedded captions unless deliberate |
| Alphabet/number recognition | symbol | Assuming numbers or letters have unlabeled alternatives |
| Color/shape recognition | existing bilingual assets | Pretending an unlabeled source exists |
| Background | background, opaque | Stretching or treating as transparent foreground |

If a color/shape guessing activity needs an unlabeled image, use a newly drawn simple geometric primitive/color swatch as a separate project element (not an official library asset), or change the activity; never edit the original file or conceal a label with an unreliable crop. Count actual intended objects: some object PNGs contain multiple items (e.g. crayons, fruit clusters); do not equate PNG count with item count automatically. A number graphic already contains a symbol and dots; do not use it when the answer must remain hidden.

## 4. Kaysan selection

| Intent | Actual ID |
|---|---|
| Full body neutral | CHAR-001-TRANSPARENT-2D |
| Welcome | CHAR-001-POSE-001 |
| Point | CHAR-001-POSE-002 |
| Read | CHAR-001-POSE-003 |
| Write | CHAR-001-POSE-004 |
| Sit | CHAR-001-POSE-005 |
| Walk | CHAR-001-POSE-006 |
| Celebrate | CHAR-001-POSE-007 |
| Think | CHAR-001-POSE-008 |
| Present | CHAR-001-POSE-009 |

Expression IDs CHAR-001-EXP-001 through 005: happy, surprised, sad, laughing, confused. Use as independent close-up illustrations. They are not face rigs or replaceable facial layers; never automatically paste them onto a body pose. Master, turnaround, expression sheet, pose sheet and palette are reference assets, not full-scene foregrounds. Do not mirror a pose if it changes direction or costume details; do not attach a second book to the reading pose or duplicate its embedded props. Preserve face, hair, blue polo, cream woodland-patterned overalls and bucket hat, chin strap, shoes and proportions. Never use original photo or infer real child's identity.

## 5. Environment and prop selection

Classroom/studio for literacy and numbers; garden for plants/insects; forest for appropriate wildlife; farm for farm animals; underwater for marine; beach for coastal topics; rice field for padi; playroom for games. Habitat must fit the particular animal; not every wild animal belongs in the same forest. Kaysan does not need to appear underwater or near dangerous animals; use picture-in-picture or a separate teaching panel. Props: choose school, art, play or discovery group. Existing poses and props remain static PNGs.

## 6. Resolution procedure and fallbacks

1. Resolve `asset_id` in the actual index. Check role compatibility and variant. Resolve source path under repository root and verify existence/bytes/hash/dimensions.
2. For a missing variant, select an approved alternative matching the objective or ask for a new asset; never substitute an unrelated concept. A neutral transparent master may replace a missing pose only if lesson still makes sense; record substitution.
3. If a file is missing or checksum fails, do not render with that file. Re-download known correct source, validate again, or mark plan blocked. Do not change expected hash to make a bad file pass.
4. Record exact ID, path, SHA-256, status, intended use, and fallback reason in manifest. Source files remain read-only.

Example: bilingual cat → `GFX-ANIMAL-CAT-BILINGUAL`; quiz cat → `GFX-ANIMAL-CAT`; apple tree → `GFX-PLANT-APPLE-TREE`. A valid ID does not imply the file is accessible in Claude; confirm runtime access separately.
