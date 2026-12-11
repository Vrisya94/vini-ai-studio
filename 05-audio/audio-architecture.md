# VINI AI STUDIO — Audio Architecture

- Document ID: VINI-AUD-ARCH-001
- Version: 1.0
- Stage: TAHAP 25 — STEP 2
- Status: Proposed baseline — pending owner approval
- Repository path: `05-audio/audio-architecture.md`
- Companion document: [Audio Format Standard](audio-format-standard.md)

## 1. Purpose and scope

Build a reusable audio library for educational flashcards, games, storybooks, presentations and future animated videos. Prioritize local production, reproducible files and traceable rights. The existing FULL EDITION v2.0 (282 visual PNGs and 43 supporting files, as reported in TAHAP 24) remains unchanged. Audio is a separate development module; no audio asset or live Claude runtime is certified by this document.

## 2. Proposed architecture

```mermaid
flowchart TD
    A[Approved source or original synthesis] --> B[Private source and rights review]
    B --> C[Recording or generation]
    C --> D[Editing and master export]
    D --> E[Technical and listening QC]
    E --> F[SHA-256 and metadata]
    F --> G[Audio Asset Index]
    G --> H[Approved library and distribution derivatives]
    H --> I[Studio Production System]
    I --> J[Game, storybook, presentation and video]
```

Only approved entries may be used in released productions. Source files, unapproved recordings and rights evidence remain outside GitHub in protected local storage. Derived distribution files have their own checksum and link back to the master. Do not overwrite a previously approved file: create a new version.

## 3. Proposed repository layout

```text
05-audio/
├── README.md                         # existing; preserve in STEP 2
├── audio-architecture.md             # this document
├── audio-format-standard.md           # STEP 2 companion
├── audio-rights-policy.md             # planned STEP 3
├── audio-production-rules.md          # planned
├── voice-style-guide.md               # planned
├── audio-asset-index.json             # planned STEP 15
├── 01-voice-library/
│   ├── VOICE-001-KAYSAN/
│   ├── VOICE-002-NARRATOR-ID/
│   ├── VOICE-003-NARRATOR-EN/
│   └── VOICE-004-EDUCATIONAL-GUIDE/
├── 02-narration/
│   ├── storybook/
│   ├── educational-lessons/
│   └── storyboard/
├── 03-pronunciation/
│   ├── indonesian/
│   └── english/
├── 04-sound-effects/
│   ├── interface/
│   ├── feedback/
│   ├── transitions/
│   └── environment/
├── 05-background-music/
│   ├── opening/
│   ├── learning/
│   ├── storybook/
│   └── closing/
├── 06-audio-production/
│   ├── scripts/
│   ├── templates/
│   └── quality-control/
├── 07-audio-testing/
│   ├── validation/
│   └── runtime-tests/
└── 08-rights-and-licenses/            # non-sensitive references only
```

Only the two STEP 2 documents are added now. Remaining paths are planned, not claims about existing files. Within each content folder, use `master/` and `distribution/` when approved audio is available. Large masters may remain in a backed-up local library; the index must identify the storage location without exposing private absolute paths or credentials. GitHub's browser upload limit is 25 MiB per file; determine a storage strategy later rather than splitting masters arbitrarily.

## 4. Library roles and identity

| ID | Role | Language | Status |
|---|---|---|---|
| VOICE-001 | Fictional Kaysan / CHAR-001 | id-ID; en-US planned | Planned |
| VOICE-002 | Indonesian narrator | id-ID | Planned |
| VOICE-003 | English narrator | en-US (proposed) | Planned |
| VOICE-004 | Educational guide | As specified per asset | Planned |

Voice Library contains fictional voice specifications and approved samples. Use an original consenting adult performer or licensed synthetic voice, not a clone of an identifiable child's voice. No actual source or voice model has been selected. Do not upload personal voice recordings, consent forms, identity documents, secrets or private media to GitHub. A private repository is not a substitute for protected storage.

Narration Library: one clip per storybook page, presentation slide, game instruction or storyboard scene. Initial pilot: TEST-006, Ayo Membaca Bersama Kaysan (NAR-002), six clips, 45-second planned timeline. Scene 5 must preserve the planned five-second response pause. Compare measured clip duration to the allotted window; revise script or timeline rather than forcing unnatural speech. A 45-second video is not yet produced.

Pronunciation Library: Indonesian and English clips linked to actual visual asset IDs. Separate alphabet letter names from phonics. Audit unique concepts against the real Master Asset Index before establishing final counts; variant PNGs are not necessarily separate concepts. Prior planning target of 362 clips is provisional. Sound Effects: initial target 16 gentle original effects. Background Music: initial target six original or appropriately licensed instrumental pieces. These are targets, not completed assets.

## 5. Identifiers and metadata contract

- Voice identity: `VOICE-001`; project grouping: `NAR-002`.
- Audio asset: `AUD-NAR-002-SC01-ID`, `AUD-PRON-ANIMAL-CAT-ID`, `AUD-SFX-FEEDBACK-CORRECT`, `AUD-MUS-001`.
- Stable audio IDs do not change between encodings; version plus variant distinguishes actual files. Never reuse an ID for an unrelated concept.
- Names use lowercase ASCII and hyphens; example `nar-002-sc01-id-v1.wav`.
- The index planned for STEP 15 is `05-audio/audio-asset-index.json` (Master Audio Asset Index). Existing visual `10-asset-index/master-asset-index.json` remains unchanged.

Illustrative planned record, not an actual index entry:

```json
{
  "audio_id": "AUD-NAR-002-SC01-ID",
  "category": "narration",
  "language": "id-ID",
  "voice_id": "VOICE-001",
  "related_visual_assets": ["CHAR-001-POSE-001"],
  "related_project": "TEST-006",
  "scene_id": "SCENE-001",
  "planned_duration_seconds": 5,
  "version": "1.0",
  "status": "Planned",
  "license_status": "Pending",
  "rights_reference": null,
  "files": []
}
```

For each actual file record require variant (`master` or `distribution`), relative path or controlled storage reference, format/codec, sample rate, bit depth when applicable, channels, measured duration, byte size, SHA-256 and parent master checksum for derivatives. Also record transcript where applicable, source type, tool/version if generated, rights scope, QC findings and approval date. Planned fields must not be filled with fabricated results.

## 6. Lifecycle and production gates

`Planned` → `Produced` → `QC Pending` → `Approved`; use `Rejected` or `Retired` when necessary. Rights status is independent (`Pending`, `Cleared`, `Restricted`, `Rejected`). Production release requires both Approved and Cleared, with scope matching intended use. Technical verification alone does not grant usage rights.

QC: verify file decodes; measured format and duration; no clipping or distracting noise; clear pronunciation; correct educational content; suitable volume and tone; timeline alignment; checksum; rights scope; owner listening approval. Record failures without modifying evidence. Missing files or mismatched hashes block release.

## 7. Integration and milestones

STEP 3 rights policy; STEP 4 folders; STEP 5 voice identities; STEP 6–9 method, tools and approved voice pilot; STEP 10–14 narration, pronunciation, effects and music; STEP 15–16 index and explorer; STEP 17–18 integration and runtime tests; STEP 19–20 release registry and acceptance. Existing visual source assets, SKILL.md, ASSET-REGISTRY.md v2.3 and FULL EDITION v2.0 are not edited in STEP 2. Future integration requires explicit versioning and regression tests.

## 8. Acceptance for STEP 2

Confirm both architecture and format standard are readable in `05-audio` on the intended branch. Owner approval covers documentation only. No recording, synthesis, license clearance, audio validation or actual repository modification is performed by this document.
