from __future__ import annotations

from typing import Any, Iterable


ROWS = ("top", "middle", "bottom")
DELAYS_MS = (0, 150, 300, 500, 1000)
ALPHABET = tuple("ABCDEFGHIJKLMNOPQRSTUVWXYZ")


def decode_condition(label: str) -> dict[str, Any]:
    if label == "whole_report":
        return {"report_type": "whole", "cue_delay_ms": None, "cue_row": None, "target_count": 12}
    parts = label.split("_")
    if len(parts) != 3 or parts[0] != "partial":
        raise ValueError(f"Unsupported condition: {label}")
    delay_ms = int(parts[1])
    cue_row = parts[2]
    if delay_ms not in DELAYS_MS or cue_row not in ROWS:
        raise ValueError(f"Unsupported partial-report condition: {label}")
    return {"report_type": "partial", "cue_delay_ms": delay_ms, "cue_row": cue_row, "target_count": 4}


def fnv1a_32(text: str) -> int:
    value = 0x811C9DC5
    for byte in text.encode("utf-8"):
        value ^= byte
        value = (value * 0x01000193) & 0xFFFFFFFF
    return value


def _lcg(state: int) -> int:
    return (1664525 * state + 1013904223) & 0xFFFFFFFF


def generate_matrix(overall_seed: int, trial_id: Any) -> dict[str, Any]:
    state = fnv1a_32(f"{int(overall_seed)}:{trial_id}")
    pool = list(ALPHABET)
    for index in range(len(pool) - 1, 0, -1):
        state = _lcg(state)
        swap_index = state % (index + 1)
        pool[index], pool[swap_index] = pool[swap_index], pool[index]
    selected = pool[:12]
    rows = {
        "top": selected[0:4],
        "middle": selected[4:8],
        "bottom": selected[8:12],
    }
    return {
        "seed": fnv1a_32(f"{int(overall_seed)}:{trial_id}"),
        "rows": rows,
        "flat": selected,
        "flat_string": "".join(selected),
    }


def normalize_responses(responses: Iterable[Any]) -> list[str]:
    normalized: list[str] = []
    for response in responses:
        value = str(response).strip().upper()
        if len(value) == 1 and value in ALPHABET:
            normalized.append(value)
    return normalized


def score_report(responses: Iterable[Any], matrix: dict[str, Any], cue_row: str | None) -> dict[str, Any]:
    target = list(matrix["flat"] if cue_row is None else matrix["rows"][cue_row])
    raw = normalize_responses(responses)
    response = raw[: len(target)]
    correct = sum(observed == expected for observed, expected in zip(response, target))
    proportion = correct / len(target)
    return {
        "target_string": "".join(target),
        "response_string": "".join(response),
        "raw_response_string": "".join(raw),
        "extra_response_count": len(raw) - len(response),
        "missing_count": len(target) - len(response),
        "omission": not response,
        "response_count": len(response),
        "target_count": len(target),
        "position_correct": correct,
        "proportion_correct": proportion,
        "estimated_letters_available": proportion * 12.0,
        "report_complete": len(response) == len(target),
    }


def summarize_trials(rows: Iterable[dict[str, Any]]) -> dict[str, float]:
    material = [dict(row) for row in rows if row.get("report_type") in {"whole", "partial"}]
    whole = [float(row["position_correct"]) for row in material if row.get("report_type") == "whole"]
    immediate = [
        float(row["estimated_letters_available"])
        for row in material
        if row.get("report_type") == "partial" and int(row.get("cue_delay_ms", -1)) == 0
    ]
    return {
        "whole_span": sum(whole) / len(whole) if whole else 0.0,
        "immediate_available": sum(immediate) / len(immediate) if immediate else 0.0,
        "partial_advantage": (sum(immediate) / len(immediate) - sum(whole) / len(whole)) if immediate and whole else 0.0,
    }
