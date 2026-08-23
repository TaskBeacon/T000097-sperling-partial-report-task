# Task Plot Review

## Iteration Record

1. Rejected: task content was accurate, but the image used a decorative dark gradient and did not preserve the required blank header band.
2. Rejected: white background and header were corrected, but the delayed-partial annotation incorrectly included `0 ms`, and both tone annotations contained the literal scaffolding words `speaker icon`.
3. Accepted: targeted text edit removed the inaccurate/scaffolding text while preserving the task flow.

## Evidence Match

- PASS: title and construct match the canonical task.
- PASS: representative rows cover whole report, immediate partial report, and delayed partial report.
- PASS: phase order matches `src/run_trial.py`.
- PASS: fixation, matrix, report, ITI, cue-delay, response-window, and tone timings match config.
- PASS: every matrix contains exactly three rows of four letters and uses the same example array across rows.
- PASS: the delayed row contains only the configured 150/300/500/1000-ms variants and no incorrect zero-delay label.
- PASS: auditory cues do not visually highlight or identify a matrix row.
- PASS: the 2500/650/250-Hz top/middle/bottom mapping is correct.
- PASS: no trial feedback, reward, score, or response key was invented.

## Visual Quality

- PASS: all labels are readable at document preview size.
- PASS: no garbled or misspelled condition/timing labels.
- PASS: rows, arrows, screen boxes, and separators establish temporal order without overlap.
- PASS: the layout uses a flat white scientific-figure style without decorative scenery.
- PASS: centered title and `Construct:` subtitle fit within the reserved header.
- PASS: the borderless TaskBeacon lockup is correctly sized at top right and does not overlap content.
- PASS: raw timeline image is preserved as `references/task_plot_timeline_raw.png`.

## README Embed

- PASS: `README.md` places `![Task Flow](task_flow.png)` immediately under `## 2. Task Flow`.

