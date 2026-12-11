# VINI AI STUDIO — Audio Rights & License Policy

- Document ID: VINI-AUD-RIGHTS-001
- Version: 1.0
- Stage: TAHAP 25 — STEP 3
- Status: Proposed baseline — pending owner approval
- Repository path: `05-audio/audio-rights-policy.md`
- Companion documents: [Audio Architecture](audio-architecture.md), [Audio Format Standard](audio-format-standard.md), [Rights Register](audio-rights-register.json), [License Metadata Template](audio-license-metadata-template.json)

## 1. Purpose and scope

This internal policy covers character voices, narration, pronunciation, sound effects, background music, source recordings, edited masters, distribution derivatives, and audio embedded in educational products or custom skill packages. It implements AQC-01 (Source and rights) from VINI-AUD-FMT-001 and the release gates from VINI-AUD-ARCH-001. It is not a contract, blanket license, or legal certification. Seek qualified advice for unclear rights or commercial agreements; where a minor is involved in a project agreement, ask a parent or guardian and an appropriate professional to review it.

The existing visual FULL EDITION v2.0, SKILL.md, visual Master Asset Index and ASSET-REGISTRY.md remain unchanged. No voice, music, audio file or license has been cleared by STEP 3.

## 2. Rights review before production

| Source type | Required review | Studio default |
|---|---|---|
| original_synthesis | Confirm original composition/design; check any instruments, samples, tools or other underlying material | Pending until documented |
| adult_performer | Document permission for recording, editing, uses, channels, duration, distribution, and separate AI uses | Pending until documented |
| licensed_synthetic | Verify provider, model, plan, terms/version/date, output rights, voice authorization, storage and redistribution terms | Pending until documented |
| third_party_licensed | Verify original rights holder, exact work/version, license, attribution, and restrictions | Pending until documented |
| public_domain_or_cc0 | Verify status and rights applicable to both underlying work and actual recording, including jurisdiction and other rights | Pending until documented |
| extracted_audio | Verify rights to the original video and each relevant voice, music, recording and performance | Pending until documented |
| unknown | No reliable source or permission | Block use |

A downloaded file, a paid subscription, a purchase receipt, public availability, or the label 'royalty-free' does not by itself establish every requested use. Do not extract or reuse audio from someone else's video without the applicable rights. For music, review the composition and the recording separately, and permission for use with visuals. Keep required credits.

## 3. Voice identity and privacy

- VOICE-001 represents the fictional character Kaysan / CHAR-001, not the voice identity of an actual child. Prefer an original consenting adult performer or an appropriately licensed fictional synthetic voice.
- Do not collect or upload identifiable children's voice recordings for this library. Do not clone or imitate an identifiable person's voice. Do not use an identifiable voice as model input for imitation, even if a source recording is accessible.
- VOICE-002, VOICE-003 and VOICE-004 remain Planned until their sources, use scopes and quality have been reviewed.
- Consent for recording does not automatically include editing, distribution, commercial use, synthetic voice generation, AI processing, training, or transfer to third-party services. Record the permissions separately. AI training and voice cloning are outside the STEP 3 production scope; no cloning is authorized by this policy.
- Use non-identifying role references in GitHub. Keep actual consent evidence, raw personal audio, identities, contact details, signatures, invoices containing personal data, private media links and account credentials in protected storage outside the repository. Do not put these in a custom skill ZIP either.

## 4. Rights scope and allowed-use matrix

Each scope field is `Allowed`, `Not allowed`, `Unknown`, or `Not applicable`. Unknown is not permission; Not applicable is not permission for an actual planned use. Record the rationale in the private evidence. An asset may be cleared for some uses and prohibited for others. Review the exact asset ID, content version and file variant.

| Scope field | Meaning |
|---|---|
| local_production | Local playback and internal production |
| editing | Trimming, processing and permitted adaptation |
| sync_with_visuals | Combining audio with images/video |
| finished_product_distribution | Sharing audio embedded in finished educational products |
| commercial_use | Paid, monetized or other commercial uses |
| standalone_audio_redistribution | Distribution of audio files themselves, including reusable exports |
| repository_storage | Storing or sharing the actual approved asset through GitHub |
| skill_package_distribution | Including audio inside a custom skill or reusable asset package |
| third_party_ai_processing | Sending permitted material to an external AI service for processing |
| ai_training | Use for training/fine-tuning; out of current scope |
| voice_cloning | Prohibited for this studio workflow; out of scope |

Record territory, platform/channel, effective and expiry dates, credit text, license obligations, and any other limits. If commercial use or raw redistribution is unknown, block that use; do not treat permission to distribute a finished video as permission to redistribute a sound library or skill. An approved master does not clear a derivative automatically if the change is outside scope. Private repo access does not override a license.

## 5. Creative Commons and other licenses

| License | Studio handling |
|---|---|
| CC0 | Verify source, scope of dedication and other rights; review before clearance |
| CC BY | Credit, link to license, indicate changes and meet actual terms |
| CC BY-SA | Also check share-alike obligations for adaptations and compatibility |
| CC BY-NC / CC BY-NC-SA | Do not use in a commercial or monetized project under this studio policy without separate suitable permission |
| CC BY-ND / CC BY-NC-ND | Do not use in edited/synchronized products without additional permission; escalate if uncertain |
| Proprietary / stock / AI service terms | Check exact license, plan, restrictions, and whether reusable asset redistribution is allowed |
| Unknown | Do not use |

For music and other sound recordings, synchronization with moving images is treated as an adaptation under CC 4.0 licenses; check the exact legal terms. CC terms may not resolve privacy, publicity, trademark, or third-party rights. Do not apply a studio-wide license to third-party material. These are conservative internal rules, not a full interpretation of copyright law. Do not assume that educational use creates an automatic exemption.

## 6. Rights record and evidence storage

Use a stable `RIGHTS-0001` style reference for each reviewed scope. A record can cover more than one asset only when the evidence explicitly covers all listed IDs and versions. Each linked asset/variant must match the permission and restrictions. Re-review changes in version, source, provider terms or intended use. Do not re-use a rights reference for unrelated permission.

The root-level `audio-rights-register.json` is the non-sensitive operational register. `audio-license-metadata-template.json` is a blank record template, not an actual clearance. The planned `08-rights-and-licenses/` folder is reserved for non-sensitive license references and explanatory documents in STEP 4. Keep original proofs offline in an access-controlled, backed-up location; use opaque references such as `EVID-0001` rather than personal filenames, absolute paths or private links. A reference alone does not establish that proof exists.

Record source type, public source/license URLs only where safe, license identifier and version, dates, non-sensitive reviewer role, exact linked assets/versions/variants, scope, obligations, evidence references, review outcome and change history. An approved asset index entry must retain its `rights_reference` and `license_status` consistent with the rights register. File SHA-256 checks integrity, not ownership or permission.

## 7. Rights status and release gates

| Status | Meaning | Release action |
|---|---|---|
| Pending | Not yet reviewed, incomplete or uncertain | Block |
| Cleared | Evidence verified for declared scope; relevant conditions satisfied | Eligible only for explicitly allowed, current scope |
| Restricted | Limits, dispute, expiry or unresolved restriction requiring review | Block pending resolution for intended release |
| Rejected | Source or use not permitted | Block |

Conservative studio rule: use `Restricted` for unresolved limitations and block release until an appropriate `Cleared` scope is established. A Cleared record can still have explicit Not allowed fields for uses outside its declared scope. No asset is released unless its production status is `Approved`, rights status is `Cleared`, relevant scope fields are `Allowed`, evidence is verified, applicable credits/conditions are met, the asset version/variant matches and the review remains current. If evidence or rights status changes, block new releases and identify existing affected outputs. The rights gate is distinct from technical AQC and owner listening acceptance.

```mermaid
flowchart TD
    A[Identify source and intended use] --> B[Review evidence and permissions]
    B --> C{Scope and proof verified?}
    C -->|No| D[Pending or Restricted or Rejected: block]
    C -->|Yes| E[Record Cleared for allowed scope]
    E --> F[Technical QC and owner approval]
    F --> G{All release gates satisfied?}
    G -->|No| D
    G -->|Yes| H[Release only in cleared scope]
```

## 8. Practical recording and review procedure

1. Before generating or recording, identify source and intended use, including distribution and possible commercial use. Check provider terms before using a service; if age requirements or agreement authority are relevant, follow them and involve a parent/guardian as appropriate.
2. Keep rights evidence locally; assign rights and evidence references without personal data. Create a Pending record from the template, with actual links and scopes when known.
3. Review the evidence with an authorized reviewer. Mark only verified scope fields Allowed. Record applicable limitations, attribution, dates and review outcome.
4. For an allowed production use, generate/edit audio only within scope. Review exact output variants before publication or upload. Update the record if necessary; no fabricated dates, hashes, or approvals.
5. Complete AQC-01, remaining technical/listening checks, and owner approval. Later, link the record from `audio-asset-index.json` (STEP 15). Until the index and release validation are implemented, review manually.
6. Before every release, check dates, terms, current permissions and intended distribution channels. Track affected outputs by project ID; keep change history for rights reviews.

## 9. Change, incident and retirement handling

If permission expires, is disputed, or changes, stop new use and set Restricted or Rejected as appropriate; quarantine affected assets from production, identify derivatives and previously released products, and assess required remedies with the rights holder or qualified adviser. Do not erase legitimate evidence or imply that all licenses can be revoked at will. For sensitive data accidentally committed, stop further sharing and seek repository-administrator assistance: deleting a file in a new commit may leave it in Git history. Follow the official GitHub remediation guidance rather than improvising history rewrites. Preserve only necessary, appropriately protected records and honor applicable retention/consent terms.

## 10. STEP 3 acceptance and change control

- Three new files exist in `05-audio/` on the intended branch; prior three documents remain unchanged.
- Both JSON files parse; the register has zero records, and template defaults are Pending/Unknown with no invented evidence.
- Owner reviews policy and approves documentation only. No actual voice license, commercial permission, recording, music or audio has been cleared.
- STEP 4 creates library subfolders. STEP 15 implements the audio index. Automated rights checks and runtime enforcement are not implemented by these documents alone.
- Revise and version this policy and register format if later production changes require it.

## References

- Creative Commons, [License overview](https://creativecommons.org/cc-licenses/) and [License considerations](https://creativecommons.org/share-your-work/licensing-considerations/version4/).
- Creative Commons, [FAQ](https://creativecommons.org/faq/) (including music synchronization and rights beyond copyright).
- GitHub Docs, [Removing sensitive data from a repository](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository).
- Review the actual license legal text or provider terms for each source before clearance; these links do not grant any audio rights.
