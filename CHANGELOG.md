# CHANGELOG

## Unreleased

- Cover all 15 partial-report cells and three whole reports in every diagnostic profile.
- Reject diagnostic profiles in human sessions and resolve tone paths relative to the task root.
- Record participant, mode, seeds, cue pitch and incomplete or excess response counts.

## [0.1.0] - 2026-08-24

### Added

- Added the literature-audited whole-report and three-row partial-report task.
- Added 0, 150, 300, 500, and 1000-ms post-display cue delays.
- Added reproducible 250/650/2500-Hz program-generated row-cue tones.
- Added deterministic 3 × 4 letter matrices and position-based scoring.
- Added human, QA, scripted-simulation, and sampler-simulation profiles.
- Added reference mappings, task-logic audit, tests, and TAPS metadata.

### Changed

- Adapted the original multi-session procedures to a balanced randomized two-block baseline while retaining the original sensory manipulation and scoring scale.
- Used equal-amplitude cue tones instead of reproducing the paper's uncomfortable high-tone loudness.

### Fixed

- Ensured all participant-facing Chinese text is config-defined and rendered with SimHei.
- Ensured the response window retains every valid letter key until its fixed deadline.

