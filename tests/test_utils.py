from src.utils import decode_condition, generate_matrix, score_report, summarize_trials


def test_matrix_is_deterministic_and_non_repeating():
    first = generate_matrix(97097, 3)
    second = generate_matrix(97097, 3)
    assert first == second
    assert len(first["flat"]) == 12
    assert len(set(first["flat"])) == 12


def test_partial_report_scoring_and_available_estimate():
    matrix = generate_matrix(97097, 4)
    target = matrix["rows"]["middle"]
    score = score_report([target[0].lower(), target[1].lower(), "x", target[3].lower()], matrix, "middle")
    expected = 3 if target[2] != "X" else 4
    assert score["position_correct"] == expected
    assert score["estimated_letters_available"] == expected * 3.0


def test_condition_and_summary_contract():
    assert decode_condition("partial_300_bottom")["cue_delay_ms"] == 300
    summary = summarize_trials(
        [
            {"report_type": "whole", "position_correct": 4, "proportion_correct": 1 / 3},
            {"report_type": "partial", "cue_delay_ms": 0, "estimated_letters_available": 9},
        ]
    )
    assert summary == {"whole_span": 4.0, "immediate_available": 9.0, "partial_advantage": 5.0}

