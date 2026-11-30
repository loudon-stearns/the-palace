"""Makes evidence-lines.png: the four printed lines cut from the kept scans and stacked, for a challenger's eye.
Workshop only; not part of the piece. Run from this folder: python3 crop.py"""
from PIL import Image

crops = [("chalmers-1868-p1-leaf0025.jpg", (230, 1130, 1110, 1250)),
         ("legge-1891-leaf0075.jpg", (360, 1480, 2640, 1700)),
         ("carus-1898-translation-leaf0107.jpg", (60, 600, 920, 710)),
         ("carus-1898-gloss-leaf0157.jpg", (95, 1340, 460, 1590))]
ims = []
for f, box in crops:
    im = Image.open(f).convert("L").crop(box)
    ims.append(im.resize((900, round(im.height * 900 / im.width))))
out = Image.new("L", (900, sum(i.height for i in ims) + 10 * len(ims)), 255)
y = 0
for i in ims:
    out.paste(i, (0, y)); y += i.height + 10
out.save("evidence-lines.png")
print(out.size)
