# VINI AI STUDIO — EDUCATIONAL PROPS LIBRARY

Collection ID: PROP-EDUCATIONAL  
Version: 1.0  
Status: Ready for Review  
Scope: 12 concepts / 24 PNG assets

## Purpose

Reusable educational objects for PAUD/TK worksheets, flashcards, games, stories and scene compositions with CHAR-001 Kaysan. This collection is separate from the props already drawn into character poses.

## Visual and technical standards

- 1200 × 800 px RGBA PNG; transparent landscape canvas.
- Original 2D vector cartoon with soft gradients; VINI palette-inspired colors and consistent outlines.
- Both variants share the same source illustration; the bilingual version is resized proportionally for labels.
- Illustration-only assets contain no text; ruler/clock marks are graphic ticks, not numerals. Book pages are blank.
- Bilingual label: Open Sans Bold and Regular, #2B2E30 and #4C3024; use a light background for readability.
- No logos or watermarks. Objects are stylized, not engineering or scientific references; sizes are not relative to each other.
- Source PNGs must not be overwritten during composition. Props are static, not rigged or layered animation assets.

## Asset registry

| Concept ID | Indonesia | English | Group | Illustration | Bilingual | Status |
|---|---|---|---|---|---|---|
| PROP-EDUCATIONAL-BOOK | Buku | Book | school | [PNG](prop-educational-book-v1.png) | [PNG](prop-educational-book-bilingual-v1.png) | Ready for Review |
| PROP-EDUCATIONAL-PENCIL | Pensil | Pencil | school | [PNG](prop-educational-pencil-v1.png) | [PNG](prop-educational-pencil-bilingual-v1.png) | Ready for Review |
| PROP-EDUCATIONAL-SCHOOL-BAG | Tas Sekolah | School Bag | school | [PNG](prop-educational-school-bag-v1.png) | [PNG](prop-educational-school-bag-bilingual-v1.png) | Ready for Review |
| PROP-EDUCATIONAL-RULER | Penggaris | Ruler | school | [PNG](prop-educational-ruler-v1.png) | [PNG](prop-educational-ruler-bilingual-v1.png) | Ready for Review |
| PROP-EDUCATIONAL-CRAYONS | Krayon | Crayons | art | [PNG](prop-educational-crayons-v1.png) | [PNG](prop-educational-crayons-bilingual-v1.png) | Ready for Review |
| PROP-EDUCATIONAL-PAINT-PALETTE | Palet Cat | Paint Palette | art | [PNG](prop-educational-paint-palette-v1.png) | [PNG](prop-educational-paint-palette-bilingual-v1.png) | Ready for Review |
| PROP-EDUCATIONAL-PUZZLE | Puzzle | Puzzle | play | [PNG](prop-educational-puzzle-v1.png) | [PNG](prop-educational-puzzle-bilingual-v1.png) | Ready for Review |
| PROP-EDUCATIONAL-TEDDY-BEAR | Boneka Beruang | Teddy Bear | play | [PNG](prop-educational-teddy-bear-v1.png) | [PNG](prop-educational-teddy-bear-bilingual-v1.png) | Ready for Review |
| PROP-EDUCATIONAL-BALL | Bola | Ball | play | [PNG](prop-educational-ball-v1.png) | [PNG](prop-educational-ball-bilingual-v1.png) | Ready for Review |
| PROP-EDUCATIONAL-MAGNIFYING-GLASS | Kaca Pembesar | Magnifying Glass | discovery | [PNG](prop-educational-magnifying-glass-v1.png) | [PNG](prop-educational-magnifying-glass-bilingual-v1.png) | Ready for Review |
| PROP-EDUCATIONAL-GLOBE | Globe | Globe | discovery | [PNG](prop-educational-globe-v1.png) | [PNG](prop-educational-globe-bilingual-v1.png) | Ready for Review |
| PROP-EDUCATIONAL-CLOCK | Jam | Clock | discovery | [PNG](prop-educational-clock-v1.png) | [PNG](prop-educational-clock-bilingual-v1.png) | Ready for Review |

## Visual catalog

### Buku — Book

![Buku](prop-educational-book-bilingual-v1.png)

### Pensil — Pencil

![Pensil](prop-educational-pencil-bilingual-v1.png)

### Tas Sekolah — School Bag

![Tas Sekolah](prop-educational-school-bag-bilingual-v1.png)

### Penggaris — Ruler

![Penggaris](prop-educational-ruler-bilingual-v1.png)

### Krayon — Crayons

![Krayon](prop-educational-crayons-bilingual-v1.png)

### Palet Cat — Paint Palette

![Palet Cat](prop-educational-paint-palette-bilingual-v1.png)

### Puzzle — Puzzle

![Puzzle](prop-educational-puzzle-bilingual-v1.png)

### Boneka Beruang — Teddy Bear

![Boneka Beruang](prop-educational-teddy-bear-bilingual-v1.png)

### Bola — Ball

![Bola](prop-educational-ball-bilingual-v1.png)

### Kaca Pembesar — Magnifying Glass

![Kaca Pembesar](prop-educational-magnifying-glass-bilingual-v1.png)

### Globe — Globe

![Globe](prop-educational-globe-bilingual-v1.png)

### Jam — Clock

![Jam](prop-educational-clock-bilingual-v1.png)

## Educational notes

- **Buku / Book:** Buku digunakan untuk membaca dan belajar. Halaman ilustrasi sengaja kosong.
- **Pensil / Pencil:** Pensil digunakan untuk menulis dan menggambar.
- **Tas Sekolah / School Bag:** Tas sekolah membantu membawa buku dan perlengkapan belajar.
- **Penggaris / Ruler:** Penggaris membantu membuat garis lurus; tanda pada gambar bersifat ilustratif, bukan skala ukur nyata.
- **Krayon / Crayons:** Krayon digunakan untuk mewarnai gambar.
- **Palet Cat / Paint Palette:** Palet cat digunakan untuk meletakkan dan mencampur warna.
- **Puzzle / Puzzle:** Potongan puzzle disusun agar membentuk gambar atau pola.
- **Boneka Beruang / Teddy Bear:** Boneka beruang dapat menjadi teman bermain dalam cerita imajinatif.
- **Bola / Ball:** Bola dapat digunakan untuk bermain lempar tangkap atau sepak bola di tempat yang sesuai.
- **Kaca Pembesar / Magnifying Glass:** Kaca pembesar membantu melihat detail benda kecil; jangan arahkan ke matahari.
- **Globe / Globe:** Globe adalah model Bumi. Bentuk benua pada gambar disederhanakan dan bukan peta akurat.
- **Jam / Clock:** Jam membantu mengenal waktu. Ilustrasi menggunakan tanda jam tanpa angka dan menunjukkan sekitar pukul 10.10.

## AI asset selection and composition

Read [asset-index.json](asset-index.json). Match `name_id`, `name_en`, `concept_id` or `group`. Use `illustration` for scene composition and unlabeled quizzes, and `bilingual` for vocabulary learning. Resolve `file` relative to this index, or `repository_path` from the repository root. Check availability and approval before production. Preserve alpha, proportions and the original artwork; place a background first, then props/character as appropriate, then text. Adjust relative size to the scene, not to the asset canvas. Do not assume a static prop is attached to a character hand or animated. Do not claim that this library is installed or directly accessible in Claude: a rebuilt package and runtime testing are required.

## Quality control

- Verify 12 concepts, 24 unique IDs and files.
- Verify PNG, RGBA, dimensions, alpha range and transparent corners.
- Compare SHA-256 checksums with the JSON index; verify relative links.
- Review visual clarity and bilingual spelling before owner approval.
- Version 1.0: initial release, pending owner approval. Generator unavailable; original vector alternative used.
