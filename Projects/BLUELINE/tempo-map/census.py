"""Census of the Live Sets on this Mac: does Live write the clock the way tempo_map.py reads it?

The reader's meter encoding, (num - 1) + 99 * log2(den), was confirmed for 4/4 only, from Live's blank.
But Live also spells a meter out in plain numbers, on every clip: RemoteableTimeSignature > Numerator,
Denominator. A clip takes the song's meter when it is made. So in a Set that Live itself wrote, a Main
track meter that is not 4/4 should match the plain meter on clips made in it. This counts how often the
reader's decode agrees with Live's own spelling, and counts the tempo ramps Live has written.

Reads only Sets already on the disk (skips cloud placeholders, so nothing downloads) and Backup folders.
Prints counts and meters only: no Set names, no paths, so the output is safe to keep in the public repo.

    python3 census.py [--json out.json]
"""
import collections, gzip, json, os, re, subprocess, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tempo_map import decode_meter

SF_DATALESS = 0x40000000
PALACE = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))


def sets_on_disk():
    out = subprocess.run(["mdfind", "-name", ".als"], capture_output=True, text=True).stdout.split("\n")
    for p in out:
        if not p.endswith(".als") or "/Backup/" in p or p.startswith(PALACE):
            continue
        try:
            st = os.stat(p)
        except OSError:
            continue
        if st.st_flags & SF_DATALESS or st.st_size == 0:
            continue
        yield p


def read(p):
    with open(p, "rb") as f:
        raw = f.read()
    return gzip.decompress(raw).decode("utf-8", "replace") if raw[:2] == b"\x1f\x8b" else None


def main_track(xml):
    m = re.search(r"<(MainTrack|MasterTrack)\b.*?</\1>", xml, re.S)
    return m.group(0) if m else ""


def lane(xml, main, tag, ev):
    t = re.search(rf"<{tag}>.*?<AutomationTarget Id=\"(\d+)\"", main, re.S)
    if not t:
        return []
    for env in re.finditer(r"<AutomationEnvelope\b.*?</AutomationEnvelope>", xml, re.S):
        if re.search(rf"<PointeeId Value=\"{t.group(1)}\"", env.group(0)):
            return [(float(a), float(b)) for a, b in
                    re.findall(rf"<{ev}\b[^>]*Time=\"([-\d.eE]+)\"[^>]*Value=\"([-\d.eE]+)\"", env.group(0))]
    return []


def manual(main, tag):
    m = re.search(rf"<{tag}>.*?<Manual Value=\"([-\d.eE]+)\"", main, re.S)
    return float(m.group(1)) if m else None


def clip_meters(xml):
    return collections.Counter(
        (int(n), int(d)) for n, d in re.findall(
            r"<RemoteableTimeSignature\b[^>]*>\s*<Numerator Value=\"(\d+)\"\s*/>\s*<Denominator Value=\"(\d+)\"", xml))


def census():
    c = collections.Counter()
    meters_seen = collections.Counter()
    disagree = collections.Counter()
    matched = collections.Counter()
    ramps = []
    for p in sets_on_disk():
        try:
            xml = read(p)
        except Exception:
            c["unreadable"] += 1
            continue
        if not xml:
            c["not gzip"] += 1
            continue
        c["sets read"] += 1
        main = main_track(xml)
        v = lane(xml, main, "TimeSignature", "EnumEvent")
        song = [decode_meter(x) for _, x in v] or ([decode_meter(manual(main, "TimeSignature"))]
                                                   if manual(main, "TimeSignature") is not None else [])
        clips = clip_meters(xml)
        if len(v) > 1:
            c["sets with a meter change"] += 1
        for s in set(song):
            meters_seen[s] += 1
        odd = [s for s in set(song) if s != (4, 4)]
        if odd:
            c["sets in a meter other than 4/4"] += 1
            if not clips:
                c["  ... with no clips to check against"] += 1
            for s in odd:
                if clips.get(s):
                    c["  ... meters (set × meter) matched by a clip"] += 1
                    matched[s] += 1
                elif clips:
                    c["  ... meters (set × meter) on no clip"] += 1
                    disagree[(s, tuple(sorted(clips)))] += 1
        t = lane(xml, main, "Tempo", "FloatEvent")
        t = [(b, x) for b, x in t if b > -1e6]
        if len(t) > 1:
            c["sets with tempo automation in the song"] += 1
            for (b0, v0), (b1, v1) in zip(t, t[1:]):
                if b1 > b0 and abs(v1 - v0) > 1e-6:
                    ramps.append(round(abs(v1 - v0) / (b1 - b0), 4))
                elif b1 == b0 and v1 != v0:
                    c["tempo jumps"] += 1
    c["tempo ramps"] = len(ramps)
    return c, meters_seen, disagree, ramps, matched


if __name__ == "__main__":
    c, meters, disagree, ramps, matched = census()
    for k in ["sets read", "unreadable", "not gzip", "sets with a meter change", "sets in a meter other than 4/4",
              "  ... meters (set × meter) matched by a clip", "  ... meters (set × meter) on no clip",
              "  ... with no clips to check against", "sets with tempo automation in the song",
              "tempo jumps", "tempo ramps"]:
        print(f"{k:52} {c.get(k, 0)}")
    print("meters on Main tracks:", ", ".join(f"{n}/{d} ×{k}" for (n, d), k in meters.most_common()))
    print("matched by a clip:", ", ".join(f"{n}/{d} ×{k}" for (n, d), k in matched.most_common()))
    for (s, cl), k in disagree.most_common(8):
        print(f"  unmatched {s[0]}/{s[1]} (clips in {', '.join(f'{n}/{d}' for n, d in cl)}) ×{k}")
    if "--json" in sys.argv:
        json.dump({"counts": dict(c), "meters": {f"{n}/{d}": k for (n, d), k in meters.items()},
                   "matched_by_clip": {f"{n}/{d}": k for (n, d), k in matched.items()},
                   "unmatched": [[f"{s[0]}/{s[1]}", [f"{n}/{d}" for n, d in cl], k] for (s, cl), k in disagree.items()],
                   "ramp_slopes_bpm_per_beat": sorted(ramps)},
                  open(sys.argv[sys.argv.index("--json") + 1], "w"), indent=1)
