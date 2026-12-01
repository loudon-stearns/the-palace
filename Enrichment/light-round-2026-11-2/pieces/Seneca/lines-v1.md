# Seneca: the reckoning

**Title:** Fewer years than you count

**Caption:**
- **The page says** that most people do not run short of time; they spend it on things that were never theirs to spend it on.
- **This piece adds** Seneca's own list of what does the spending, from *On the Shortness of Life* 3.2. He asks a man of a hundred to call his life back to a reckoning (*computatio*). Seven takers come under one "how much … took away": a creditor, a mistress, a patron, a client, quarrels with a wife, punishing slaves, and dutiful errands about the city. Two more come under "add": illness of our own making, and what lay unused. He gives no numbers, only the sum: "you will see you have fewer years than you count."

**What is real and what is a choice**
- **Real: the Latin.** Every Latin word in the picture is printed in Emil Hermes's Teubner text (Leipzig, 1905), p. 282 line 26 to p. 283 line 4. I read it on the page images kept in `evidence/` and transcribed 3.1–3.5 by hand into `hermes-3.txt`. `check_transcription.py` compares that transcription word by word with archive.org's OCR of the same pages. All 7 disagreements it prints are OCR artifacts: words split at a line break, a section numeral, footnote text, line numbers. `make.py` stops if a Latin string it draws is not in Hermes 3.2.
- **Real: what is Seneca's.** The reckoning, his word *computationem*. The nine items, in his order. The two words that govern them, *quantum* ("how much") seven times and *adice* ("add") twice, which `make.py` counts in the Latin and checks against the rows (`reckoning-check.json`). The verb *abstulerit* ("took away"), which closes the seven. The sum sentence. The man of a hundred (*centesimus … annus*) is in the passage but not in the picture.
- **A choice: the form is mine.** Seneca writes one prose sentence. The line breaks, the two brackets, the rule above the sum and the red sum are my layout. There is no table and no column for amounts; the foot says "Seneca puts no numbers on these" so that the missing numbers read as his and not as missing data.
- **A choice: the English is mine.** I wrote literal glosses, one sense each; it is not a published translation. Three of them are judgment calls:
  - *rex*, literally "king", is glossed "patron". Hermes's apparatus reads it as "superior … patronus", and Basore's Loeb (1932) has "patron".
  - *amica* is "mistress" (Basore: "a mistress"). It can also mean "a woman friend".
  - *officiosa per urbem discursatio* is "dutiful errands about the city" (Basore: "rushing about the city on social duties").
- **A choice: Basore is held back.** For the sum, Basore's 1932 Loeb reads "fewer years to your credit than you count". "To your credit" is the translator's money word. The Latin says only *habere*, "to have", so the picture says "have".
  - I read Basore's English only as transcribed on Wikisource (`evidence/en-wikisource-basore-chapter-III.raw.txt`). I could not open a scan of the 1932 volume. HathiTrust holds five copies, all search-only, behind a bot check I did not pass. archive.org's copies are lending-only. The one open upload titled as this volume is mislabelled; its OCR is Gummere's *Epistulae* vol. II.
  - Copyright, by my own route: the Stanford Copyright Renewal Database has no renewal for "basore", and the same search for "seneca" finds 15 renewals (positive control). HathiTrust still marks the volume in copyright (`ic`). I treat the English as uncertain, quote only the four words above, and draw none of it.
- **A choice: the edition of the Latin.** The editions differ. At 3.2 Hermes prints *abstulerit*, as The Latin Library does. The la.wikisource text, whose header credits Basore, has *abstuleris*. At 1.3 (not drawn), Hermes prints *perdimus* and records *perdidimus* as the reading of the chief manuscript (A); The Latin Library prints *perdidimus*. I drew from Hermes because it is the one I could read on its printed page.
- **A choice: where the frame ends.** At the end of 3.2. In 3.3 Seneca goes straight on with a second list under one more *quantum*: useless sorrow, foolish joy, greedy desire, flattering company. The foot of the picture says so.
- **Tested: is the passage an account book throughout?** No.
  - Before counting I wrote a rule (`rule.md`; SHA-256 in `rule.sha256`, checked by `count_figure.py`). It sorts fixed Latin words into three classes, RECKON, PROPERTY and LOSS, and counts them section by section in 3.1–3.5 (`figure-count.json`).
  - RECKON words (*computationem, duc, adice, numeras*) occur 5 times, all in 3.2, and in no other section.
  - PROPERTY or LOSS words occur in every section: 10 in 3.1 (estates, boundaries, money, patrimony, greed), 2 in 3.2, 5 in 3.3, 3 in 3.4, 1 in 3.5.
  - So the reckoning belongs to 3.2 alone. The wider figure of ownership and loss runs through the whole chapter, and is densest in 3.1, before the reckoning starts. The piece says "reckoning", his word, and does not call the passage an account book or a ledger.
  - The classes are my choice of words, and a different list would move the counts. The finding that the counting words sit only in 3.2 depends on four words.
- **Not drawn, on purpose: no biography.** The page tells of Seneca's own wealth and of Dio's account of his lending in Britain. The first item here, *creditor*, is the man the old man owes; the passage says nothing of Seneca. The picture neither points at that nor steers away from it.
- **Words in the picture: 93**, which is over the round's fifty. 15 are Seneca's Latin and 78 are English (`reckoning-check.json`). The overrun is the nine items, kept whole, plus the source line. Cutting an item would misstate his list.
- **Size.** About 1000 px wide at 1:1 (PNG 2000 × 1416 at 2x), in the Drafting Table inks. At phone width (about 375 px) the items are about 7 px high and the foot cannot be read; the red sum line still can.
- **House rules not met:** the word count, above.

**Leaking in:** none. Hermes's apparatus note on *rex* is a source, not a neighbour.

**Anchor:** "they spend it on things that were never theirs to spend it on"

**Made with:** Drawn SVG. By hand: `make.py` (reads `sources.json` and `hermes-3.txt`, draws the SVG, rasterises the PNG through headless Chrome), with `check_transcription.py` and `count_figure.py` run before it. No randomness; seed 0 is recorded for the bench.

**Not for the bundle:** `evidence/` (page images, OCR, web transcriptions, renewal and HathiTrust results), `hermes-3.txt`, `sources.json`, `rule.md`, `rule.sha256`, `figure-count.json`, `reckoning-check.json`, the three scripts, `jobs.json`, `provenance.json` and this file. Only `reckoning.png` (or `reckoning.svg`) travels.

**Offers for the page** (from Part one, rechecked here):
1. **Seneca.md, Voice:** "no quoted sentence below is his own wording". No sentence of his is quoted below, or anywhere on the page; the quotes are in [[Seneca — speech]].
2. **Seneca — speech, item 1:** the line given as "the standard consensus translation … confirmed" is not Basore's Loeb, which reads "It is not that we have a short space of time, but that we waste much of it" (Wikisource transcription). The edition of the quoted line is not named. At that very verb the manuscripts differ: Hermes prints *perdimus* and the chief manuscript A has *perdidimus*.
3. **Seneca.md, Voice:** the translators named, Gummere and Campbell, translated only the Letters. *On the Shortness of Life*, the page's first recommendation, is in neither; its Loeb translator is Basore.
