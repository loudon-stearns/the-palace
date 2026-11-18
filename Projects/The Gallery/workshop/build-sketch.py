#!/usr/bin/env python3
"""Re-inject a catalog and the life lane into the sketch timeline (the `const W = …;` and
`const LIFE = …;` lines).

    python3 build-sketch.py [catalog-draft-v4.json] [era-map/life-and-eras.json]
"""
import json, re, sys
P = "../The Gallery — sketch — timeline.html"
src = sys.argv[1] if len(sys.argv) > 1 else "catalog-draft-v4.json"
life = sys.argv[2] if len(sys.argv) > 2 else "era-map/life-and-eras.json"
h = open(P).read()
for name, path in (("W", src), ("LIFE", life)):
    d = json.dumps(json.load(open(path)), ensure_ascii=False)
    h, n = re.subn(rf"^const {name} = .*?;$", lambda m: f"const {name} = {d};", h, count=1, flags=re.M)
    assert n == 1, f"{name} data line not found"
open(P, "w").write(h)
print(f"{src} + {life} → sketch")
