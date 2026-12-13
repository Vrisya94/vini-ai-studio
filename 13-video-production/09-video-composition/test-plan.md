# Test plan
1. Node tests: fixture generation, upstream report validation, scene frame ranges, asset inventory, subtitle bounds, pause, mouth state, opacity, final fade, invalid lip/QC/hash rejection, missing actual rights, PNG rejection.
2. Chromium: open workbench, fixture, scrub, audio metadata, export manifest/QC/PNG, import six files, empty import blocked, PNG mismatch, reset. Positive original PNG tests only when bytes available.
3. MacBook: repeat guide via file://; check six scenes and pause, save exports, optional PNG matching. Do not mark actual audio or mouth rig as approved. All output private. See QC report for tests actually run.
