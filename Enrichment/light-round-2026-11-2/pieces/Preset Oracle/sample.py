"""Is HERACLITUS_FLUX.wav typical? A seeded sample of 20 cards, theme beside technical guidance, with the
maker's reading of each tie written down here, by hand. The reading is a judgement, not a measure.
Reads deck.json (extract.py's copy of the deck at commit 12e50a2a, transmissions left out).
Writes sample.json.  Usage: python3 -I sample.py"""
import json, os, random

HERE = os.path.dirname(os.path.abspath(__file__))
cards = json.load(open(os.path.join(HERE, "deck.json")))["card_list"]   # made by extract.py
SEED = 7
random.seed(SEED)
picked = random.sample(range(len(cards)), 20)

# the maker's reading: "ties" = the guidance turns the theme into a synthesis constraint;
# "restates" = the guidance follows the theme but says it again more than it constrains
READING = {"ZHUANGZI_BUTTERFLY": "restates", "SHINTO_GATE.torii": "restates"}

rows = []
for i in picked:
    c = cards[i]
    rows.append({"index": i, "id": c["id"], "pool": c["pool"], "name": c["name"], "theme": c["theme"],
                 "technical": c["technical"], "reading": READING.get(c["name"], "ties")})
out = {"seed": SEED, "of": len(cards), "n": len(rows),
       "ties": sum(r["reading"] == "ties" for r in rows),
       "restates": sum(r["reading"] == "restates" for r in rows),
       "unrelated": sum(r["reading"] == "unrelated" for r in rows),
       "pools": {p: sum(r["pool"] == p for r in rows) for p in ("original", "new")},
       "rows": rows}
json.dump(out, open(os.path.join(HERE, "sample.json"), "w"), indent=1, ensure_ascii=False)
print({k: v for k, v in out.items() if k != "rows"})
