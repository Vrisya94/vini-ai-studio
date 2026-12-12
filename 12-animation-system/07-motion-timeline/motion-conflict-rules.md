# Motion Conflict Rules
VINI-MOT-CONFLICT-001 | v1.0

Reject invalid frame numbers, scene gaps/overlaps, duplicate track/clip/cue IDs, unknown motion IDs, incompatible versions/categories, clips beyond their scene or overlapping clips on the same track. One background, character and camera per scene. Respect asset eligibility, preset duration, and terminal behavior. Reveal members must be unique eligible object tracks with no competing sprite clip. No motion on screen/title tracks. No motion clip anywhere in the protected scene for this pilot; no cut inside [1050,1200), no audio cue in that interval. The answer scene starts at 1200, not before. Do not add frames.

Check each composed foreground bounding box against 5% safe margin; background must cover full canvas. Screen coordinates bypass camera; apply complete scene fade only at closing. Do not use a silent clamp to hide clipping. The fixed pilot is validated by regenerating the source projection from pinned STEP 4–8 plans; any differences (including unapproved asset selection, cue changes or title changes) require review and new version. The structural checker is not a universal planner and does not authorize any edited plan.

All audio stays disabled; optional closing sparkle overlaps visual fade only as a disabled proposal requiring future timing review. No lip sync or actual waveform validation. Never treat a numerical PASS as final content/rights approval. Release remains BLOCKED.
