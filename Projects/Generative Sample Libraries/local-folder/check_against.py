"""Grade a blind folder mapping against the library maker's own SFZ.

    .venvs/gsl-probe/bin/python check_against.py runs/flute/mapping.json "<maker's .sfz>"

The maker's mapping is the answer key: a sample's true pitch is
pitch_keycenter − tune/100. For each file it reports whether the blind
mapping found the same key, how many cents apart the two pitches are, and,
where one note has several files, whether loudness ranked them into the same
velocity order the maker chose.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path


def parse_maker_sfz(path: Path) -> dict[str, dict]:
    text = "\n".join(l.split("//")[0] for l in path.read_text(errors="replace").splitlines())
    out, scope, cur = {}, {}, None
    default_path = ""
    # tokens: headers <x> and opcodes k=v (v may contain spaces up to next opcode)
    import re
    for header, body in re.findall(r"<(\w+)>([^<]*)", text):
        ops = dict(re.findall(r"(\w+)=(.*?)(?=\s+\w+=|\s*$)", body.strip(), re.S))
        ops = {k: v.strip() for k, v in ops.items()}
        if header == "control":
            default_path = ops.get("default_path", default_path)
        elif header in ("global", "master", "group"):
            if header == "global":
                scope = {}
            scope = {**scope, **ops} if header != "global" else ops
        elif header == "region":
            r = {**scope, **ops}
            if "sample" in r:
                name = Path(r["sample"].replace("\\", "/")).name
                out.setdefault(name, []).append(r)
    return out


def main() -> int:
    rep = json.loads(Path(sys.argv[1]).read_text())
    key = parse_maker_sfz(Path(sys.argv[2]))
    rows, groups = [], {}
    for r in rep["regions"]:
        ks = key.get(r["file"])
        if not ks:
            continue
        k = ks[0]
        kc = int(k.get("pitch_keycenter", k.get("key", 60)))
        true = kc - float(k.get("tune", 0)) / 100
        lovel = int(k.get("lovel", 1))
        rows.append(dict(file=r["file"], maker_key=kc, blind_key=r["note"],
                         key_ok=abs((r["midi_f"] - true) * 100) < 50, same_key_number=r["note"] == kc, octave_off=(r["note"] - kc) / 12 if (r["note"] - kc) % 12 == 0 and r["note"] != kc else 0,
                         cents_apart=round((r["midi_f"] - true) * 100, 1),
                         name_octave_shift=r["name_octave_shift"],
                         voiced=r["voiced"], spread_cents=r["spread_cents"]))
        groups.setdefault(kc, []).append((lovel, r["lovel"]))
    pairs = agree = 0
    for g in groups.values():
        for i in range(len(g)):
            for j in range(i + 1, len(g)):
                if g[i][0] == g[j][0]:
                    continue
                pairs += 1
                agree += (g[i][0] < g[j][0]) == (g[i][1] < g[j][1])
    ok = sum(r["key_ok"] for r in rows)
    cents = sorted(abs(r["cents_apart"]) for r in rows if r["key_ok"])
    summary = dict(name=rep["name"], files=rep["files"], graded=len(rows), keys_right=ok,
                   octave_errors=sum(1 for r in rows if r["octave_off"]),
                   median_cents_apart=cents[len(cents) // 2] if cents else None,
                   worst_cents_apart=cents[-1] if cents else None,
                   velocity_pairs=pairs, velocity_order_agrees=agree,
                   name_octave_shifts=sorted({r["name_octave_shift"] for r in rows if r["name_octave_shift"] is not None}))
    # Zones: at each key and velocity, do the same files sound in both maps?
    # This is what grades stacking (a choir's low and high voices together).
    mine = [r for r in rep["regions"] if r["file"] in key]
    if art := (sys.argv[4] if len(sys.argv) > 4 else None):
        mine = [r for r in mine if r.get("articulation") == art]
    theirs = [(n, k) for n, ks in key.items() for k in ks]
    agree_cells = cells = 0
    for kk in range(128):
        for v in (20, 64, 110):
            a = {r["file"] for r in mine if r["lokey"] <= kk <= r["hikey"] and r["lovel"] <= v <= r["hivel"]}
            b = {n for n, k in theirs if int(k.get("lokey", 0)) <= kk <= int(k.get("hikey", 127))
                 and int(k.get("lovel", 1)) <= v <= int(k.get("hivel", 127))}
            if a or b:
                cells += 1
                agree_cells += a == b
    summary["zone_cells"] = cells
    summary["zone_cells_same_files"] = agree_cells
    out = Path(sys.argv[3]) if len(sys.argv) > 3 else Path(sys.argv[1]).with_name("check.json")
    out.write_text(json.dumps(dict(summary=summary, rows=rows), indent=1))
    print(json.dumps(summary))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
