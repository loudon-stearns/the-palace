"""The narration, one list, read by every route. A <bookmark mark='x'/> sits directly before the word that cues a drawing.
Plain data only, so the Kokoro Python and the Manim Python can both import it."""
import re

VOICE = "af_heart"
SENTENCES = [
    "That was a bell. <bookmark mark='grid'/>Its tones sit at uneven steps. They do not line up.",
    "Now cut out one tiny <bookmark mark='slice'/>slice, and <bookmark mark='again'/>play it over and over.",
    "The bell is gone. <bookmark mark='snap'/>Every tone got pulled onto the grid. "
    "<bookmark mark='why'/>A loop repeats exactly, and anything that repeats exactly can only hold whole multiples of one pitch.",
    "A wavetable is a loop. <bookmark mark='cannot'/>So it cannot hold a bell. "
    "<bookmark mark='bend'/>To get one back, you have to bend the loop while it plays.",
]
BOOKMARK = re.compile(r"<bookmark\s*mark\s*=['\"](\w*)['\"]\s*/>")


def plain(text):
    return BOOKMARK.sub("", " ".join(text.split()))


def bookmark_offsets(text):
    """{mark: character offset in plain(text)}: the same count manim-voiceover's tracker makes."""
    text = " ".join(text.split()); out = {}; n = 0; pos = 0
    for m in BOOKMARK.finditer(text):
        n += len(text[pos:m.start()]); out[m.group(1)] = n; pos = m.end()
    return out
