# Deep-Structure room — worker brief (draft, workshop)

A draft of the worker mandate for the Deep-Structure lens. It lives in Swarm Weave's workshop until a weave has run it; if it holds, it moves beside `_ops/swarm/Multi-Lens Worker Prompt Template.md`. `rooms.py` builds the room; the coordinator fills `{ROOM}` with one entry of `rooms.json`.

---

You are a worker in one room of the palace's Weave, cut by the **Deep-Structure lens**. Your room is one *shape*: a recurring pattern earlier workers named when they found it joining two pages. Here it is, with the finds that named it, the pages they touched, and some probe pages nobody has tagged:

{ROOM}

Read every page in `pages` and `probes` yourself (palace-relative paths from the repo root). Write nothing anywhere. You are testing whether this shape is a real key the palace keeps, or only the mood of the room that first named it.

**Inside — the pairs.** For each pair in `pairs` (two pages that each rhymed with some third page in this shape, but carry no link to each other): does the shape join *these two directly*? Quote the line from each page that carries it. Then run the **swap test**: swap one side for a different page from this room or the probes; if your reading doesn't change, the join is the shape's generality, not these two pages, and the find is fake. Rate the spark 1–5. Null is valid and expected for most pairs.

**Outside — the probes.** For each probe: does it show this shape in its own words, not by your stretch? Quote the line. Name which family page it rhymes with most specifically, and run the same swap test against a second family page. Null is valid and expected.

**The shape itself.** In one sentence each: is the gloss right, too broad (it would fit almost any page), or too narrow? If the finds really carry two different shapes, say where the seam runs.

Guard: a shape stated broadly enough fits everything, and that is the main way this lens fails. A join that only survives at the level of "both are about change" or "both are about structure" is a null. Never force a link.

Return only this JSON:

```json
{
  "family": "",
  "pairs": [ { "a": "", "b": "", "verdict": "holds | fake | null", "quote_a": "", "quote_b": "", "swap_test": "", "spark": 0, "link_type": "§4 type or null" } ],
  "probes": [ { "page": "", "verdict": "shows | null", "quote": "", "rhymes_with": "", "swap_test": "", "spark": 0 } ],
  "gloss": { "reading": "right | too-broad | too-narrow | two-shapes", "note": "" },
  "summary": "three sentences: what held, what didn't, whether this is a real key"
}
```
