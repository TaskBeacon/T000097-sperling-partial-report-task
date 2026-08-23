# Parameter Mapping

## Mapping Table

| Parameter ID | Config Path | Implemented Value | Source Paper ID | Evidence (quote/figure/table) | Decision Type | Notes |
|---|---|---|---|---|---|---|
| matrix_shape | `task.matrix_shape` | `[3, 4]` | `SPERLING1960` | Experiment 4 Part 2 and Figure 8 use 4/4/4, a twelve-character three-row array. | `direct` | Uppercase letters are sampled without replacement per trial. |
| matrix_duration | `timing.matrix_duration` | `0.05 s` | `SPERLING1960` | Experiment 2 tests 50-ms displays; the later 3-row procedure retains brief tachistoscopic presentation. | `direct` | Fixed across all report conditions. |
| cue_rows | condition labels | `top, middle, bottom` | `SPERLING1960` | Experiment 3 adds a third tone to select the middle row of 3/3/3 and 4/4/4 arrays. | `direct` | Row identity is carried only by pitch after matrix offset. |
| top_frequency | `task.tone_frequencies_hz.top` | `2500 Hz` | `SPERLING1960` | Experiment 3 procedure specifies the high-tone frequency. | `direct` | Equal output amplitude is used. |
| middle_frequency | `task.tone_frequencies_hz.middle` | `650 Hz` | `SPERLING1960` | Experiment 3 procedure specifies the middle-tone frequency. | `direct` | Equal output amplitude is used. |
| bottom_frequency | `task.tone_frequencies_hz.bottom` | `250 Hz` | `SPERLING1960` | Experiment 3 procedure specifies the low-tone frequency. | `direct` | Equal output amplitude is used. |
| tone_duration | `timing.tone_duration` | `0.5 s` | `SPERLING1960` | Experiment 3 reports an approximately half-second tone. | `direct` | WAV files use 10-ms onset/offset ramps. |
| cue_delays | condition labels | `0, 150, 300, 500, 1000 ms` | `SPERLING1960` | Experiment 4 procedure and Figures 7-9 sample these post-offset delays. | `direct` | The -100-ms precue condition is excluded because the task targets post-cue decay. |
| partial_report_length | `target_count` | `4` | `SPERLING1960` | Partial reports are limited to one row of four characters in 4/4/4 displays. | `direct` | Responses are scored by serial position. |
| available_estimate | reduced data | `12 × proportion correct` | `SPERLING1960` | Experiment 3 treatment multiplies partial-report accuracy by the number of equiprobable rows/items. | `direct` | Produces estimated letters available on the 12-item scale. |
| fixation_duration | `timing.fixation_duration` | `0.5 s` | `SPERLING1960` | Fixation is required, but the computer foreperiod is not fixed in the paper. | `inferred` | Modern fixed foreperiod for stable fixation. |
| report_windows | `timing.whole_report_duration`, `timing.partial_report_duration` | `8 s`, `4 s` | `SPERLING1960` | Reports were written without a computer deadline. | `adapted` | Windows allow roughly equal time per requested character. |
| iti_duration | `timing.iti_duration` | `0.5 s` | `SPERLING1960` | The tachistoscope intertrial interval is not numerically specified. | `inferred` | Separates trials without entering the memory interval. |
| condition_weights | `task.condition_weights` | whole `3`; every partial row-delay cell `1` | `SPERLING1960` | The original work compares whole report with partial report across row and delay. | `adapted` | Gives equal expected frequency to whole report and each of five delay levels. |

