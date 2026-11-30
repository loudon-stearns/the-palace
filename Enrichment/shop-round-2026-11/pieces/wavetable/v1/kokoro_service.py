"""
A Kokoro speech service for manim-voiceover 0.4.0, written 2026-11-17 for the Shop (none shipped with the library).

Kokoro lives in its own venv (Python 3.12, torch); Manim lives in another (pipx, Python 3.13). So this service does not
import Kokoro: it runs narrate.py under the Kokoro Python once per sentence and reads back a WAV and a word-timing JSON.
It hands manim-voiceover Kokoro's own word starts as `word_boundaries`, so bookmarks work with no Whisper pass.
narrate.py also levels each sentence to -16 LUFS and brings it to 48 kHz with ffmpeg, so pydub inside Manim never
resamples and the join never needs a dynamic loudnorm over the tones.
(A first try asked ffmpeg for resampler=soxr: this Homebrew build has no libsoxr and the filter fails with -22.)
"""
import json, os, subprocess, time
from pathlib import Path

from manim import logger
from manim_voiceover.helper import remove_bookmarks
from manim_voiceover.services.base import SpeechService, initialize_speech_service
from manim_voiceover.tracker import AUDIO_OFFSET_RESOLUTION

HERE = Path(__file__).parent
KOKORO_PY = os.environ.get("KOKORO_PY", str(Path.home() / ".venvs/kokoro/bin/python"))


class KokoroService(SpeechService):
    def __init__(self, voice="af_heart", **kwargs):
        initialize_speech_service(self, kwargs)
        self.voice = voice
        self.log = []          # one entry per sentence: seconds spent, cached or not

    def generate_from_text(self, text, cache_dir=None, path=None, **kwargs):
        cache_dir = self.cache_dir if cache_dir is None else cache_dir
        spoken = remove_bookmarks(text)
        input_data = {"input_text": spoken, "service": "kokoro", "config": {"voice": self.voice, "rate": 48000, "lufs": -16}}
        cached = self.get_cached_result(input_data, cache_dir)
        if cached is not None:
            self.log.append({"text": spoken, "cached": True, "sec": 0.0})
            return cached
        base = self.get_audio_basename(input_data)
        timing, final = (Path(cache_dir) / f"{base}{s}" for s in (".kokoro.json", ".wav"))
        t = time.time()
        subprocess.run([KOKORO_PY, str(HERE / "narrate.py"), "one", spoken, str(final), str(timing), self.voice],
                       check=True, capture_output=True)
        sec = round(time.time() - t, 2)
        rec = json.loads(timing.read_text())
        self.log.append({"text": spoken, "cached": False, "sec": sec})
        logger.info(f"Kokoro: {rec['audio_sec']} s of speech in {sec} s")
        boundaries = [{"audio_offset": int(w["start"] * AUDIO_OFFSET_RESOLUTION), "text_offset": int(w["char"]),
                       "word_length": len(w["w"]), "text": w["w"], "boundary_type": "Word"} for w in rec["words"]]
        return {"input_text": text, "input_data": input_data, "original_audio": final.name, "word_boundaries": boundaries}
