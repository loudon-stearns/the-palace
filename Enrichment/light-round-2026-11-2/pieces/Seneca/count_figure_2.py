"""Apply rule-2.md (hash in rule-2.sha256) to hermes-3.txt. Writes figure-count-2.json.  Run: python3 -I count_figure_2.py"""
import re, json, hashlib, pathlib
here = pathlib.Path(__file__).parent
h = hashlib.sha256((here/"rule-2.md").read_bytes()).hexdigest()
assert h == (here/"rule-2.sha256").read_text().split()[0], "rule-2.md changed after hashing"
classes = {"RECKON": ["computationem", "duc", "adice", "numeras"],
           "HOW-MUCH": ["quantum", "quotus", "quam multi", "quam multis", "quam exiguum"],
           "TAKE": ["abstulerit", "diripuerint"]}
rule = (here/"rule-2.md").read_text()
for ws in classes.values():
    for w in ws: assert w in rule, f"{w} not in rule-2.md"
secs = {"3." + l.split("|",1)[0]: l.split("|",1)[1] for l in (here/"hermes-3.txt").read_text().splitlines() if "|" in l and not l.startswith("#")}
res = {}
for s, t in secs.items():
    toks = " " + " ".join(w.lower() for w in re.findall(r"[A-Za-z]+", t)) + " "
    res[s] = {c: {w: toks.count(" " + w + " ") for w in ws if toks.count(" " + w + " ")} for c, ws in classes.items()}
# positive control: a word known to stand in 3.2 seven times must be found seven times
assert res["3.2"]["HOW-MUCH"].get("quantum") == 7, "control failed: quantum in 3.2 is not 7"
(here/"figure-count-2.json").write_text(json.dumps({"rule_sha256": h, "by_section": res}, indent=1))
for s, r in res.items(): print(s, " | ".join(f"{c} {sum(r[c].values())} {r[c]}" for c in classes))
