# Seneca: the reckoning (remake)

*This is the remake, made after `challenge.md`. The first version's lines are in `lines-v1.md` and its picture is `reckoning.png`. This version's picture is `reckoning-2.png`.*

**Title:** Fewer years than you count

**Caption:**
- **The page says** that most people do not run short of time; they spend it on things that were never theirs to spend it on.
- **This piece shows** Seneca's own list of what takes the years, from *On the Shortness of Life* 3.2. He calls a man of a hundred to a reckoning (*computatio*).
  - Seven takers come under one "how much … has taken away": a creditor, a mistress, a patron, a client, quarrels with a wife, punishing slaves, running about the city on duty.
  - Two more come under "add", and both are harms of our own making: illnesses we caused, and time that lay unused.
  - The sum: "you will see you have fewer years than you count."
  - In 3.3 he asks again how much has been taken away, by a second list: useless sorrow, foolish joy, greedy desire, flattering company.

**What is real and what is a choice**
- **Real: the Latin.** Every Latin word in the picture is printed in Emil Hermes's Teubner text (Leipzig, 1905), pp. 282–283. I read it on the page images in `evidence/` and transcribed 3.1–3.5 by hand into `hermes-3.txt`.
  - `check_transcription.py` compares the transcription word by word with archive.org's OCR. All 7 disagreements are OCR artifacts: two words split at a line break (*patri monio*, *pro fusissimi*), an opening quotation mark read as "e" before *pervenisse*, a section numeral, footnote text, and two line numbers.
  - `make2.py` stops if a Latin string it draws is not in Hermes 3.2, or if a Latin word behind the 3.3 line is not in 3.3.
- **Real: what is Seneca's.**
  - The reckoning, his word *computationem*. Gertz's apparatus glosses his *duc* "computa, subduc", that is "compute, reckon up". *subducere* also means "to subtract", but in accounts it means to reckon up (Wiktionary, after Lewis & Short: "to draw up, reckon, compute, calculate, balance"; Perseus refused the fetch, so I did not read L&S itself).
  - The nine items, in his order.
  - *quantum*, "how much", seven times, and *adice*, "add", twice; `make2.py` counts both in the Latin and checks them against the rows.
  - The verb *abstulerit*, "has taken away". It stands once, after the fourth item, *cliens*; the last three share it by ellipsis.
  - The sum sentence.
  - The four passions of 3.3, under one more *quantum … abstulerit*.
  - The man of a hundred (*centesimus … annus*) is in the passage, not in the picture.
- **A choice: the form is mine.** Seneca writes prose. The line breaks, the brackets, the rule, the red sum and the 3.3 lines set under it are my layout. There is no column for amounts.
- **A choice: the English is mine.** Literal glosses, one sense each, not a published translation. Where my glosses follow or depart from the two published translations I read (Stewart 1900, Basore 1932):
  - *officiosa per urbem discursatio* is "running about the city on duty". *discursatio* is running about. Basore has "rushing about the city on social duties" and Stewart "running up and down the city on business". The first version said "errands", which is this page's own word ("other people's errands") and is in neither translation, so the gloss leaned toward the page. It is gone.
  - *morbos* is plural, "illnesses" (Basore and Stewart: "diseases").
  - *amica* is "mistress", as in both; it can also mean a woman friend.
- **Contested: *rex*, drawn as "patron\*", with the dispute in the picture's foot.**
  - Hermes prints *rex*, the reading of manuscript A. His note, read whole on his p. 282, says "rex A (i. e. superior, c. 2, 1, patronus) recte". He means *rex* is right, meaning superior or patron, and cites Horace, *Epistles* I 7 and 18. The note runs on at the foot of p. 283: "reus ς res Schultess". So the later manuscripts read *reus*, and Schultess conjectured *res*.
  - Gertz (Copenhagen, 1886, p. 309; page image in `evidence/`) prints *re*us**, with the *-us* in italic. His note reads "reus nonn. D et multi edd.": *reus* is in some of the manuscripts he marks D and in many editions, recommended by Stephanus and Cornelissen. His preface explains the siglum: "A = scriptura codicis Mediolanensis (Ambrosiani); D = cod. deter." D stands for the *codices deteriores*, the inferior manuscripts, which he does not name one by one (OCR of the preface, `evidence/gertz-1886-djvu-ocr.txt`; I did not view that page as an image). *rex*, A's reading, was first adopted by Gronovius.
  - Stewart translates "king", Basore "patron".
  - I keep Hermes's text and his sense, because the picture draws from Hermes. The foot says so: "Hermes (1905) prints rex, 'king', which he reads as patron". That is his note's own gloss (*superior … patronus*). His Horace reference bears it out: in *Epistles* I.7.37–38, Horace says of Maecenas "rexque paterque / audisti coram", "you have been called king and father to your face" (checked at The Latin Library, horace/epist1.shtml).
  - The first version quoted Hermes as "superior … patronus" and the ellipsis hid both his "recte" and the variant. The challenger caught this, and I reread the whole note myself.
- **A choice: Basore is held back.** For the sum, Basore reads "fewer years to your credit than you count". "To your credit" is his money word; the Latin has only *habere*, "to have", and Stewart has no money word either ("you have not lived as many years as you count").
  - I read Basore only as transcribed on Wikisource. I could not open a scan of the 1932 volume: HathiTrust's copies are search-only behind a bot check I did not pass, archive.org's are lending-only, and the one open upload under that title is Gummere's *Epistulae*.
  - Copyright: the Stanford Copyright Renewal Database has no renewal for "basore", and the same search for "seneca" finds 15 renewals, so a renewal would have shown. HathiTrust still marks the volume in copyright. None of Basore is drawn.
- **Editions, and one probable slip.**
  - At 3.2 Hermes and Gertz print *abstulerit*. The la.wikisource text has *abstuleris*. That page is rated 75% and has other typing slips: *eum* for *cum*, "tune" for "tunc", and half of a sentence in 3.4 missing ("omnia [tamquam mortales timetis, omnia tamquam immortales] concupiscitis"). So *abstuleris* is probably a slip there, not a reading; I have not seen it in any printed edition.
  - At 1.3 (not drawn), Hermes prints *perdimus*; his apparatus gives *perdidimus* as manuscript A's reading.
- **Tested twice: how far the reckoning runs.**
  - **First count** (`rule.md`, hashed): the counting words *computationem, duc, adice, numeras* occur 5 times, all in 3.2 and in no other section. The first version wrote from that count that "the reckoning belongs to 3.2 alone".
  - **That was wrong.** The rule left out *quantum*, the word the picture puts at the reckoning's head. The challenger caught it.
  - **Second count** (`rule-2.md`, hashed before my count ran, though after I had read the challenger's report; `figure-count-2.json`):
    - Words of amount (*quantum, quotus, quam multi/multis, quam exiguum*) occur 1 time in 3.1, 7 in 3.2, 4 in 3.3, 1 in 3.4 and 0 in 3.5.
    - Seneca's verbs of taking (*abstulerit, diripuerint*) occur 1 time in 3.2 and 2 in 3.3.
  - **What is true:** the words of computing and the sum belong to 3.2. The questioning about amount runs into 3.3, where "how much … has taken away" returns with a second list, and 3.3 closes with a sum of its own, *intelleges te inmaturum mori* ("you will understand you are dying unripe"). That is why 3.3 now has two lines in the picture rather than a footnote. Its sum is not drawn.
  - The words in my classes are my choice. Another list would move the counts.
- **Not drawn: the challenger's other form.** It proposed setting the anchor's three phrases ("other people's errands, borrowed anxieties, postponement dressed as patience") beside 3.2, 3.3 and 3.5. It marked this as its own inference, and I tested it in the Latin. 3.5 does have postponement ("at fifty I shall retire …").
  - "Borrowed" is not in 3.3. Its four passions are the reader's own, not borrowed.
  - Chapter 2 also fits the page's phrases: ambition "hanging on other people's judgments" (*ex alienis iudiciis suspensa … ambitio*), and *inertia*.
  - So which passage the page's author had in mind cannot be told, and a piece built on the match would assert a guess.
- **Not drawn, on purpose: no biography.** The *creditor* in 3.2 is the man the old man owes; the passage says nothing of Seneca. The picture neither points at that nor steers away from it.
- **Words in the picture: 94**, which is over the round's fifty. 12 are Latin and 82 English (`reckoning-2-check.json`). The first version had 93, and the remake before its last fix had 80.
  - Cut: the opening Latin line and its gloss, the line "Seneca puts no numbers on these", and the source line.
  - Added: the two lines for 3.3, and a foot that says which Latin the picture follows, how Hermes reads *rex*, the variant *reus*, and that the English is this piece's. The second verdict asked for that attribution back, and the 14 words it costs are the ones that say whose words these are.
  - The nine items are kept whole.
- **Size.** About 1000 px wide at 1:1 (PNG 2000 × 1416 at 2x), in the Drafting Table inks. At phone width (about 375 px) the items are about 7 px high and the foot cannot be read; the red sum line still can.
- **House rules not met:** the word count, above.

**Leaking in:** none.

**Anchor:** "they spend it on things that were never theirs to spend it on"

**Made with:** Drawn SVG. By hand: `make2.py` reads `sources-2.json` and `hermes-3.txt`, draws the SVG, and rasterises the PNG through headless Chrome. `check_transcription.py` and `count_figure_2.py` run before it. No randomness; seed 0 is recorded for the bench.

**Not for the bundle:** `evidence/`, `hermes-3.txt`, `sources.json`, `sources-2.json`, `rule.md`, `rule-2.md` and both hash files, `figure-count.json`, `figure-count-2.json`, both check files, all five scripts, `jobs.json`, `provenance.json`, `challenge.md`, `lines-v1.md`, this file, and the first version's `reckoning.svg`/`.png`. Only `reckoning-2.png` (or `reckoning-2.svg`) travels.

**Offers for the page:**
1. **Seneca.md, Voice:** "no quoted sentence below is his own wording". No sentence of his is quoted below, or anywhere on the page; the quotes are in [[Seneca — speech]].
2. **Seneca — speech, item 1:** the line given as "the standard consensus translation … confirmed" is neither Basore's ("It is not that we have a short space of time, but that we waste much of it") nor Stewart's. Its edition is not named. The challenger's guess that it is Costa's Penguin wording is unchecked.
3. **Seneca.md, Voice:** Gummere and Campbell, the translators named, translated only the Letters. *On the Shortness of Life*, the page's first recommendation, is in neither.
4. **The challenger's offer, not checked by me:** "answered it directly, in *On the Happy Life*" may want a hedge.
