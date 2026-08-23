Use case: infographic-diagram
Asset type: TaskBeacon task flow diagram
Primary request: Create a clean, publication-ready task flow diagram as a timeline collection for the behavioral task described below.

Task: Sperling Partial Report Task
Construct: iconic memory capacity / sensory-memory decay
Rows/conditions:
- Whole report: no tone; type all 12 letters after the matrix disappears.
- Immediate partial: high/mid/low row cue starts at matrix offset; type only the cued four-letter row.
- Delayed partial: blank interval of 150/300/500/1000 ms before the high/mid/low row cue; type only the cued four-letter row.

Timeline phases:
- Whole report: Fixation (500 ms; no response; `+`) -> Matrix (50 ms; no response; exactly `W Q C G` / `I K V M` / `B N D Z` in a centered 3 by 4 grid) -> Report (8 s response window; `TYPE ALL 12`) -> ITI (500 ms; `+`).
- Immediate partial: Fixation (500 ms; no response; `+`) -> Matrix (50 ms; no response; exactly the same centered 3 by 4 grid) -> Tone + report (4 s response window; speaker/wave icon, compact note `0 ms`, `TYPE CUED 4`; tone lasts 500 ms) -> ITI (500 ms; `+`).
- Delayed partial: Fixation (500 ms; no response; `+`) -> Matrix (50 ms; no response; exactly the same centered 3 by 4 grid) -> Blank delay (150 / 300 / 500 / 1000 ms; empty black screen) -> Tone + report (4 s response window; speaker/wave icon, `TYPE CUED 4`; tone lasts 500 ms) -> ITI (500 ms; `+`).

Visual requirements:
- White background, landscape orientation, crisp dark text, restrained condition accent colors.
- One horizontal row per condition or representative trial type.
- Each row contains 3-7 participant-screen snapshots connected by a subtle arrow.
- Each screen snapshot shows the visible stimulus or feedback, not internal variable names.
- Use gray participant-screen boxes, thin black arrows, consistent row spacing, and subtle row separators.
- Place timing labels under each screen in compact text.
- Place condition labels at the left of each row.
- Use short labels only; avoid paragraphs inside the image.
- Make all text legible at normal document preview size.
- Leave a clean blank header band across the top 15-18% of the image. This band is reserved for a fixed title, `Construct: ...` subtitle, and TaskBeacon logo lockup that will be added after generation.
- Add one small legend below the rows: `HIGH 2500 Hz = TOP   |   MID 650 Hz = MIDDLE   |   LOW 250 Hz = BOTTOM`.

Accuracy constraints:
- Do not invent phases, stimuli, condition names, keys, rewards, or timings.
- Do not add people, lab equipment, decorative scenes, logos, or unrelated icons.
- Do not draw the task title, construct subtitle, any logo, watermark, brand mark, or `TaskBeacon` text inside the generated image.
- Draw only the timeline content below the blank header band.
- Do not highlight, outline, color, or label any specific matrix row as cued; the auditory tone alone carries the cue.
- Every matrix must have exactly 3 rows and exactly 4 uppercase letters per row, with no extra or missing letters.
- If a detail is unknown, omit it rather than guessing.
- Preserve these exact terms where used: `Whole report`, `Immediate partial`, `Delayed partial`, `500 ms`, `50 ms`, `8 s`, `4 s`, `0 ms`, `150 / 300 / 500 / 1000 ms`, `TYPE ALL 12`, `TYPE CUED 4`, `HIGH 2500 Hz = TOP`, `MID 650 Hz = MIDDLE`, `LOW 250 Hz = BOTTOM`.

Style:
TaskBeacon scientific infographic style: clean vector-like raster image, organized spacing, gray screen boxes, restrained color accents, and a blank header-safe area.

Collapse equivalent conditions into representative rows and show variants as small parenthetical notes in the row label.

