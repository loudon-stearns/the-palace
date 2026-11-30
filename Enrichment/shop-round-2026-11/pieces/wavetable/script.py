"""The narration of the second film, one list. A <bookmark mark='x'/> sits directly before the word that cues a drawing.
Plain data only, so the Kokoro Python and the Manim Python can both import it."""
import re

VOICE = "af_heart"
SENTENCES = [
    "That was a bell. <bookmark mark='grid'/>Four of its six tones sit between the lines.",
    "Now cut out one tiny <bookmark mark='slice'/>slice, and loop it.",
    "Two things changed. <bookmark mark='freeze'/>A loop cannot die away. <bookmark mark='jump'/>And those four tones jumped onto the lines.",
    "So change one thing only. <bookmark mark='same'/>Same strike, same dying away. Only the four tones moved.",
    "That is what a wavetable does to a bell. <bookmark mark='back'/>One way back: let a second oscillator push the loop while it plays.",
]
BOOKMARK = re.compile(r"<bookmark\s*mark\s*=['\"](\w*)['\"]\s*/>")


def plain(text):
    return BOOKMARK.sub("", " ".join(text.split()))


def bookmark_offsets(text):
    text = " ".join(text.split()); out = {}; n = 0; pos = 0
    for m in BOOKMARK.finditer(text):
        n += len(text[pos:m.start()]); out[m.group(1)] = n; pos = m.end()
    return out
