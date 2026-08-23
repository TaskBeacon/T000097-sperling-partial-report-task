from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from psyflow.sim.contracts import Action, Feedback, Observation, SessionInfo


@dataclass
class TaskSamplerResponder:
    continue_key: str = "space"
    accuracy: float = 0.85
    rt_s: float = 0.02

    def __post_init__(self) -> None:
        self._rng: Any = None

    def start_session(self, session: SessionInfo, rng: Any) -> None:
        self._rng = rng

    def on_feedback(self, fb: Feedback) -> None:
        return None

    def end_session(self) -> None:
        self._rng = None

    def act(self, obs: Observation) -> Action:
        keys = [str(key) for key in list(obs.valid_keys or [])]
        if not keys:
            return Action(key=None, rt_s=None, meta={"source": "sperling_sampler", "reason": "no_valid_keys"})
        phase = str(getattr(obs, "phase", "") or "")
        if phase in {"instruction", "block_break", "good_bye"}:
            key = self.continue_key if self.continue_key in keys else keys[0]
            return Action(key=key, rt_s=float(self.rt_s), meta={"source": "sperling_sampler"})
        factors = dict(getattr(obs, "task_factors", {}) or {})
        matrix = str(factors.get("matrix_string", ""))
        row = factors.get("cue_row")
        if row in {"top", "middle", "bottom"} and len(matrix) >= 12:
            start = {"top": 0, "middle": 4, "bottom": 8}[str(row)]
            target = matrix[start : start + 4]
        else:
            target = matrix
        preferred = target[:1].lower()
        if preferred in keys and self._rng is not None and float(self._rng.random()) <= float(self.accuracy):
            key = preferred
        else:
            key = keys[int(self._rng.integers(0, len(keys)))] if self._rng is not None else keys[0]
        return Action(key=key, rt_s=float(self.rt_s), meta={"source": "sperling_sampler"})

