# Engine architecture
VINI-MOT-ENGINE-ARCH-001 | v1.0

```
Read-only trusted snapshot -> Adapter (STEP9/10 or STEP11)
 -> Absolute frame state -> Verified AssetLoader (SHA/size/alpha)
 -> Sprite compositor + camera -> opaque RGB world
 -> Fixed screen title/body -> transition -> PNG + preview report
```

- `timeline_adapter.py`: exact pilot or regenerated deterministic plan. Plan copied into session, frame is integer [0,total). No retiming, arbitrary plan modification, or automatic audio binding. Source snapshot hashes protect accidental drift, not maliciously rewritten code/snapshot; verify source provenance independently.
- `asset_loader.py`: exact registered ID/path/sha/crop; rejects traversal and non-PNG/size mismatch. Crop alpha>0 in memory; preserves semi-transparent edges. Cache LRU max 64 MiB of cropped RGBA data, not total RAM. Source snapshot must remain immutable during execution; cached images are not reread each frame. Only selected assets decode; all 282 byte hashes audited in test.
- `sprite_compositor.py`: inverse affine from original visible crop, preserve contain-fit ratio, pivot, uniform scale, clockwise rotation in y-down, translation normalized to canvas, camera. Bicubic resampling, alpha compositing, stable z order. Background full-coverage check; no transparent output. No generated modifications to source assets. `camera_processor.py`: normalized center and zoom 1–1.12, screen overlays bypass it.
- `text_layer.py`: title/body wrapping and fit in existing slot; rejects if text cannot fit minimum size. Cream panel and dark green text are draft styling, not original PNG edits; font supplied at runtime with recorded SHA-256. Glyph coverage, language/pedagogical review and font licensing must be checked independently. No subtitle burn-in.
- `transition_processor.py`: encoded sRGB RGB blend, slide/wipe integer shared boundary, dip to cream. All eight presets have synthetic buffer tests; production frame renderer only accepts cut, fade in/out (actual plans use cut and fade out); no automatic two-world scheduling. Fade operates on whole current scene including screen text.
- `frame_renderer.py`: outputs one RGB frame plus metadata. `preview_renderer.py`: bounded batch with PNG/report checksums, no write under repository, no overwrite. Incomplete outputs are flagged and not approved. No MP4 or audio.

## Memory and output
Sequential per-frame rendering; decode cache is capped separately from interpreter, decoder temporary buffers, source bytes and output canvases. Limit 120 frames per invocation, one job at a time; preview Lite preferred. A full-resolution frame needs about 7.91 MiB for RGBA, 5.93 MiB for RGB excluding overhead. No memory guarantee across runtimes. Actual observed peak RSS and cache usage are in validation report. Check destination quota before every job; PNG sizes depend on content. Never store all frames in private GitHub by default.
