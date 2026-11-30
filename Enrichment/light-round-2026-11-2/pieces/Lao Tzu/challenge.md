# Challenge — Lao Tzu, "One character, three times"

2026-11-29, one challenger (Opus), brief `challenge-v3.md`. Condensed by the working session from the challenger's report. The challenger went to the sources itself.

**Verdict: remake.** The scholarship underneath is sound and every quoted line checks out in the scans. The face makes three choices that tilt it toward the page's own reading ("told"), and one line in the notes misdescribes a source.

**The gap is real:** the page tells the reader to "compare two translations — the differences are the lesson" and never makes the comparison. The dossier warns twice to verify a translation before quoting.

**Read cold:** the eye lands on the three red 道 and the bracket, which is the claim. Stumbles: the subtitle says 道 "as a verb, to say", and two rows down Legge's middle word is "trodden"; a small "(reasoned)" sits under Chalmers's middle word with nothing under his other two. At 375 px the characters hold and the names and words are about 7 px. 45 words inside.

**Checked at the sources:**
- Chalmers 1868, p. 1: "THE tau (reason) which can be tau-ed (reasoned) is not the Eternal Tau (Reason)." Confirmed in the kept leaf and in archive.org's OCR. London, Trübner, 1868. "tau" is italic in print.
- Legge 1891: "The Tâo that can be trodden is not the enduring and unchanging Tâo." Confirmed; Clarendon, vol. 39. Legge's Introduction says the "primary signification of Tâo is simply 'road'".
- Carus 1898: "THE REASON that can be reasoned is not the eternal Reason." Confirmed; Open Court.
- **Error in `lines.md` and `sources.json`:** "867" is not an index number Carus gives the character. His note on transcription says he adds "the page of [Williams's] Syllabic Dictionary on which the word will be found". So 867 is a dictionary page. It shows only that the three are the same character, which the glyphs already show. This line travels to the bundle and must change.
- The six characters in a printing the maker did not use: Fu Yi's recension reads 道可道，非常道. The silk manuscripts (one collated transcription; the A and B scrolls not checked separately) read 道可道也 非恆道也: three 道 in eight, with 恆 for 常. "Three in six" is true of the received text only; the honest line says so and the caption does not. The received line as Wang Bi's was confirmed only in the maker's own transcription source, not a scan.
- Gloss and pinyin: Unihan confirmed. Wiktionary's verb senses for 道 include to say, to think, to guide, and (Classical) to travel through.
- **The one-gloss problem.** Carus's own introduction (read in OCR; scan not viewed) gives 道 "as a verb … 'to walk, or to tread; to speak or to declare; to argue or to reason.'" So "trodden" and "reasoned" are attested verb senses, not departures. The single "to say" makes the page's own reading look like the definition.
- **The grouping.** "Tao kept, middle split" and the caption's "To keep the name Tao…" are contradicted by the picture's own first row: Chalmers keeps the name and keeps one word. The real divide is whether the middle 道 gets the same English word as the outer two.
- **The selective gloss.** Chalmers glossed all three alike. Showing only the middle one creates a finding his page does not show.
- **Whose wording the page uses:** it matches Feng and English (1972), chapter 1, word for word in one transcription and the publisher's records. No scan could be seen (the archive copies are restricted), and other translators may use the same words. Keeping "this page's wording" is honest; then the caption's "these four translations" says more than is known.
- Copyright: nothing substantial from a translation still in copyright.
- Render checks recomputed; the three 道 match at 0.0 by construction (same glyph, same font). `shop check`: PNG and SVG match. `make.py` reproduces on this Mac.

**Caption claims more than shown, three places:** "the Way and the telling" assumes the "say" reading; "to keep the name Tao…" (Chalmers is the counterexample); "four translations".

**What must change:**
1. Subtitle: more than one verb sense, each sourced (check Carus's Introduction in the scan first). Then each middle word lands on a sense.
2. Group labels and the caption's two sentences: the same word all three times, against a different word in the middle.
3. Chalmers's glosses: all three, or none.
4. Caption: "in the received text"; a neutral word for "the telling"; "three translations and this page's wording" unless the source is confirmed.
5. `lines.md` and `sources.json`: 867 is a page in Williams's dictionary. Optionally the silk-text reading, marked as checked in one collated transcription.

**Specialist passed over?** No.

**Page offers:** the thrice-quoted line is uncredited (it matches Feng and English 1972 in one transcription; credit it once confirmed in a scan); "The sage does nothing, yet nothing is left undone" looks like a paraphrase of chapter 48 or 37, where it is not said of "the sage" (unverified, flagged only); the frontmatter's exact birth and death years for a figure the page says may not have existed.

**To the next maker:** when a sentence hinges on a disputed word, take its definition from as many senses as the translators actually use, not the one your page uses. Read the introductions of the editions you cite as well as their first page.

## The maker verified in page images before remaking

2026-11-29. Carus's introduction (leaf 0019) gives the verb senses as the challenger said; its footnote reads "Williams, S. D., p. 867", so 867 is a dictionary page. One correction to the challenger: at Legge's Introduction p. 14 the words "the primary signification of Tâo is simply 'road'" are Balfour's, quoted by Legge, whose own words follow ("Beyond question this meaning underlies…"). The silk text was checked in separate A and B transcriptions: A reads 道可道也非恆道也; B is damaged after 道可道也. Notes only.

## Second verdict, on the remake (`lao-tzu-v2`) — keep, with one small fix

Same challenger, reading cold first.

- The eye still lands on the three red 道, the claim. The senses line carries its credit, so a stranger sees whose list it is.
- Checked against the files: the subtitle quotes Carus word for word; 867 corrected in all three files; no groups; the caption's every change; the silk text as recorded; the render checks; `shop check` matches. Leftovers in `sources-v2.json` (an unused old subtitle field and group keys) are tidying.
- **The challenger was wrong about Legge and says so**: it had put Balfour's words in Legge's mouth. The point survives, since Legge endorses the meaning.

**The three questions the session asked:**
1. Carus as yardstick: a little. He is credited, so not hidden. But he is an advocate: on the same leaf he calls reason the word's main meaning, and of the three senses the tags use, "to reason" has only his word behind it ("to tread" has Legge, Balfour and Wiktionary's "to travel through"; "to speak" has Wiktionary). The translator being compared is the only witness for the sense his own row takes. `lines.md` says "the list is his, not the definition" and stops short of this.
2. The tags: three are honest matching. "Coined" is the exception and is the maker's finding: it sorts Chalmers by the form of his word in a column where every other tag is a sense.
3. Leaving out Chalmers's glosses hides that he read the word as "reason", thirty years before Carus. With "coined" in their place the face hides the most interesting agreement in the picture, and the caption's "each rendering makes the trade at a different place" is not quite true: Chalmers and Carus make it at the same place.

**The one small fix (no third verdict):** Chalmers's tag to show the sense he gave (for example "coined; glossed 'reasoned'"), shortened if it overruns the column; the caption's last clause to "somewhere"; one sentence in `lines.md` that "to reason" rests on Carus alone. Before applying, the maker verifies the gloss in `evidence/chalmers-1868-p1-leaf0025.jpg`.

**To the next maker:** when you take your list of senses from one of the people you are comparing, say which senses only that person vouches for. Do not drop a translator's own gloss when it tells you what he meant.

## The small fix, applied by the maker — 2026-11-29

Seen by the working session at size; no third verdict.

- The maker verified again in its page images: Chalmers's line glosses the middle word "(reasoned)"; Carus's leaf 0019 says the word "finally … acquires its main meaning, which is 'reason.'"
- Chalmers's tag is now *coined, glossed "reasoned"*, on two lines; it overruns the column band's edges slightly at 1000 px and reads.
- The caption's last two sentences now say that Chalmers glosses his "tau-ed" as "(reasoned)", the reading Carus printed thirty years later, and that Legge makes the trade at "trodden", this page at "told", and Chalmers and Carus both at "reason".
- `lines.md`: "to reason" rests on Carus alone, who calls it the word's main meaning; only Chalmers's middle gloss is shown, and why. 57 words in the picture.
- `sources-v2.json` tidied before the bench run, so provenance holds its new hash. `jobs.json`'s claim was corrected after the run, so the provenance entry still carries the run-time wording that ends "at a different place"; outputs and hashes unaffected.
- Three lines left on Drawn SVG's ledger by this piece.
