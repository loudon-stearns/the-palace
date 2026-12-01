"""Apply rule.md (hash in rule.sha256) to hermes-3.txt. Writes figure-count.json.
Run: python3 -I count_figure.py"""
import re, json, hashlib, pathlib
here = pathlib.Path(__file__).parent
rule = (here/"rule.md").read_text()
h = hashlib.sha256((here/"rule.md").read_bytes()).hexdigest()
assert h == (here/"rule.sha256").read_text().split()[0], "rule.md changed after hashing"
classes = {}
for name in ("RECKON", "PROPERTY", "LOSS"):
    line = re.search(rf"^{name} — [^:]*: (.*)$", rule, re.M).group(1)
    classes[name] = [w.strip() for w in line.split(",")]
allw = [w for v in classes.values() for w in v]
assert len(allw) == len(set(allw)), "a word is in two classes"
secs = {}
for l in (here/"hermes-3.txt").read_text().splitlines():
    if "|" in l and not l.startswith("#"):
        n, t = l.split("|", 1); secs["3." + n] = t
res = {}
for s, t in secs.items():
    toks = [w.lower() for w in re.findall(r"[A-Za-z]+", t)]
    res[s] = {c: {w: toks.count(w) for w in ws if toks.count(w)} for c, ws in classes.items()}
    res[s]["words_in_section"] = len(toks)
# positive control: every listed word must occur somewhere, else the list or the text is wrong
missing = [w for w in allw if not any(w in [x.lower() for x in re.findall(r"[A-Za-z]+", t)] for t in secs.values())]
out = {"rule_sha256": h, "by_section": res, "listed_words_never_found": missing}
(here/"figure-count.json").write_text(json.dumps(out, indent=1, ensure_ascii=False))
for s, r in res.items():
    print(s, r["words_in_section"], "words |", " | ".join(f"{c} {sum(r[c].values())} {r[c]}" for c in classes))
print("never found:", missing)
