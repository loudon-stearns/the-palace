# Lao Tzu: one character, three times

**Title:** One character, three times

**Caption:** In the line this page keeps quoting, the Way and the telling are one Chinese character, 道, written three times in six. Each of these four translations makes a choice. To keep one word all through, Chalmers coins a verb and Carus calls the Way "Reason". To keep the name Tao, Legge and this page's own wording let the middle word split off. The moment you name it you've traded it for a pointer, and the translation has made the trade before the reader arrives.

**What is real and what is a choice**
- Real: the six characters are the received text (the Wang Bi recension) of chapter 1, 道可道，非常道. I checked them in two printings: the Wang Bi text as transcribed on Chinese Wikisource, and the Chinese text Carus printed in 1898, where he gives all three 道 the same index number, 867. It is not the Mawangdui silk manuscripts, older copies whose wording of this line I did not check; nothing from them is drawn.
- Real: every English word is checked by eye in a page image of the edition named, not in OCR alone. Chalmers 1868, p. 1: "The tau (reason) which can be tau-ed (reasoned) is not the Eternal Tau (Reason)." Legge 1891 (Sacred Books of the East XXXIX): "The Tâo that can be trodden is not the enduring and unchanging Tâo." Carus 1898: "The Reason that can be reasoned is not the eternal Reason." The scans are in `evidence/`.
- Choice: which translations. Three are nineteenth-century and public domain, chosen because each can be quoted whole and checked in a scan. The fourth is the page's own wording, which the page does not credit. It is not a sample of all translations, and modern ones are left out.
- Choice: only the three words that render 道 are drawn. The rest of each line ("that can be", "is not the", "enduring and unchanging") is left out, so the columns under 可, 非 and 常 are empty by design, not because those characters went untranslated. Legge's third word is drawn as "Tâo", though his line says "enduring and unchanging Tâo".
- Choice: Chalmers's parenthesised glosses are left out under his first and third words, "(reason)" and "(Reason)". Only the middle one, "(reasoned)", is kept, small, because it shows that even his coined verb needed a pointer beside it.
- Choice: Carus prints his first word in capitals, "THE REASON", as the opening of the book. It is drawn as "Reason".
- Choice: the two groups and their labels, "one word throughout" and "Tao kept, middle split", are my reading of the four lines, not the translators' words.
- Choice, and a translation of my own: the subtitle gloss, "a way, a road; as a verb, to say". It comes from the Unicode Unihan database (U+9053: "path, road, street; method, way") and Wiktionary's entry for 道 ("(literary) to say; to speak; to tell"). It leaves out other senses. Legge's "trodden" leans on "road" and Carus's "reasoned" on "Reason", so neither is "to say".
- Choice: the pinyin under each character is the modern Mandarin reading (Unihan kMandarin). It is not how the line sounded when it was written.
- Choice: the characters are drawn from Songti TC Regular (macOS). `make.py` checks that all six are in the font and have outlines, that the three 道 outlines are identical, and, in the PNG itself, that the three 道 render alike (mean difference 0.0) and unlike 可, 非 and 常 (56 to 68). No glyph is missing (`lao-tzu-check.json`).
- Choice: red marks only the three 道 and the bracket that joins them. It is the claim, and the first thing the eye should land on.
- Not on the page: that 道 is both the Way and the telling, and the four-way comparison. The page says "the Tao that can be told is not the eternal Tao" and recommends comparing translations ("the differences *are* the lesson"); this piece is my demonstration of both. The caption's "the moment you name it you've traded it for a pointer" is the page's own.
- At phone width (about 360 px) the characters stay legible; the translators' names and words become small (18 px type shown at about 6.5 px).

**Leaking in:** none. Like Water, the linked neighbour, carries its own reading of chapter 8 and a downhill-drops picture; nothing was borrowed from either.

**Anchor:** "the moment you name it you've traded it for a pointer"

**Made with:** Drawn SVG; by hand, `make.py` (fontTools for the glyph outlines, Pillow for the checks) draws the SVG from `sources.json` and rasterises the PNG through headless Chrome.

**Not for the bundle:** `evidence/` (the page images and the Wikisource transcription, kept so the words can be rechecked), `sources.json`, `lao-tzu-check.json` and `make.py` stay in the workshop. Only `lao-tzu.png` and the "What is real" lines travel.
