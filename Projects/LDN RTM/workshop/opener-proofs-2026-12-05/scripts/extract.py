"""Find the device screenshot of a manual section and save it.

Usage: python3 -I extract.py <num> <title> <pdf_page 1-based> <pages> <outdir>
The PDF shares image resources across pages, so get_images() lists hundreds;
get_image_info(xrefs=True) lists only the images actually drawn on a page.
The device screenshot is taken to be the first image drawn in the section
(top of the first page that has one), which is how the manual opens each device.
"""
import json, os, sys, time
import fitz

PDF = os.path.expanduser("~/Downloads/Live 12 manual 2026-10-01/live12-manual-en.pdf")


def section_images(doc, first, pages):
    found = []
    for pn in range(first, first + max(1, pages)):
        page = doc[pn - 1]
        if not page.get_image_info():                 # instant; xrefs=True costs ~15 s a page here
            continue
        for i in sorted(page.get_image_info(xrefs=True), key=lambda i: i["bbox"][1]):
            if i["xref"]:
                found.append((pn, i))
        if found:                                     # the device opens the section: stop at its page
            break
    return found


def save(doc, xref, path):
    pix = fitz.Pixmap(doc, xref)
    if pix.alpha or (pix.colorspace and pix.colorspace.n > 3):
        pix = fitz.Pixmap(fitz.csRGB, pix)
    smask = doc.xref_get_key(xref, "SMask")
    if smask[0] == "xref":                      # carry the soft mask as alpha
        m = fitz.Pixmap(doc, int(smask[1].split()[0]))
        if (m.width, m.height) == (pix.width, pix.height):
            pix = fitz.Pixmap(pix, m)
    pix.save(path)
    return pix.width, pix.height


if __name__ == "__main__":
    num, title, first, pages, out = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
    t0 = time.time()
    doc = fitz.open(PDF)
    imgs = section_images(doc, first, pages)
    rep = {"num": num, "title": title, "pdf_page": first, "pages": pages,
           "drawn": [{"page": pn, "xref": i["xref"], "px": [i["width"], i["height"]],
                      "bbox_pt": [round(v, 1) for v in i["bbox"]]} for pn, i in imgs]}
    if not imgs:
        rep["status"] = "no image drawn on the section's pages"
    else:
        pn, pick = imgs[0]
        slug = title.lower().replace(" ", "-")
        path = os.path.join(out, f"{num}-{slug}.png")
        w, h = save(doc, pick["xref"], path)
        page_text = doc[pn - 1].get_text()
        rep.update(status="ok", picked={"page": pn, "xref": pick["xref"], "px": [w, h], "file": path},
                   title_on_page=title.lower() in page_text.lower())
    rep["seconds"] = round(time.time() - t0, 2)
    print(json.dumps(rep))
