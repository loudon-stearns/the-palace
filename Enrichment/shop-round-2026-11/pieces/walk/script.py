"""The film's spoken words, one list. A <bookmark mark='x'/> sits directly before the word that cues a change of picture.
Plain data only, so Kokoro's Python and the timeline's Python both import it. No page title is spoken: titles are shown,
so Kokoro is never asked to pronounce one."""
import re

VOICE = "af_heart"
SEED = 1129
SENTENCES = {
    "s1": "That was a walk through the palace. <bookmark mark='four'/>Four links, <bookmark mark='kind'/>and each kind of link has its own sound.",
    "s2": "The door is a quiet page. <bookmark mark='count'/>The map counts no use of it in ninety days.",
    "s4": "One of its links leads back, <bookmark mark='walked'/>to a page already walked, <bookmark mark='ends'/>so the walk ends.",
    "s3": "The first page and the last <bookmark mark='mirror'/>both mirror the same page. <bookmark mark='nolink'/>No link joins the two. <bookmark mark='reading'/>One reading: both change scale, to see what a thing is.",
    "s5": "Take out the walking, <bookmark mark='song'/>and the route is a song.",
}
BOOKMARK = re.compile(r"<bookmark\s*mark\s*=['\"](\w*)['\"]\s*/>")


def plain(text):
    return BOOKMARK.sub("", " ".join(text.split()))


def bookmark_offsets(text):
    """character offset in the plain text of the word each bookmark sits before"""
    text = " ".join(text.split()); out = {}; n = 0; pos = 0
    for m in BOOKMARK.finditer(text):
        n += len(text[pos:m.start()]); out[m.group(1)] = n; pos = m.end()
    return out
