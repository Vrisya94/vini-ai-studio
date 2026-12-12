# STEP 5 Pose & Expression Test Plan
Document ID: VINI-MOT-STATE-TEST-001 | Version 1.0

| ID | Scenario | Expected | Owner runtime |
|---|---|---|---|
| PE05-01 | Original source integrity | 282 PNG hashes; 404 unique audio IDs | NOT_RUN |
| PE05-02 | Pose and expression register | 9 + 5 distinct, original IDs | NOT_RUN |
| PE05-03 | Alpha bounds and pivot provenance | Exact STEP 3 values; no derived image | NOT_RUN |
| PE05-04 | Group common-height fit | 252 numerical fit checks; no stretch | NOT_RUN |
| PE05-05 | Directed transition rules | 72 pose + 20 expression pairs | NOT_RUN |
| PE05-06 | State resolution | 1350 sampled frames, 6 states | NOT_RUN |
| PE05-07 | Protected pause | 150 frames static, silent; no switch | NOT_RUN |
| PE05-08 | Invalid states | Reject 11 negative cases | NOT_RUN |
| PE05-09 | Visual alignment | Compare actual head, feet, prop contact, sharpness | NOT_RUN |
| PE05-10 | Cut continuity | Inspect actual animation at scene boundaries and approved in-scene cuts | NOT_RUN |
| PE05-11 | Cloud execution and privacy | Authorized access, no unexpected media disclosure or costs | NOT_RUN |
| PE05-12 | Release review | Actual output, rights and approval required; BLOCKED | NOT_RUN |

The reference test script can be run in an existing compatible Python 3 environment using `--root` pointing to the merged repository. No local setup required. The geometric test uses 3 canvas sizes, 3 slots, 14 assets and 2 modes; not an anatomical or composited-scene test. The pilot remains plan-only. Do not alter original PNGs or mark runtime tests PASS without evidence.
