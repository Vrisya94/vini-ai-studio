# STEP 6 Object Motion Test Plan
TAHAP 26 | Version 1.0

| ID | Test | Expected |
|---|---|---|
| OM06-01 | Visual and audio source inventory | 282 checksums, 404 unique IDs |
| OM06-02 | Source document hashes | All match |
| OM06-03 | Mapping class counts and original metadata | 91/115/47; exact links |
| OM06-04 | Preset uniqueness, checksums and eligibility | 10 presets; 6 or 10 per asset |
| OM06-05 | Frame samples and terminal/loop behavior | All finite; bounded opacity; loop seam |
| OM06-06 | AABB with identity camera on reference slot | All eligible combinations stay inside 5% safe area |
| OM06-07 | Reveal schedule 2–6 members | Step changes; hold terminal |
| OM06-08 | TEST-006 source projection and scene timing | Exact 7 object occurrences, 6 scenes |
| OM06-09 | Pilot frame evaluation and protected pause | 1350 frames, 150 protected frames static apple only |
| OM06-10 | Invalid configurations | Rejected |
| OM06-11 | Actual render, readable labels, overlap with character/captions and audio timing | NOT_RUN |
| OM06-12 | MacBook/cloud performance and release | NOT_RUN; BLOCKED |

Repository deployment and owner review pending. Package-level numerical PASS does not approve visual or educational quality.
