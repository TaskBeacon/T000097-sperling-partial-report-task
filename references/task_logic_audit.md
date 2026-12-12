# Task Logic Audit

## 1. Paradigm Intent

- Task: Sperling Partial Report Task.
- Primary construct: high-capacity, rapidly decaying visual sensory memory (iconic memory).
- Manipulated factors: report procedure (whole versus partial), post-display auditory cue delay (0, 150, 300, 500, or 1000 ms), and cued row (top, middle, or bottom).
- Dependent measures: position-correct characters, proportion correct, estimated letters available (`12 × partial-report proportion correct`), whole-report span, cue-delay decay, and partial-report advantage.
- Key citation: Sperling (1960), Experiments 1, 3, and 4, especially pp. 5-12 and Figures 3, 7, and 8.

## 2. Block/Trial Workflow

### Block Structure

- Total blocks: 2 scored blocks.
- Trials per block: 36; 72 scored trials total.
- Randomization/counterbalancing: label-level conditions are randomized within each block. The single whole-report label has weight 3; each of the 15 partial-report delay-by-row labels has weight 1. This yields equal expected representation of whole report and each of the five partial-report delay levels, while balancing the three row cues within every delay level.
- Condition weight policy:
  - `task.condition_weights` is defined in every config.
  - Runtime resolution is delegated to `TaskSettings.resolve_condition_weights()`.
- Condition generation method:
  - Built-in `BlockUnit.generate_conditions(...)` produces all report-procedure, delay, and row factors as condition labels.
  - No custom condition generator is used.
- Runtime-generated trial values:
  - A 3 × 4 matrix of 12 non-repeating uppercase letters is realized from a deterministic seed derived from `task.overall_seed` and the PsyFlow-owned `trial_id`.
  - Matrix content is a nuisance stimulus variable, not a manipulated experimental factor. The seed and full matrix are saved for replay.

### Trial State Machine

1. Fixation
   - Onset trigger: `fixation`.
   - Stimuli shown: central `+`.
   - Valid keys: none.
   - Timeout behavior: advances after 500 ms.
   - Next state: matrix.
2. Matrix
   - Onset trigger: `matrix_whole` or `matrix_partial`.
   - Stimuli shown: three centered rows of four uppercase letters.
   - Valid keys: none.
   - Timeout behavior: matrix disappears after 50 ms.
   - Next state: cue delay for delayed partial-report trials; otherwise report.
3. Cue delay (partial report only)
   - Onset trigger: delay-specific trigger.
   - Stimuli shown: blank black field.
   - Valid keys: none.
   - Timeout behavior: advances after 150, 300, 500, or 1000 ms; omitted for the 0-ms condition.
   - Next state: report.
4. Report
   - Onset trigger: `whole_report`, `cue_top`, `cue_middle`, or `cue_bottom`.
   - Stimuli shown/heard: whole-report prompt without a tone, or partial-report prompt accompanied by the row-cue tone (2500 Hz top, 650 Hz middle, 250 Hz bottom; 500-ms tone).
   - Valid keys: A-Z.
   - Timeout behavior: all letter keys during 8 s (whole) or 4 s (partial) are retained; the trial advances at the deadline.
   - Next state: ITI.
5. ITI
   - Onset trigger: `iti`.
   - Stimuli shown: central `+`.
   - Valid keys: none.
   - Timeout behavior: advances after 500 ms.
   - Next state: next trial or block transition.

## 3. Condition Semantics

- `whole_report`: after the matrix disappears, report all 12 characters in row-major order; no auditory cue.
- `partial_0_{top|middle|bottom}`: the tone begins at matrix offset and selects one row for a four-character report.
- `partial_150_{top|middle|bottom}`: the row cue begins 150 ms after matrix offset.
- `partial_300_{top|middle|bottom}`: the row cue begins 300 ms after matrix offset.
- `partial_500_{top|middle|bottom}`: the row cue begins 500 ms after matrix offset.
- `partial_1000_{top|middle|bottom}`: the row cue begins 1000 ms after matrix offset.
- Concrete realization: all conditions use a newly generated 3 × 4 uppercase-letter matrix; partial-report row is conveyed only by pitch, not by a visual row label that could substitute for the auditory manipulation.
- Outcome rules: response strings are truncated to the required report length, compared position by position with the target, and converted to proportion correct and estimated letters available.
- Participant-facing text source: static instructions and prompts are defined in `config/*.yaml`; matrix rows are inserted through config templates.
- Auditability: condition decoding and deterministic matrix generation are pure helpers in `src/utils.py`; all realized factors are stored in reduced data.
- Localization strategy: wording and font are config-only; code uses stimulus IDs and formatted fields.

## 4. Response and Scoring Rules

- Response mapping: physical A-Z keyboard keys map directly to uppercase report characters.
- Response key source: `task.key_list` in config.
- Missing-response policy: absent positions are incorrect; no guessing is injected by software.
- Correctness logic: exact position-by-position comparison, matching Sperling's partial-report treatment of letters in the correct position.
- Whole-report score: number correct out of 12 and proportion correct.
- Partial-report score: number correct out of 4, proportion correct, and `estimated_letters_available = proportion_correct × 12`.
- Reward/penalty updates: none; trial-by-trial correctness feedback is omitted to avoid altering memory strategy.
- Breaks show whole-report span and immediate availability. The final summary also shows their difference. Delay-specific estimates are available for analysis from the trial rows.
- The three diagnostic profiles run 18 trials each. Their responders provide only a single key per response window. These results check the pipeline and do not measure human capacity.
- The row stores the raw accepted letters, the scored prefix, extra and missing counts, and the omission flag. An empty report has zero correct positions.

## 5. Stimulus Layout Plan

- Screen name: matrix.
- Stimulus IDs shown together: `matrix_top`, `matrix_middle`, `matrix_bottom`.
- Layout anchors: `[0, 2.2]`, `[0, 0]`, and `[0, -2.2]` degrees.
- Size/spacing: monospaced uppercase text at 1.25-degree height with explicit spaces between letters; rows share the same centered anchor and fixed vertical separation.
- Readability/overlap checks: QA screenshots must show all 12 letters fully visible, with no row overlap and no screen-edge clipping at 1280 × 800.
- Rationale: the compact centered 3 × 4 array follows the paper's 3/3/3 and 4/4/4 layouts while maintaining equal row salience.
- Screen name: report.
- Stimulus IDs shown together: `whole_report_prompt` or `partial_report_prompt` plus one auditory cue for partial report.
- Layout anchors: visual prompt centered at `[0, 0]`; auditory stimulus has no visual extent.
- Size/spacing: prompt height 0.70 degrees, wrap width 24 degrees.
- Readability/overlap checks: prompt is one short Chinese sentence; no row-name visual cue is shown on partial-report trials.

## 6. Trigger Plan

| Phase/state | Trigger | Semantics |
|---|---:|---|
| Experiment start | 1 | session begins |
| Instruction | 5 | instructions displayed |
| Block start/end | 10 / 90 | block boundary |
| Fixation | 20 | prestimulus fixation |
| Matrix whole/partial | 30 / 31 | 50-ms matrix onset by report procedure |
| Delay 150/300/500/1000 | 41/42/43/44 | blank retention interval onset |
| Whole report | 50 | whole-report response window |
| Cue top/middle/bottom | 51/52/53 | auditory row cue and partial-report window |
| Letter response | 60 | any valid letter key |
| Report timeout | 61 | report deadline reached |
| ITI | 70 | intertrial fixation |
| Experiment end | 99 | session ends |

## 7. Architecture Decisions (Auditability)

- `main.py` runtime flow style: one explicit mode-aware setup and block loop using PsyFlow-native scheduling.
- `utils.py` used: yes.
- Exact purpose: condition decoding, deterministic non-repeating matrix generation, response scoring, and summary aggregation.
- Custom controller used: no; there is no adaptive policy.
- Legacy/backward-compatibility fallback logic required: no.
- Hardware/audio boundary: tones are generated once as 48-kHz WAV assets by `assets/generate_tones.py`; playback is delegated to `StimBank`/`StimUnit`.

## 8. Inference Log

- Decision: combine whole report and five partial-report delays in a two-block single-session task.
  - Why inference was required: Sperling distributed the comparisons across experiments/sessions.
  - Citation-supported rationale: Figures 3 and 9 directly compare immediate-memory and delayed partial-report estimates on the same scoring scale.
- Decision: randomize condition labels within blocks with equal expected counts per report/delay level.
  - Why inference was required: the original delay series were presented in fixed ascending/descending runs to study strategy development.
  - Citation-supported rationale: Sperling explicitly discusses order/strategy effects; balanced randomization is an adapted modern design that estimates the same delay function while reducing predictable row/delay preparation.
- Decision: use equal-RMS cue tones.
  - Why inference was required: the paper reports that the high tone was adjusted louder and was uncomfortable.
  - Citation-supported rationale: pitch, not discomfort, carries row identity; equal-RMS output preserves the manipulation safely.
- Decision: use 500-ms fixation and 500-ms ITI.
  - Why inference was required: these computer timing values are not fixed in the 1960 tachistoscope procedure.
  - Citation-supported rationale: they provide stable fixation and trial separation without changing the 50-ms matrix or post-cue delay manipulation.

