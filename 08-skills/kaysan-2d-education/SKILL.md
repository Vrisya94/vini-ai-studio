---
name: kaysan-2d-education
description: Create Indonesian or English early-childhood educational materials featuring VINI AI STUDIO character CHAR-001 Kaysan. Use when asked for Kaysan posters, flashcards, worksheets, stories, presentations, learning games, storyboards, or 2D character compositions. Reuse bundled PNG assets and preserve the approved design; report missing assets or unavailable tools.
---

# Kaysan 2D Education — VINI AI STUDIO

Version: 1.0 | Character: CHAR-001

## 1. Scope and references

Use this skill for static 2D educational content and production plans. Resolve paths relative to the directory containing this SKILL.md, not the working directory. Never require network access for bundled assets.

- Read [skill asset index](skill-asset-index.md) to locate images.
- Read [portable production reference](production-reference.md) for identity, style, and workflows.
- Read [color documentation](01-characters/CHAR-001/2D/color-palette.md) when choosing colors.
- If present, read the owner's canonical `01-characters/CHAR-001/identity.md`, `master-prompt.md`, and `style-guide.md` (all inside that directory). These take precedence over the portable summary on character and design details. If absent, use the portable reference; do not claim to have read them.
- If present, `ASSET-REGISTRY.md` is the wider studio catalog; entries outside this skill are not bundled merely because the catalog lists them.

## 2. Production workflow

1. Identify the learning objective, audience, output format, language and any requested dimensions. Default to Indonesian, preschool learners (PAUD/TK), and approved 2D style. Use sensible defaults for optional details.
2. Check the required local files in the asset index. Open the master and the selected PNG when visual inspection is supported. If a required file is unavailable, identify it and offer a suitable verified fallback.
3. Reuse the existing transparent master or individual pose first. Do not redraw Kaysan unnecessarily. Preserve aspect ratio, alpha channel, signature outfit and existing illustration details. Expressions are separate static images, not interchangeable face layers.
4. Build the content with available tools. For a poster or worksheet, place the actual PNG into the output when possible, using an image or document composition tool or code. Use accurate text and answers. For a functional game, produce and test actual interaction if supported. Do not substitute a mockup for a working game.
5. For new illustrations or videos, create a production prompt if the necessary generation or rendering tool is unavailable. Never claim to render an image or video without a real output. The bundled PNGs are not a rig, mesh, voice model or animated sequence.
6. Check the completed result: character identity, readability, factual accuracy, file format, aspect ratio, intended dimensions and transparency when required. Check files and output existence rather than just describing the checks.
7. Deliver the requested artifact or clearly label the output as a draft, plan or prompt. Mention material limitations. Do not overwrite approved assets. New illustrations require owner review.

## 3. Visual identity

Kaysan is a fictional cheerful educational explorer, concept age 3–4. Preserve short dark hair and natural fringe, expressive dark eyes, blue short-sleeve polo, cream woodland-patterned short overalls, brown buttons, matching cream bucket hat, black hat strap, and white double-strap sneakers. Follow the actual master for silhouette and soft-shaded cartoon style. The illustrated master takes priority over descriptive wording for visual details. The concept is not a profile of the original photo subject.

## 4. Output defaults

- Posters and worksheets: A4 portrait, clear hierarchy and readable text; use actual PNGs and enough answer space. Include answer keys separately when useful.
- Flashcards: one concept per card, consistent size and accurate labels.
- Presentations: 16:9, one main idea per slide.
- Stories: simple introduction, discovery, learning activity, positive resolution.
- Storyboards: scene, duration, asset, action, narration, text and transition; not a rendered video.
- Learning games: simple controls, supportive feedback, retry, accurate answer checking; avoid collecting personal information.

## 5. Privacy and safety

Use only approved illustrated assets and authorized materials. Never request, distribute or impersonate the original child's personal photo or voice. Do not infer personal details. Keep learning content age-appropriate, safe and respectful. Do not publish, upload elsewhere or modify source files without authorization. Do not request credentials or assume access to a private GitHub repository.

## 6. Examples and acceptance tests

- "Buat poster huruf A dengan Kaysan": choose POSE-002, compose a readable poster using the real pointing PNG, verify the letter and vocabulary.
- "Buat worksheet angka 1–5": choose POSE-004, produce counting exercises and answer key, verify quantities.
- "Tampilkan pose Kaysan membaca": locate `01-characters/CHAR-001/2D/poses/pose-reading.png` and return or use the actual file if supported.
- "Buat animasi 3D Kaysan": explain that the bundle contains static PNGs only; offer a storyboard or production prompt, not a fictional rendered file.

For an inventory test, count only PNGs inside the bundled 2D directory. Expected: 6 primary PNGs, 5 expressions, 9 poses, 20 total. List missing files explicitly. Do not confuse image sheets with individual assets.
