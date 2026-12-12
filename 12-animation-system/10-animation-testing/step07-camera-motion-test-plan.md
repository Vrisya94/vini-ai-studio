# STEP 7 Camera Motion Test Plan
| ID | Check | Expected |
|---|---|---|
| CAM07-01 | Source archive and PNG SHA | 282 exact, 404 unique planned Audio IDs |
| CAM07-02 | Source docs and preset hashes | All match |
| CAM07-03 | Preset IDs, duration, easing, endpoint | Eight valid |
| CAM07-04 | Camera samples and viewport coverage | No background gaps |
| CAM07-05 | Pan direction, zoom and terminal hold | Correct numerical transforms |
| CAM07-06 | Object focus resolution | Feasible center; impossible cases rejected |
| CAM07-07 | World versus screen | Title/controls unchanged, synthetic subtitle bypass |
| CAM07-08 | Original storyboard projection | Six scene references preserved |
| CAM07-09 | Combined character/object/camera pilot | All 1350 frames safe including hidden objects |
| CAM07-10 | Protected response pause | 150 frames identity, no reveal/audio |
| CAM07-11 | Invalid configurations | Rejected |
| CAM07-12 | Actual visual rendering, occlusion, subtitle placement, cloud/MacBook, release | NOT_RUN; BLOCKED |
