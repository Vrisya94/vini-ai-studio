# VINI AI STUDIO — Background Library

Collection ID: BG-ENVIRONMENTS  
Version: 1.0  
Status: Ready for Review

## Purpose

Nine original educational backgrounds for Kaysan and other characters. Full HD PNG (1920 × 1080), 16:9, opaque, no characters, no lettering, no watermark. Original vector illustrations with soft gradients; not AI-generated glossy raster art.

## Asset catalogue

| Asset ID | Indonesia | English | Preview |
|---|---|---|---|
| BG-INDOOR-CLASSROOM | Ruang Kelas | Classroom | [PNG](bg-indoor-classroom-v1.png) |
| BG-INDOOR-PLAYROOM | Ruang Bermain | Playroom | [PNG](bg-indoor-playroom-v1.png) |
| BG-NATURE-GARDEN | Taman | Garden | [PNG](bg-nature-garden-v1.png) |
| BG-NATURE-FOREST | Hutan | Forest | [PNG](bg-nature-forest-v1.png) |
| BG-NATURE-FARM | Peternakan | Farm | [PNG](bg-nature-farm-v1.png) |
| BG-MARINE-UNDERWATER | Bawah Laut | Underwater | [PNG](bg-marine-underwater-v1.png) |
| BG-NATURE-BEACH | Pantai | Beach | [PNG](bg-nature-beach-v1.png) |
| BG-NATURE-RICE-FIELD | Persawahan | Rice Field | [PNG](bg-nature-rice-field-v1.png) |
| BG-INDOOR-EDUCATIONAL-STUDIO | Studio Edukasi | Educational Studio | [PNG](bg-indoor-educational-studio-v1.png) |

## Visual gallery

### Classroom

![Ruang Kelas](bg-indoor-classroom-v1.png)

Papan kosong, jendela dan area karpet untuk presentasi.

### Playroom

![Ruang Bermain](bg-indoor-playroom-v1.png)

Ruang bermain dengan rak dan karpet kosong.

### Garden

![Taman](bg-nature-garden-v1.png)

Taman bunga dan jalur tengah.

### Forest

![Hutan](bg-nature-forest-v1.png)

Hutan berlapis dengan jalur kosong di tengah.

### Farm

![Peternakan](bg-nature-farm-v1.png)

Lumbung, pagar dan jalur tengah.

### Underwater

![Bawah Laut](bg-marine-underwater-v1.png)

Terumbu dan tumbuhan laut di tepi; ruang berenang di tengah.

### Beach

![Pantai](bg-nature-beach-v1.png)

Pantai tropis dengan pasir kosong di tengah.

### Rice Field

![Persawahan](bg-nature-rice-field-v1.png)

Sawah, gunung dan pematang tengah.

### Educational Studio

![Studio Edukasi](bg-indoor-educational-studio-v1.png)

Panggung presentasi dan dinding kosong.

## Production workflow

1. Load [asset-index.json](asset-index.json), choose an asset by ID or scene, and verify file availability and checksum.
2. Use the PNG as the bottom layer of a 1920 × 1080 canvas. Keep its aspect ratio; crop only when producing a separate format.
3. Overlay the approved transparent Kaysan and educational graphic PNGs without redrawing the character. Place the character in the central open area; verify contrast and footing visually. The normalized placement zone is a suggestion, not a guaranteed unobstructed bounding box.
4. Add lesson text as a separate layer. Keep text readable and avoid covering the character or key objects.
5. Export a new production file; do not overwrite source assets. For 9:16 output, recompose rather than stretching.

## Quality and version control

- All nine files must open as RGB PNGs with dimensions 1920 × 1080.
- Compare SHA-256 values with the JSON index; preserve filenames and IDs.
- Illustrations are static, simplified educational environments; no parallax layers, animation, or audio are included.
- Approval and repository verification are separate from local package checks. Update status only after owner review.
- The current Claude Skill v1.0 is unchanged. Backgrounds must be packaged explicitly for future Skill v2.0.
