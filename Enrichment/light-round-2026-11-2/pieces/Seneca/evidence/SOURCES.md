# Evidence for the Seneca piece — what each file is, where it came from, when

All fetched 2026-11-30 by curl (no login), unless noted.

| file | from | what it shows |
|---|---|---|
| hermes-1905-leaf303.jpg … leaf307.jpg | https://archive.org/download/f1operaquaesuper01seneuoft/page/n302_w1400.jpg … n306 | Page images of L. Annaei Senecae Opera quae supersunt I.1, ed. Emil Hermes (Leipzig: Teubner, 1905), pp. 279–283. Leaf 303 = p. 279 (De Brev. 1.1–1.3, with the apparatus "perdimus ς perdidimus A"); leaf 306 = p. 282 (3.1–3.2 to "lis uxoria", apparatus on rex: "superior … patronus"); leaf 307 = p. 283 (3.2 end to 3.5). archive.org marks the item NOT_IN_COPYRIGHT. |
| hermes-1905-djvu-ocr.txt | https://archive.org/download/f1operaquaesuper01seneuoft/f1operaquaesuper01seneuoft_djvu.txt | archive.org's OCR of that volume; the second route for the hand transcription (check_transcription.py). |
| hermes-1905-page-numbers.json | …/f1operaquaesuper01seneuoft_page_numbers.json | leaf-to-page mapping used to find the leaves. |
| la-wikisource-de-brevitate-vitae.raw.txt | https://la.wikisource.org/w/index.php?title=De_brevitate_vitae&action=raw | A Latin text the page header credits to Basore's 1932 Loeb, sourced from Corpus Corporum. It reads "abstuleris" in 3.2 where Hermes prints "abstulerit"; whether that is Basore's reading was not checked against a scan. |
| thelatinlibrary-sen.brevita.html | https://www.thelatinlibrary.com/sen/sen.brevita.shtml | A third Latin text, edition not credited; reads "perdidimus" (the Ambrosian manuscript A, per Hermes) at 1.3 and "abstulerit" at 3.2. |
| thelatinlibrary-seneca.ep1.html | https://www.thelatinlibrary.com/sen/seneca.ep1.shtml | Letter 1, read for the money figure in the Letters; not drawn. |
| en-wikisource-basore-chapter-I.raw.txt, -chapter-III.raw.txt, -index.raw.txt | https://en.wikisource.org/w/index.php?title=On_the_shortness_of_life/Chapter_III&action=raw (and Chapter_I, the index) | Basore's 1932 Loeb English as transcribed on Wikisource. The transcription is not tied to a scan there, and no scan of the 1932 volume could be opened (below). Only one Basore phrase is used, in lines.md. |
| hathitrust-lccn-28016432-volumes.json | https://catalog.hathitrust.org/api/volumes/full/lccn/28016432.json | HathiTrust holds five copies of vol. 2 (1932); all are "ic", search-only. The search-inside page sits behind a bot check, so it was not used. |
| stanford-renewals-q-basore.json | https://exhibits.stanford.edu/copyrightrenewals/catalog.json?q=basore&per_page=50 | Stanford Copyright Renewal Database: 0 hits for "basore". |
| stanford-renewals-q-seneca-positive-control.json | …catalog.json?q=seneca&per_page=100 | Positive control for that search: "seneca" returns 15 renewals, Seneca's own works among them (e.g. R110517, a 1953 renewal of a Little Blue Book "Morals"), so a Seneca renewal would have shown. |
| archive-L254-upload-is-gummere-epistles-djvu.txt | archive.org item L254SenecaTheYoungerMoralEssaysIIConsolationsTranquillitiesDeBrevitateVitae | A user upload titled as Basore's Moral Essays II. Its OCR's title page and contents are Gummere's *Ad Lucilium Epistulae Morales* vol. II. It is mislabelled and was not used. |

## Added for the remake (2026-11-30)

| file | from | what it shows |
|---|---|---|
| gertz-1886-leaf353.jpg | https://archive.org/download/lannaeisenecaed00senegoog/page/n353_w1400.jpg (NOT_IN_COPYRIGHT) | Gertz, *L. Annaei Senecae Dialogorum libros XII* (Copenhagen, 1886), p. 309. The text prints "quantum re*us*" (the *-us* in italic). The apparatus reads: "12 reus nonn. D et multi edd., quod commendauerunt Stephanus et nuper Cornelissen coll. cap. 7, 7; rex A, quod primus recepit Gronouius." Line 10 reads: "duc A, i. e. computa, subduc". |
| stewart-1900-standardebooks-3.1-3.5-excerpt.txt | https://standardebooks.org/ebooks/seneca/dialogues/aubrey-stewart/text/single-page | Aubrey Stewart's 1900 Bohn translation of ch. 3, cut from the page: "how much on your king", "running up and down the city on business", "the diseases", "you have not lived as many years as you count". |
| hermes-1905-leaf306.jpg / leaf307.jpg, reread | (above) | Hermes's note on line 29 of p. 282, read whole: "rex A (i. e. superior, c. 2, 1, patronus) recte, memineris modo Hor. epist. I 7 et 18; nec obstare puto quod molestissimum clientis officium infra additur". It runs on at the foot of p. 283: "reus ς res Schultess". |
| gertz-1886-djvu-ocr.txt | https://archive.org/download/lannaeisenecaed00senegoog/lannaeisenecaed00senegoog_djvu.txt | archive.org's OCR of Gertz 1886. Its preface explains the sigla: "A = scriptura codicis Mediolanensis (Ambrosiani); D = cod. deter." Elsewhere the preface uses the letter D for all of the *codices deteriores* (the inferior manuscripts), which it does not name one by one. I read this in the OCR only, not on a page image. |
