#!/usr/bin/env python3
"""Synth Templates — prints the card reviews as a worklist, for whoever corrects the renderer and the cards.

usage: python3 reviews-report.py [--json] [--board path/to/blackboard.jsonl]      the review as the STIGMERGY board holds it
       python3 reviews-report.py path/to/reviews.json [--json]                    a full document downloaded from the worklist page

The review is made on the site's card pages and sent to the board from there (Send to the board, through the answers server), each send
carrying only what changed since the last. With no path this runs
    node _ops/loudon-eval/read-answers.mjs --page "Synth Templates" --task card-review --all --json
from the repo root and folds the sends oldest to newest into one document: a card's later record replaces its earlier one, a removal
takes the card or the issue away, issues merge by id with the later one winning. It also lists the board notes it folded: the session
that acts on them closes each with take-answer.mjs. A path may also name a file holding read-answers' --json output (a JSON list).

An issue is a label used on many cards, in one of four areas:
  sheet  the drawing (cards/*.svg, drawn by card-to-tikz.py)      sound  what the reference voice plays (the voice in build-site.py)
  text   essentials, taste, listening words (cards/*.yaml)        page   the card page itself (build-site.py)
An issue marked everywhere holds for every card and is not attached to each.
An issue may carry a detail: its long account, written once on the card page. It is printed under the issue's label and is in --json.

Prints: the counts, the every-card issues, the issues by area ranked by how many cards carry them (each with its cards and
their notes), and the cards that carry only a free note. --json prints the same grouping as one JSON object.
Standard library only; card names and the card count come from catalog.json and cards/*.yaml beside this file.
"""
import json, pathlib, subprocess, sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[2]                                            # workshop → Synth Templates → Projects → the palace
READ = ROOT / "_ops" / "loudon-eval" / "read-answers.mjs"
PAGE, TASK = "Synth Templates", "card-review"
SCHEMA = "synth-templates-reviews/1"
AREAS = ["sheet", "sound", "text", "page"]
AREA_IS = {"sheet": "the drawing", "sound": "what the voice plays", "text": "essentials, taste, listening words", "page": "the card page itself"}


def catalog_order():
    """Card ids in catalog order (family, then item) with their names and families; only templates that have a card."""
    have = {p.stem for p in (HERE / "cards").glob("*.yaml")}
    order, info = [], {}
    try:
        cat = json.load(open(HERE / "catalog.json", encoding="utf-8"))
        for fam in cat.get("families", []):
            for it in fam.get("items", []):
                if it["id"] in have or not have:
                    order.append(it["id"])
                    info[it["id"]] = {"name": it.get("name", it["id"]), "family": fam.get("name", "")}
    except (OSError, ValueError, KeyError):
        pass
    for cid in sorted(have - set(order)):
        order.append(cid)
        info[cid] = {"name": cid, "family": ""}
    return order, info


def build(doc, source):
    order, info = catalog_order()
    issues = {k: v for k, v in (doc.get("issues") or {}).items() if isinstance(v, dict)}
    cards = {k: v for k, v in (doc.get("cards") or {}).items() if isinstance(v, dict)}
    known = [c for c in order if c in cards]
    strays = sorted(c for c in cards if c not in info)            # reviewed ids with no card file: listed, not counted
    rank = {c: i for i, c in enumerate(order)}

    def card(cid, issue=None):
        c = cards[cid]
        row = {"id": cid, "name": info.get(cid, {}).get("name", cid), "family": info.get(cid, {}).get("family", "")}
        if issue is not None:
            row["note"] = str((c.get("issues") or {}).get(issue) or "").strip()
        row["card_note"] = str(c.get("note") or "").strip()
        return row

    def carriers(issue):
        ids = [c for c in cards if issue in (cards[c].get("issues") or {})]
        return [card(c, issue) for c in sorted(ids, key=lambda c: (rank.get(c, len(rank)), c))]

    def entry(iid):
        i = issues[iid]
        rows = carriers(iid)
        return {"id": iid, "label": i.get("label", iid), "area": i.get("area") if i.get("area") in AREAS else "page",
                "everywhere": bool(i.get("everywhere")), "detail": str(i.get("detail") or "").strip(), "count": len(rows), "cards": rows}

    entries = [entry(i) for i in issues]
    every = [e for e in entries if e["everywhere"]]
    by_area = {a: sorted((e for e in entries if not e["everywhere"] and e["area"] == a), key=lambda e: (-e["count"], e["label"].lower())) for a in AREAS}
    status = lambda c: "clean" if cards[c].get("status") == "clean" else "issues"
    clean = [c for c in known if status(c) == "clean"]
    note_only = [card(c) for c in known if status(c) != "clean" and not [k for k in (cards[c].get("issues") or {}) if k in issues] and str(cards[c].get("note") or "").strip()]
    total = len(order)
    return {
        "source": str(source), "schema": doc.get("schema"), "saved": doc.get("saved"),
        "counts": {"cards": total, "reviewed": len(known), "clean": len(clean), "with_issues": len(known) - len(clean), "unreviewed": total - len(known),
                   "issues_in_library": len(issues), "every_card_issues": len(every)},
        "every_card": every, "issues_by_area": by_area, "note_only": note_only,
        "clean": clean, "unreviewed": [c for c in order if c not in cards], "unknown_cards": strays,
    }


def one_line(s):
    return " / ".join(part.strip() for part in s.splitlines() if part.strip())


def text(r):
    c = r["counts"]
    out = ["Synth Templates · review worklist", f"{r['source']}" + (f" · saved {r['saved']}" if r.get("saved") else ""), ""]
    out.append(f"{c['cards']} cards · {c['reviewed']} reviewed · {c['clean']} clean · {c['with_issues']} with issues · {c['unreviewed']} unreviewed")
    out.append("")

    def detail_lines(e, indent):
        for line in (e.get("detail") or "").splitlines():          # the issue's long account, its line breaks kept
            out.append(f"{indent}{line}".rstrip())

    def card_lines(rows, indent):
        for row in rows:
            out.append(f"{indent}{row['id']}  ({row['name']})")
            if row.get("note"):
                out.append(f"{indent}    note: {one_line(row['note'])}")
            if row.get("card_note"):
                out.append(f"{indent}    card note: {one_line(row['card_note'])}")

    out.append(f"ON EVERY CARD ({len(r['every_card'])})")
    if not r["every_card"]:
        out.append("  none")
    for e in r["every_card"]:
        out.append(f"  [{e['area']}] {e['label']}  ({e['id']})")
        detail_lines(e, "      ")
        if e["cards"]:
            out.append("      also noted on:")
            card_lines(e["cards"], "        ")
    out.append("")

    n = sum(len(v) for v in r["issues_by_area"].values())
    out.append(f"ISSUES BY AREA, MOST CARDS FIRST ({n})")
    if not n:
        out.append("  none")
    for a in AREAS:
        if not r["issues_by_area"][a]:
            continue
        out.append(f"  {a.upper()} · {AREA_IS[a]}")
        for e in r["issues_by_area"][a]:
            out.append(f"    {e['count']:>3} card{'' if e['count'] == 1 else 's'}  {e['label']}  ({e['id']})")
            detail_lines(e, "          | ")
            card_lines(e["cards"], "          ")
    out.append("")

    out.append(f"CARDS WITH ONLY A NOTE ({len(r['note_only'])})")
    if not r["note_only"]:
        out.append("  none")
    for row in r["note_only"]:
        out.append(f"  {row['id']}  ({row['name']})")
        out.append(f"      {one_line(row['card_note'])}")
    if r["unknown_cards"]:
        out.append("")
        out.append(f"REVIEWED IDS WITH NO CARD FILE ({len(r['unknown_cards'])}): " + ", ".join(r["unknown_cards"]))
    return "\n".join(out) + "\n"


def read_answers(extra):
    """Run read-answers.mjs and return its JSON. It exits 1 with [] when nothing matches, which is an empty answer, not a failure."""
    cmd = ["node", str(READ), "--page", PAGE, "--json"] + extra
    try:
        r = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, timeout=120)
    except (OSError, subprocess.TimeoutExpired) as e:
        sys.exit(f"could not run read-answers.mjs ({e}); is node installed?")
    try:
        return json.loads(r.stdout)
    except ValueError:
        sys.exit(f"read-answers.mjs gave no JSON (exit {r.returncode}): {(r.stderr or r.stdout).strip()[:400]}")


def fold(messages):
    """Fold the sends, oldest first, into one document, and say which board notes went in."""
    doc = {"schema": SCHEMA, "saved": None, "issues": {}, "cards": {}}
    notes, skipped = [], []
    for m in sorted(messages, key=lambda m: m.get("ts") or ""):
        p = m.get("payload") or {}
        a = p.get("answers")
        if p.get("task") != TASK:
            continue
        if not isinstance(a, dict) or a.get("schema") != SCHEMA:
            skipped.append(m.get("id"))                           # a send whose answers object did not come back whole
            continue
        removed = a.get("removed") or {}
        for cid in (removed.get("cards") or {}):
            doc["cards"].pop(cid, None)
        for iid in (removed.get("issues") or {}):
            doc["issues"].pop(iid, None)
        for iid, issue in (a.get("issues") or {}).items():
            if isinstance(issue, dict):
                doc["issues"][iid] = issue
        for cid, card in (a.get("cards") or {}).items():
            if isinstance(card, dict):
                doc["cards"][cid] = card
        doc["saved"] = a.get("sent") or m.get("ts")
        notes.append({"id": m.get("id"), "ts": m.get("ts"), "cards": len(a.get("cards") or {}), "issues": len(a.get("issues") or {}),
                      "removed": len(removed.get("cards") or {}) + len(removed.get("issues") or {}), "part": a.get("part")})
    for card in doc["cards"].values():                            # a deleted issue leaves no note behind on a card
        card["issues"] = {k: v for k, v in (card.get("issues") or {}).items() if k in doc["issues"]}
    return doc, notes, skipped


def main():
    argv = sys.argv[1:]
    as_json = "--json" in argv
    board = None
    if "--board" in argv:
        i = argv.index("--board")
        if i + 1 >= len(argv):
            sys.exit("--board needs a path")
        board = argv[i + 1]
        del argv[i:i + 2]
    args = [a for a in argv if a != "--json"]
    if any(a.startswith("-") for a in args) or len(args) > 1 or (args and board):
        sys.exit(__doc__.strip().split("\n\n")[1])
    notes = skipped = None
    if args:                                                      # a file: a downloaded full document, or saved read-answers output
        path = pathlib.Path(args[0])
        if not path.exists():
            sys.exit(f"no such file: {path}")
        try:
            data = json.load(open(path, encoding="utf-8"))
        except ValueError as e:
            sys.exit(f"{path} is not JSON: {e}")
        if isinstance(data, list):
            doc, notes, skipped = fold(data)
        elif isinstance(data, dict):
            doc = data
            if doc and doc.get("schema") != SCHEMA:
                print(f"note: {path} says schema {doc.get('schema')!r}, this reads {SCHEMA!r}", file=sys.stderr)
        else:
            sys.exit(f"{path} holds neither a reviews document nor a list of board answers")
        source = str(path)
    else:                                                         # the board, read the way every session reads Loudon's answers
        extra = ["--board", board] if board else []
        doc, notes, skipped = fold(read_answers(["--task", TASK, "--all"] + extra))
        still = read_answers(["--open"] + extra)                  # the notes not yet granted, denied or taken up
        open_ids = {i for c in still if isinstance(c, dict) for i in (c.get("sources") or [c.get("id")])}
        for n in notes:
            n["open"] = n["id"] in open_ids
        source = f"the board ({board or 'the main checkout'}), page {PAGE!r}, task {TASK!r}"
    r = build(doc, source)
    if notes is not None:
        r["board_notes"] = notes
        r["skipped_notes"] = skipped
    if as_json:
        json.dump(r, sys.stdout, indent=2, ensure_ascii=False)
        print()
        return
    out = text(r)
    if notes is not None:
        lines = ["", f"BOARD NOTES FOLDED ({len(notes)}), oldest first"]
        if not notes:
            lines.append("  none: nothing has been sent from the review page yet")
        for n in notes:
            state = "" if "open" not in n else ("  open" if n["open"] else "  closed")
            lines.append(f"  {n['id']}  {n['ts']}  {n['cards']} cards, {n['issues']} issues" + (f", {n['removed']} removed" if n["removed"] else "") + (f", part {n['part']}" if n.get("part") else "") + state)
        if skipped:
            lines.append(f"  NOT FOLDED ({len(skipped)}): the answers object was missing or not {SCHEMA}: " + ", ".join(str(x) for x in skipped))
        if notes:
            lines.append("  Close each open note you acted on:")
            lines.append('    node _ops/loudon-eval/take-answer.mjs --id <note id> --commit <hash> --changed "<what it changed>"')
            lines.append('    node _ops/loudon-eval/take-answer.mjs --id <note id> --no-change "<why nothing changed>"')
        out += "\n".join(lines) + "\n"
    sys.stdout.write(out)


if __name__ == "__main__":
    main()
