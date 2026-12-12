from __future__ import annotations

from typing import Any

from psyflow import StimUnit, next_trial_id, set_trial_context

from .utils import decode_condition, generate_matrix, score_report


def run_trial(
    win,
    kb,
    settings,
    condition: str,
    *,
    stim_bank,
    trigger_runtime,
    block_id: str,
    block_idx: int,
    run_mode: str,
):
    trial_id = next_trial_id()
    condition_label = str(condition)
    spec = decode_condition(condition_label)
    matrix = generate_matrix(int(settings.overall_seed), trial_id)
    factors = {
        "report_type": spec["report_type"],
        "cue_delay_ms": spec["cue_delay_ms"],
        "cue_row": spec["cue_row"],
        "overall_seed": int(settings.overall_seed),
        "schedule_seed": settings.block_seed[block_idx],
        "cue_frequency_hz": settings.tone_frequencies_hz.get(spec["cue_row"]),
        "matrix_seed": matrix["seed"],
        "matrix_string": matrix["flat_string"],
        "block_idx": block_idx,
    }
    trial_data: dict[str, Any] = {
        "trial_id": trial_id, "condition": condition_label, "block_id": block_id,
        "subject_id": settings.subject_id, "run_mode": run_mode, **factors,
    }

    def make_unit(label: str) -> StimUnit:
        return StimUnit(label, win, kb, runtime=trigger_runtime)

    fixation = make_unit("fixation").add_stim(stim_bank.get("fixation"))
    set_trial_context(
        fixation,
        trial_id=trial_id,
        phase="fixation",
        deadline_s=float(settings.fixation_duration),
        valid_keys=[],
        block_id=block_id,
        condition_id=condition_label,
        task_factors={**factors, "stage": "fixation"},
        stim_id="fixation",
    )
    fixation.show(duration=float(settings.fixation_duration), onset_trigger=settings.triggers.get("fixation")).to_dict(trial_data)

    matrix_unit = make_unit("matrix").add_stim(
        stim_bank.get_and_format("matrix_top", row=" ".join(matrix["rows"]["top"])),
        stim_bank.get_and_format("matrix_middle", row=" ".join(matrix["rows"]["middle"])),
        stim_bank.get_and_format("matrix_bottom", row=" ".join(matrix["rows"]["bottom"])),
    )
    set_trial_context(
        matrix_unit,
        trial_id=trial_id,
        phase="matrix",
        deadline_s=float(settings.matrix_duration),
        valid_keys=[],
        block_id=block_id,
        condition_id=condition_label,
        task_factors={**factors, "stage": "matrix"},
        stim_id="letter_matrix_3x4",
    )
    matrix_trigger = settings.triggers.get("matrix_whole" if spec["report_type"] == "whole" else "matrix_partial")
    matrix_unit.show(duration=float(settings.matrix_duration), onset_trigger=matrix_trigger).to_dict(trial_data)

    cue_delay_s = float(spec["cue_delay_ms"] or 0) / 1000.0
    if cue_delay_s > 0:
        delay = make_unit("cue_delay").add_stim(stim_bank.get("blank"))
        set_trial_context(
            delay,
            trial_id=trial_id,
            phase="cue_delay",
            deadline_s=cue_delay_s,
            valid_keys=[],
            block_id=block_id,
            condition_id=condition_label,
            task_factors={**factors, "stage": "cue_delay"},
            stim_id="blank",
        )
        delay.show(duration=cue_delay_s, onset_trigger=settings.triggers.get(f"delay_{spec['cue_delay_ms']}" )).to_dict(trial_data)

    report_type = str(spec["report_type"])
    report_duration = float(settings.whole_report_duration if report_type == "whole" else settings.partial_report_duration)
    report_stimuli = [stim_bank.get("whole_report_prompt" if report_type == "whole" else "partial_report_prompt")]
    if report_type == "partial":
        report_stimuli.append(stim_bank.get(f"tone_{spec['cue_row']}"))
    report = make_unit("report").add_stim(*report_stimuli)
    set_trial_context(
        report,
        trial_id=trial_id,
        phase="report",
        deadline_s=report_duration,
        valid_keys=list(settings.key_list),
        block_id=block_id,
        condition_id=condition_label,
        task_factors={**factors, "stage": "report"},
        stim_id="whole_report_prompt" if report_type == "whole" else f"tone_{spec['cue_row']}",
    )
    onset_trigger = settings.triggers.get("whole_report" if report_type == "whole" else f"cue_{spec['cue_row']}")
    report.capture_response(
        keys=list(settings.key_list),
        duration=report_duration,
        onset_trigger=onset_trigger,
        response_trigger=settings.triggers.get("letter_response"),
        timeout_trigger=settings.triggers.get("report_timeout"),
        terminate_on_response=False,
        count_responses=True,
    ).to_dict(trial_data)

    score = score_report(report.get_state("responses", []), matrix, spec["cue_row"])
    trial_data.update(score)

    iti = make_unit("iti").add_stim(stim_bank.get("fixation"))
    set_trial_context(
        iti,
        trial_id=trial_id,
        phase="iti",
        deadline_s=float(settings.iti_duration),
        valid_keys=[],
        block_id=block_id,
        condition_id=condition_label,
        task_factors={**factors, "stage": "iti"},
        stim_id="fixation",
    )
    iti.show(duration=float(settings.iti_duration), onset_trigger=settings.triggers.get("iti")).to_dict(trial_data)
    return trial_data
