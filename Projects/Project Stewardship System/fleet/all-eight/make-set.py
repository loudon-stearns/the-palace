#!/usr/bin/env python3
"""make-set.py — the eight installed VST path plugins in one Live Set, one click.

    All eight plugins.als   a Live 12 Set: one MIDI track per plugin, played in turn along
                            the arrangement with two bars of rest between, a locator at
                            each plugin's start so you can jump to one. Silent on open;
                            each plugin wakes one beat into its own stretch and sleeps at
                            its end, so only one sounds at a time.

Where each track comes from:
  - Shepard Tone and Blood Compressor: lifted whole from the Sets their stewards wrote
    (plugin/live/), with the rides they designed.
  - The other six: written here by the Shopkeeper's live-set.mjs from a short ride in
    rides/ (my first guess at each one's headline knobs, not its steward's). The two
    delays get the drum loop from Blood Compressor's ear check in front of them, by its
    own drums-into-plugin.mjs.

Then every track is renumbered into one Set: each pointee id (and every envelope that
points at it) gets a fresh id from the Set's counter, since Live refuses a repeated id;
its clips and lanes are moved to its stretch of the arrangement.

Each track's Info Text and each locator name the steward that made it, so a note can find
its way back: say what you hear while the Set plays, and route-notes.py sends each
stretch of what you said to that steward's folder (stretches.json is the map).

Run from anywhere:  python3 "Projects/Project Stewardship System/fleet/all-eight/make-set.py"
Torus Singer is left out: it is built but not installed, by its own order.
"""
import gzip
import json
import re
import shutil
import subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent
PALACE = HERE.parents[3]
P = PALACE / "Projects"
WRITER = PALACE / "Shop/Shopkeeper/probes/2026-10-20-ableton-session/live-set.mjs"
DRUMS_IN = P / "Blood Compressor/plugin/live/drums-into-plugin.mjs"
DRUM_LOOP = P / "Blood Compressor/plugin/live/drum-loop.wav"
OUT = HERE / "All eight plugins.als"
STRETCHES = HERE / "stretches.json"   # who plays when: route-notes.py reads it
TEMPO = 100
TMP = HERE / "_tmp"
BEGINNING = -63072000
BPB = 4
GAP_BARS = 2
DRUM_PITCH = 60

# In play order: instruments first, then the effects on the drum loop.
TRACKS = [
    dict(name="Shepard Tone", page="Shepard Tone Synthesizer", lift=P / "Shepard Tone Synthesizer/plugin/live/Shepard Tone play-through.als"),
    dict(name="Neural Granular", page="Neural Granular Synthesis", folder=P / "Neural Granular Synthesis/plugin", notes="held"),
    dict(name="Action Potential", page="Action Potential Oscillator", folder=P / "Action Potential Oscillator/plugin", notes="held"),
    dict(name="Belief Cloud", page="Bayesian Granular Synthesizer", folder=P / "Bayesian Granular Synthesizer/plugin", notes="belief"),
    dict(name="Crystal Synthesizer", page="Crystal Synthesizer", folder=P / "Crystal Synthesizer/plugin", notes="strikes"),
    dict(name="Blood Compressor", page="Blood Compressor", lift=P / "Blood Compressor/plugin/live/Blood Compressor ear check.als"),
    dict(name="Slime Mold Delay", page="Slime Mold Delay", folder=P / "Slime Mold Delay/plugin", drums=True),
    dict(name="Retrospective Delay", page="Retrospective Delay", folder=P / "Retrospective Delay/plugin", drums=True),
]

POINTEES = re.compile(r'<(AutomationTarget|[A-Za-z]*ModulationTarget|Pointee|ControllerTargets\.\d+) Id="(\d+)"')


def read(f):
    return gzip.decompress(Path(f).read_bytes()).decode("utf-8")


def element(xml, tag, start=0):
    """The whole <tag …>…</tag> from the first match at or after start, nesting-aware."""
    m = re.compile("<" + tag + r"(?=[\s/>])").search(xml, start)
    if not m:
        return None
    gt = xml.index(">", m.start())
    if xml[gt - 1] == "/":
        return m.start(), gt + 1
    depth, rx = 1, re.compile("<" + tag + r"(?=[\s/>])|</" + tag + ">")
    for n in rx.finditer(xml, gt + 1):
        if n.group().startswith("</"):
            depth -= 1
            if depth == 0:
                return m.start(), n.end()
        elif xml[xml.index(">", n.start()) - 1] != "/":
            depth += 1
    raise ValueError("unclosed " + tag)


# ── the notes the writer can't write (its clips hold one middle C) ──────────────
def note_events(kind, length):
    if kind == "strikes":   # Crystal is struck: a pentatonic strike every two beats
        scale = [60, 62, 64, 67, 69, 72, 69, 67]
        return [(b, 1.5, scale[(b // 2) % len(scale)], 100) for b in range(0, int(length), 2)]
    if kind == "belief":    # the evidence changes: four notes, each held two bars
        seq = [60, 64, 67, 62]
        return [(i * 8, 8, seq[i % 4], 90) for i in range(int(length) // 8)] or [(0, length, 60, 90)]
    return None


def keytracks(events):
    by = {}
    for i, (t, d, p, v) in enumerate(sorted(events)):
        by.setdefault(p, []).append(f'<MidiNoteEvent Time="{t:g}" Duration="{d:g}" Velocity="{v}" OffVelocity="64" NoteId="{i + 1}" />')
    body = "\n".join(f'<KeyTrack Id="{k}">\n<Notes>\n' + "\n".join(ev) + f'\n</Notes>\n<MidiKey Value="{p}" />\n</KeyTrack>'
                     for k, (p, ev) in enumerate(sorted(by.items())))
    return "<KeyTracks>\n" + body + "\n</KeyTracks>", len(events) + 1


def repitch_clips(track, kind):
    """Belief Cloud's last section and every Crystal clip get their phrase."""
    def fix(m):
        clip = m.group(0)
        name = re.search(r'<Name Value="([^"]*)" />', clip).group(1)
        if kind == "belief" and " 3 " not in name:
            return clip
        length = float(re.search(r'<LoopEnd Value="([^"]+)" />', clip).group(1))
        kt, nxt = keytracks(note_events(kind, length))
        clip = re.sub(r"<KeyTracks>[\s\S]*?</KeyTracks>|<KeyTracks />", kt, clip, count=1)
        return re.sub(r"<NoteIdGenerator>[\s\S]*?</NoteIdGenerator>", f"<NoteIdGenerator>\n<NextId Value=\"{nxt}\" />\n</NoteIdGenerator>", clip, count=1)
    return re.sub(r'<MidiClip Id="\d+" Time="[^"]+">[\s\S]*?</MidiClip>', fix, track)


# ── one Set per plugin, written by the Shop's writer ─────────────────────────────
def write_one(t):
    if "lift" in t:
        return t["lift"]
    ride = HERE / "rides" / (t["name"] + ".json")
    out = TMP / (t["name"] + ".als")
    subprocess.run(["node", str(WRITER), "plugin", str(t["folder"]), "--recipe", str(ride), "--out", str(out), "--force"], check=True)
    if t.get("drums"):
        # the loop sits beside the final Set, so the Sampler's paths (relative and absolute) hold
        loop = HERE / "drum-loop.wav"
        if not loop.exists():
            shutil.copy(DRUM_LOOP, loop)
        sfz = HERE / "_drum-loop.sfz"
        sfz.write_text(f"<region> sample=drum-loop.wav key={DRUM_PITCH} pitch_keycenter={DRUM_PITCH} amp_veltrack=0 ampeg_release=0.005\n")
        samp = HERE / "_drums.als"
        subprocess.run(["node", str(WRITER), "library", str(sfz), "--out", str(samp), "--tempo", "100", "--force"], check=True)
        subprocess.run(["node", str(DRUMS_IN), str(out), str(samp), str(BPB), str(DRUM_PITCH)], check=True)
        samp.unlink()
        sfz.unlink()
    return out


# ── the merge ───────────────────────────────────────────────────────────────────
def track_of(xml):
    tr = element(xml, "Tracks")
    s, e = element(xml, "MidiTrack", tr[0])
    return xml[s:e]


def length_beats(track):
    ends = [float(x) for x in re.findall(r'<CurrentEnd Value="([^"]+)" />', track)]
    return max(ends)


def shift(track, offset):
    """Move the track's arrangement clips and its automation lanes `offset` beats on."""
    def clip(m):
        c = m.group(0)
        c = re.sub(r'^(<MidiClip Id="\d+" Time=")([^"]+)"', lambda k: f'{k.group(1)}{float(k.group(2)) + offset:g}"', c)
        c = re.sub(r'<CurrentStart Value="([^"]+)" />', lambda k: f'<CurrentStart Value="{float(k.group(1)) + offset:g}" />', c, count=1)
        return re.sub(r'<CurrentEnd Value="([^"]+)" />', lambda k: f'<CurrentEnd Value="{float(k.group(1)) + offset:g}" />', c, count=1)
    track = re.sub(r'<MidiClip Id="\d+" Time="[^"]+">[\s\S]*?</MidiClip>', clip, track)
    s, e = element(track, "AutomationEnvelopes")
    lanes = re.sub(r'(<(?:Float|Bool)Event Id="\d+" Time=")([^"]+)"',
                   lambda k: k.group(1) + (k.group(2) if float(k.group(2)) <= BEGINNING else f"{float(k.group(2)) + offset:g}") + '"',
                   track[s:e])
    return track[:s] + lanes + track[e:]


def renumber(track, counter):
    """Fresh pointee ids from the Set's counter; every envelope follows its target."""
    mapping = {}
    def new(m):
        mapping[m.group(2)] = str(counter[0])
        counter[0] += 1
        return f'<{m.group(1)} Id="{mapping[m.group(2)]}"'
    track = POINTEES.sub(new, track)
    def point(m):
        if m.group(1) not in mapping:
            raise ValueError("an envelope points outside its track: " + m.group(1))
        return f'<PointeeId Value="{mapping[m.group(1)]}" />'
    return re.sub(r'<PointeeId Value="(\d+)" />', point, track)


def info_text(t):
    """What Live's Info View shows on hovering the track or its locator: who to tell."""
    return (f"{t['name']} was made by the {t['page']} steward. To tell it what you hear: say it out loud "
            f"while this plays (record from the top), then run route-notes.py; or answer on its scroll, "
            f"STIGMERGY ?scroll={t['page']}").replace("&", "and").replace('"', "'")


def main():
    TMP.mkdir(exist_ok=True)
    base = None
    counter = None
    tracks, locators, stretches, offset = [], [], [], 0.0
    for i, t in enumerate(TRACKS):
        xml = read(write_one(t))
        if base is None:
            base = xml
            counter = [int(re.search(r'<NextPointeeId Value="(\d+)" />', xml).group(1))]
        tr = track_of(xml)
        if t.get("notes") in ("strikes", "belief"):
            tr = repitch_clips(tr, t["notes"])
        tr = renumber(tr, counter)
        tr = re.sub(r'^<MidiTrack Id="\d+"', f'<MidiTrack Id="{20 + i}"', tr)
        tr = re.sub(r'(<UserName Value="[^"]*" />\s*)<Annotation Value="[^"]*" />',
                    lambda m: m.group(1) + f'<Annotation Value="{info_text(t)}" />', tr, count=1)
        length = length_beats(tr)
        sections = re.findall(r'<MidiClip Id="\d+" Time="[^"]+">[\s\S]*?<Name Value="([^"]*)" />', tr)
        stretches.append(dict(plugin=t["name"], steward=t["page"], start_beat=offset, end_beat=offset + length,
                              start_s=round(offset * 60 / TEMPO, 2), end_s=round((offset + length) * 60 / TEMPO, 2),
                              bar=int(offset / BPB + 1), sections=sections))
        tracks.append(shift(tr, offset))
        locators.append(f'<Locator Id="{i}">\n<LomId Value="0" />\n<Time Value="{offset:g}" />\n<Name Value="{i + 1} {t["name"]} - {t["page"]}" />\n'
                        f'<Annotation Value="{info_text(t)}" />\n<IsSongStart Value="false" />\n</Locator>')
        print(f"  bar {offset / BPB + 1:5.0f}  {t['name']}  ({length / BPB:g} bars)")
        offset += length + GAP_BARS * BPB
    s, e = element(base, "Tracks")
    base = base[:s] + "<Tracks>\n" + "\n".join(tracks) + "\n</Tracks>" + base[e:]
    base = re.sub(r"<Locators>\s*<Locators />\s*</Locators>",
                  "<Locators>\n<Locators>\n" + "\n".join(locators) + "\n</Locators>\n</Locators>", base, count=1)
    base = re.sub(r'<NextPointeeId Value="\d+" />', f'<NextPointeeId Value="{counter[0]}" />', base)
    OUT.write_bytes(gzip.compress(base.encode("utf-8")))
    shutil.rmtree(TMP)
    STRETCHES.write_text(json.dumps(dict(set=OUT.name, tempo=TEMPO, beats_per_bar=BPB, stretches=stretches), indent=1) + "\n")
    print(f"wrote {OUT.relative_to(PALACE)}: {len(tracks)} tracks, {offset / BPB:g} bars at 100 bpm")
    subprocess.run(["node", str(WRITER), "check", str(OUT)], check=False)


if __name__ == "__main__":
    main()
