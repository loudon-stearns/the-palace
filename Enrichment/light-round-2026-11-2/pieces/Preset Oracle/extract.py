"""Copy the deck's fields this piece reads, and nothing else, into deck.json beside this script.
Source: Projects/Preset Oracle/deck/Preset Oracle — deck.json at commit 12e50a2a (its last commit), read
with `git show`, so the copy is pinned to that commit, not to the working tree. The Hidden Transmission
('surprise'), the quote and the hints are left out: this piece keeps every transmission hidden.
Checks the count two ways: the pinned deck's card list, and the card names poured into the oracle copy.
Usage: python3 -I extract.py"""
import json, os, re, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
COMMIT, PATH = "12e50a2a", "Projects/Preset Oracle/deck/Preset Oracle — deck.json"
raw = subprocess.run(["git", "-C", ROOT, "show", f"{COMMIT}:{PATH}"], capture_output=True, check=True).stdout
deck = json.loads(raw)
cards = [{k: c[k] for k in ("id", "pool", "name", "theme", "technical")} for c in deck["cards"]]

# second route: the names the build poured into the instrument copy this piece drives
html = open(os.path.join(HERE, "oracle-copy-1315454d.html"), encoding="utf-8").read()
m = re.search(r"/\*DECK\*/(.*?)/\*/DECK\*/", html, re.S)
poured = json.loads(m.group(1)) if m else None
poured_names = [c["name"] for c in poured["cards"]] if poured else None
same = poured_names == [c["name"] for c in cards]

out = {"source": f"{COMMIT}:{PATH}", "version": deck.get("version"), "cards": len(cards),
       "pools": {p: sum(c["pool"] == p for c in cards) for p in ("original", "new")},
       "oracle_copy_names_match": same, "oracle_copy_cards": len(poured_names) if poured_names else None,
       "fields_kept": ["id", "pool", "name", "theme", "technical"], "card_list": cards}
json.dump(out, open(os.path.join(HERE, "deck.json"), "w"), indent=1, ensure_ascii=False)
print({k: v for k, v in out.items() if k != "card_list"})
