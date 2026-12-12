# STEP 3 — Motion Asset Preparation Test Plan
Document ID: VINI-MOT-TEST-003 | Version 1.0

| ID | Scenario | Expected | Runtime on owner device |
|---|---|---|---|
| MA-01 | Decode all 282 original PNGs, compare size/mode/bytes/hash | 282 match | NOT_RUN |
| MA-02 | Match all four metadata tables to exact IDs | 282 each | NOT_RUN |
| MA-03 | Compute nonzero alpha and >=128 core bounds | In source, nonempty; 268 virtual crops | NOT_RUN |
| MA-04 | Verify Waving 206×354, bounds [8,8,198,348] | Visible 190×340, lower center [103,348] | NOT_RUN |
| MA-05 | Check 14 opaque assets | Full rectangle; 9 background, 5 references | NOT_RUN |
| MA-06 | Reference assets | Null pivot/anchor; no runtime motion | NOT_RUN |
| MA-07 | Check 115 bilingual and 47 symbol assets | Whole image; readability retained | NOT_RUN |
| MA-08 | Fit poses to target scene and compare contact/size | No jump or clipping; manual review | NOT_RUN |
| MA-09 | Inspect standalone expressions | No face overlay assumption | NOT_RUN |
| MA-10 | Verify six pilot scenes and protected pause | 45s, [35,40) quiet | NOT_RUN |
| MA-11 | Tamper metadata in test copy | Verifier fails, original intact | NOT_RUN |
| MA-12 | Cloud render/preflight | NOT_RUN until provider/rights/budget/engine available | NOT_RUN |

Package validation distinguishes development-environment checks from future owner runtime. No manual visual review or render has been performed here. Do not upload local test reports, credentials, or raw caches. No extra installation required on MacBook.
