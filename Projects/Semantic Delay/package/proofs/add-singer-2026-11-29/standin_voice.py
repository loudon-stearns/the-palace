"""A stand-in for Loudon's voice, made through the Shop's Kokoro: ten seconds of
a man speaking, so add_singer.py can be proven end to end before he records.
Run with ~/.venvs/kokoro/bin/python. Writes standin-am_michael.wav (24 kHz mono)."""
import numpy as np, soundfile as sf
from pathlib import Path
from kokoro import KPipeline
TEXT = ("Delay as transformation, not repetition. The echo comes back in another voice, "
        "seconds later, and the words are still mine. A beat-up tape machine, haunted by "
        "trickster spirits collected on their travels around the world.")
pipe = KPipeline(lang_code="a")
chunks = []
for _, _, audio in pipe(TEXT, voice="am_michael", speed=1.0):
    chunks.append(np.asarray(audio, dtype=np.float32)); chunks.append(np.zeros(6000, np.float32))
y = np.concatenate(chunks)
y = 0.5 * y / max(1e-6, np.abs(y).max())
out = Path(__file__).resolve().parent / "standin-am_michael.wav"
sf.write(out, y, 24000, subtype="PCM_16"); print(out, round(len(y)/24000, 1), "s")
