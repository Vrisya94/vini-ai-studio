# TEST-001 — Asset Validation

**VINI AI STUDIO | CHAR-001 | Skill v1.0**

Date: 2026-12-09  
Environment: ChatGPT local file validation  
Result: PASS with advisory notes

## Tested archive

Filename: `kaysan-2d-education-v1.0-final.zip`  
Size: 10,231,574 bytes  
SHA-256: `90406cad2113dc5aaa9401619a4bddcfa992dac5464b53bc42dcbf58f2c62060`

The checksum identifies the tested archive, not the current GitHub repository or future rebuilt packages.

## Verification results

| Check | Expected | Observed | Result |
|---|---|---|---|
| ZIP CRC/integrity | No corrupt entries | No corrupt entries | PASS |
| Skill directory | kaysan-2d-education/ | Present | PASS |
| SKILL.md | At Skill directory root | Present | PASS |
| YAML metadata | name and description | Parsed; name matches directory | PASS |
| Primary PNGs | 6 | 6 | PASS |
| Individual expressions | 5 | 5 | PASS |
| Individual poses | 9 | 9 | PASS |
| PNG decoding | 20 | 20 | PASS |
| PNG transparency | 15 assets | 15 RGBA files, alpha extrema 0 and 255 | PASS |
| Markdown files | 12 | 12 | PASS |
| Core files | 32 | 32 | PASS |
| Relative Markdown link occurrences | Resolve within scope | 182 of 208 resolve | Advisory |
| macOS metadata files | Prefer none | 46 additional files | Advisory |

## Inventory

All paths below are relative to the Skill root. Six primary PNGs are under `01-characters/CHAR-001/2D/`:

| Filename | Dimensions (px) | Mode |
|---|---:|---|
| master-2d.png | 1086 x 1448 | RGB |
| master-2d-transparent.png | 1086 x 1448 | RGBA |
| turnaround-front-side-back.png | 1448 x 1086 | RGB |
| expressions.png | 1448 x 1086 | RGB |
| poses.png | 1448 x 1086 | RGB |
| color-palette.png | 1800 x 1170 | RGB |

The five `expression-*.png` files are in `2D/expressions/`, and nine `pose-*.png` files are in `2D/poses/`, within CHAR-001. All contain both transparent and opaque pixels. No additional full visual approval of each asset is implied by decoding and alpha checks.

## Advisory findings

- macOS added `__MACOSX/`, `.DS_Store` and AppleDouble metadata. Remove them when preparing a clean release archive; do not change original asset bytes unnecessarily.
- The 26 unresolved relative link occurrences (18 unique targets) are in ASSET-REGISTRY.md, referring to broader studio folders or documentation not bundled in this Skill. These do not indicate missing Kaysan PNGs. A scoped registry or clearly labeled external references is recommended for release.
- Several canonical documents may retain older review status labels even though owner approval was recorded in the conversation. Align them in a later documentation revision.

## Conclusion

The archive passes local integrity and core asset validation. This is not certification of installation, automatic activation or runtime compatibility in Claude. Revalidate after any package changes.

[Testing overview](README.md) | [Consolidated results](test-results.md)
