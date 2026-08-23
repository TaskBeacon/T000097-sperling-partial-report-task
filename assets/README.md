# Assets

The three row-cue tones are generated locally by `generate_tones.py` as mono
48-kHz, 16-bit PCM WAV files with 10-ms cosine ramps and equal peak amplitude:

- `tone_low_250hz_500ms.wav`: bottom-row cue
- `tone_middle_650hz_500ms.wav`: middle-row cue
- `tone_high_2500hz_500ms.wav`: top-row cue

Run `python assets/generate_tones.py` from the task root to reproduce them.
The frequencies and approximately 0.5-s duration follow Sperling (1960),
Experiment 3. Equal amplitude is a safety adaptation; the original high tone
was described as louder and uncomfortable.

