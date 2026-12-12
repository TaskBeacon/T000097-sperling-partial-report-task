from array import array
from collections import Counter
from hashlib import sha256
from pathlib import Path
import wave

import yaml
from psyflow import BlockUnit, TaskSettings

from src.utils import generate_matrix, score_report


ROOT = Path(__file__).resolve().parents[1]


def load(name):
    return yaml.safe_load((ROOT / "config" / name).read_text(encoding="utf8"))


def block(settings, index=0):
    return BlockUnit("test", index, settings).generate_conditions(
        condition_labels=settings.conditions, weights=settings.resolve_condition_weights(), order="random"
    ).conditions


def test_paired_human_matrix_schedule(tmp_path):
    settings = TaskSettings.from_dict(load("config.yaml")["task"])
    settings.save_path = str(tmp_path)
    settings.add_subinfo({"subject_id": "123"})
    assert settings.overall_seed == 42395619
    assert settings.block_seed == [61650, 50497]
    sequence = []
    for index in range(2):
        labels = block(settings, index)
        assert Counter(labels) == {k: 2 * v for k, v in settings.condition_weights.items()}
        for label in labels:
            letters = generate_matrix(settings.overall_seed, len(sequence) + 1)["flat_string"]
            sequence.append(f"{label}:{letters}")
    assert sha256("|".join(sequence).encode()).hexdigest() == "4ed9a744fb94513740d57b002ec20a0c0b7b573b37c152de5e0a46607f0e2240"


def test_all_diagnostic_profiles_cover_every_delay_and_row():
    weights = load("config.yaml")["task"]["condition_weights"]
    for config in (ROOT / "config").glob("config_*.yaml"):
        assert Counter(block(TaskSettings.from_dict(load(config.name)["task"]))) == weights


def test_cue_files_frequency_duration_and_routing():
    cfg = load("config.yaml")
    for row, frequency in {"top": 2500, "middle": 650, "bottom": 250}.items():
        assert cfg["task"]["tone_frequencies_hz"][row] == frequency
        path = ROOT / cfg["stimuli"]["tone_" + row]["file"]
        with wave.open(str(path)) as wav:
            assert wav.getnchannels() == 1 and wav.getsampwidth() == 2
            assert wav.getnframes() / wav.getframerate() == cfg["timing"]["tone_duration"] == 0.5
            samples = array("h", wav.readframes(wav.getnframes()))
            assert 2 * sum(a <= 0 < b for a, b in zip(samples, samples[1:])) == frequency


def test_missing_and_extra_letters():
    matrix = generate_matrix(97097, 1)
    target = matrix["rows"]["bottom"]
    empty = score_report([], matrix, "bottom")
    assert empty["omission"] and empty["missing_count"] == 4
    short = score_report(target[:2], matrix, "bottom")
    assert short["estimated_letters_available"] == 6 and short["missing_count"] == 2
    overflow = score_report(target + ["x", "space", "x"], matrix, "bottom")
    assert overflow["extra_response_count"] == 2
    assert overflow["raw_response_string"] == "".join(target) + "XX"
    assert overflow["position_correct"] == 4 and overflow["report_complete"]
