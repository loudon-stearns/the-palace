"""Compare the hand transcription hermes-3.txt with archive.org's OCR of the same pages, word by word.
Prints every disagreement. Run: python3 -I check_transcription.py"""
import re, difflib, pathlib, json
here = pathlib.Path(__file__).parent
mine = " ".join(l.split("|",1)[1] for l in (here/"hermes-3.txt").read_text().splitlines() if "|" in l and not l.startswith("#"))
ocr = re.sub(r"[ \t]+", " ", (here/"evidence/hermes-1905-djvu-ocr.txt").read_text())
a = ocr.find("III. Omnia licet"); b = ocr.find("perduxerunt", a) + len("perduxerunt")
assert a > 0 and b > a, "OCR anchors not found"
seg = ocr[a:b]
# drop footnote apparatus blocks and running heads/line numbers crudely: keep only lowercase latin-ish words
seg = re.sub(r"-\s*\n\s*", "", seg)
def words(s): return [w.lower().replace("v","u").replace("j","i") for w in re.findall(r"[A-Za-z]+", s)]
W1, W2 = words(mine), words(seg)
sm = difflib.SequenceMatcher(a=W1, b=W2, autojunk=False)
out = []
for op,i1,i2,j1,j2 in sm.get_opcodes():
    if op != "equal": out.append((op, " ".join(W1[i1:i2]), " ".join(W2[j1:j2])[:200]))
print("my words:", len(W1), "ocr words in span:", len(W2), "matching words:", sum(t.size for t in sm.get_matching_blocks()))
for o in out: print(o)
