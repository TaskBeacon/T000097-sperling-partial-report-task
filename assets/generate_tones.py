from __future__ import annotations

import math
import struct
import wave
from pathlib import Path


SAMPLE_RATE = 48_000
DURATION_S = 0.5
RAMP_S = 0.010
AMPLITUDE = 0.20
TONES_HZ = {"low": 250, "middle": 650, "high": 2500}


def _envelope(index: int, total: int) -> float:
    ramp_samples = int(SAMPLE_RATE * RAMP_S)
    if index < ramp_samples:
        return 0.5 - 0.5 * math.cos(math.pi * index / ramp_samples)
    if index >= total - ramp_samples:
        remaining = total - 1 - index
        return 0.5 - 0.5 * math.cos(math.pi * remaining / ramp_samples)
    return 1.0


def write_tone(path: Path, frequency_hz: int) -> None:
    total = int(SAMPLE_RATE * DURATION_S)
    frames = bytearray()
    for index in range(total):
        value = AMPLITUDE * _envelope(index, total) * math.sin(2.0 * math.pi * frequency_hz * index / SAMPLE_RATE)
        frames.extend(struct.pack("<h", round(value * 32767)))
    with wave.open(str(path), "wb") as handle:
        handle.setnchannels(1)
        handle.setsampwidth(2)
        handle.setframerate(SAMPLE_RATE)
        handle.writeframes(frames)


def main() -> None:
    root = Path(__file__).resolve().parent
    for label, frequency in TONES_HZ.items():
        write_tone(root / f"tone_{label}_{frequency}hz_500ms.wav", frequency)


if __name__ == "__main__":
    main()

