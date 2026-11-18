#!/usr/bin/env python3
"""Fold Loudon's two CVs into the catalog: v3 → v4, plus the life lane and draft eras.

    python3 apply-cv.py            # writes ../catalog-draft-v4.json and life-and-eras.json

A CV line is Loudon's own dated record, so its date draws as `prov: cv` (sure, from his CV).
Where a CV line matches a swept folder, the folder becomes a holding of the work: its path
joins `src`, its file span goes into the note, and the separate folder entry is folded away.
The match itself is the steward's reading, and every merged note says so.
"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
V3 = os.path.join(HERE, "..", "catalog-draft-v3.json")
V4 = os.path.join(HERE, "..", "catalog-draft-v4.json")
LIFE = os.path.join(HERE, "life-and-eras.json")
CV = "Loudon's CV"

W = json.load(open(V3))
by = {w["id"]: w for w in W}

def work(id, title, kind, when, note, fold=(), extra_src=(), threads=()):
    """A CV work. `fold` are catalog ids whose folders become its holdings."""
    srcs, spans = [], []
    for f in fold:
        old = by.pop(f)
        srcs.append(old["src"])
        spans.append(f"{old['src'].split('/')[-1]} files {old['when'].lstrip('~')}")
        threads = list(threads) + old.get("threads", [])
    srcs += list(extra_src)
    n = note
    if spans:
        n += " Folders read as this work by the steward: " + "; ".join(spans) + "."
    w = {"id": id, "title": title, "kind": kind, "when": when, "prov": "cv",
         "src": "; ".join([CV] + srcs), "note": n}
    if threads:
        w["threads"] = list(threads)
    by[id] = w

def amend(id, **kv):
    w = by[id]
    note = kv.pop("note_add", None)
    w.update(kv)
    if note:
        w["note"] = (w.get("note", "") + " " + note).strip()

# ── Courses he authored ──────────────────────────────────────────────────────
work("cv-adv-prod-ableton", "Advanced Production with Ableton Live (Berklee Online)", "course", "2009",
     "Course author, per the CV. The AdvAbleton folder may be a later revision.", fold=["adv-ableton"])
work("cv-cw461", "CW461 Advanced Electronic Music Production", "course", "2010",
     "Course author, for Contemporary Writing and Production. Answers what the “461” folder is.",
     fold=["class-folder-461"])
work("cv-cpems", "Composing and Producing in Electronic Music Styles (Berklee Online)", "course", "2011",
     "Course author. CPEMS is this course's initials.", fold=["cpems"])
work("cv-cpem2", "Composing and Producing Electronic Music 2 (Berklee Online)", "course", "2013",
     "Course author. CPEM is Composing and Producing Electronic Music; he also facilitates parts 1 and 2.",
     threads=[{"to": "cpem2", "why": "the course he wrote in 2013, revised 2021–2024"}])
work("cv-imp-mooc", "Introduction to Music Production (MOOC)", "course", "2014",
     "Course author, per the CV. The folder's files are early 2013, so it was made a year before the date the CV gives.",
     fold=["coursera"])
work("cv-synth-coursera", "Creating Synthesizer Sounds for Electronic Music (Coursera MOOC)", "course", "2015",
     "Course author, per the CV.")
work("cv-kontakt-kadenze", "Sampling in Kontakt (Kadenze MOOC)", "course", "2016",
     "Course author. The folder's files dated 2022 were a re-touch; the CV puts the course in 2016.",
     fold=["kontakt-mooc-on-kadenze"])
work("cv-synth-kadenze", "Creating Synthesizer Sounds (Kadenze MOOC)", "course", "2017",
     "Course author. The Kadenze Synthesis folder runs 2016-01 to 2017-09.",
     extra_src=["Dropbox/_CLASSES/_Online/Kadenze Synthesis"])
work("cv-alt-intro", "Ableton Live Techniques: Introduction (Berklee Online)", "course", "2017",
     "Course author. ALT is Ableton Live Techniques.",
     threads=[{"to": "alt-fund", "why": "the course he wrote in 2017, revised 2024"}])
work("cv-alt-sampling", "Ableton Live Techniques: Sampling (Berklee Online)", "course", "2017",
     "Course author.", fold=["alt-sampling", "sampling-alt-online"])
work("cv-bass-lab", "The Self-Producing Bassist: Bass Lab", "course", "2017",
     "Course author, for the Berklee Bass department.")
work("cv-alt-synth-dsp", "Ableton Live Techniques: Synthesis and DSP (Berklee Online)", "course", "2018",
     "Course author.", fold=["live-synthesis"],
     threads=[{"to": "alt-dsp", "why": "the course he wrote in 2018, revised 2025"}])
work("cv-alt-nonlin", "Ableton Live Techniques: Nonlinear Composition (Berklee Online)", "course", "2018",
     "Course author.", fold=["non-lin", "non-linear-alt-online"])
work("cv-imp-4wk", "Introduction to Music Production, four-week instructor-led (Berklee Online)", "course", "2018",
     "Course author. Is the BIM MOOC folder (2018-05) this course?")
work("cv-massy", "Creative Recording Techniques, with Sylvia Massy", "course", "2018",
     "Course author, with Sylvia Massy.")

# ── Creative work ────────────────────────────────────────────────────────────
work("cv-buchla", "Portrait of Buchla (installation, Forward Fest)", "performance", "2011",
     "Installation, presented at Forward Fest. The Buchla folders' files are 2012-02, after the show; are they its material or what came after?",
     fold=["buchla"])
work("cv-nonduo", "NonDuo", "performance", "2010..",
     "A duo: Loudon and Raleigh Green, guitar player and graphic artist (Loudon, 2026-11-17). Performing from 2010, “actively” on both CVs. Not playing now, but could again (Loudon, 2026-11-17); when did they last play? Raleigh is a collaborator to interview later.",
     extra_src=["Dropbox/_PERSONAL/NonDuo", "Dropbox/_PERSONAL/NonDuo Prism IMG files"])
work("cv-3times", "3 Times (HDR time-lapse slow-walk film)", "recording", "2012",
     "A film, per the CV. No folder found by name yet.")
work("cv-electric-hustle", "Electric Hustle (an interactive juggler)", "instrument", "2013",
     "Per the CV. No folder found by name yet.")
work("cv-rashomon", "Rashomon RMX, and an ArtCade game", "tool", "2014",
     "Per the CV. No folder found by name yet.")
work("cv-ewao", "Every When at Once (a space opera)", "performance", "2015",
     "Producer, director and composer. EWAO is this work's initials. There is a 2024 zip of a v2.",
     fold=["ewao-bpc-files"], extra_src=["Dropbox/_PERSONAL/Emerson/EveryWhenAtOnceDrafts",
                                         "Dropbox/_PERSONAL/_Projects Current/EWAO v2 Files-20240902T234749Z-001.zip"])
work("cv-muse-moros", "Muse and Moros (Culture Clash)", "performance", "2015",
     "Sound design and laptop performance.", extra_src=["Dropbox/_PERSONAL/_Projects Archive/CultureClash"])
work("cv-crown-gamma", "Crown of Gamma (film score and mix)", "recording", "2015",
     "Sound mixing and composition for the film. No folder found by name yet.")
work("cv-reel", "The REEL, a wireless crowdsurfing keyboard for Mike Gordon", "instrument", "2016",
     "Designed and deployed, per the later CV. The MG Reel folders run from late 2013 to 2017.",
     fold=["the-reel"], extra_src=["Dropbox/_PERSONAL/MG Reel"])

# ── Writing and the video series ─────────────────────────────────────────────
work("cv-meta-seq", "“Meta Sequencing in Ableton Live,” Computer Music", "writing", "2010", "Magazine article.")
work("cv-adv-looping", "“Advanced Looping in Ableton Live,” Keyboard", "writing", "2010", "Magazine article.")
work("cv-videos", "Educational videos, with Ableton, Roland, FXpansion, Native Instruments and UVI", "course", "2012..",
     "Over fifty, per the CV. Which ones survive, and where are they published?",
     fold=["fxpansion", "ableton-videos-2012"])

# ── What the CV settles about entries that stay ──────────────────────────────
amend("emerson", when="2012..2015", prov="cv", src=CV + "; " + by["emerson"]["src"],
      note="MFA in Media Art, 2012–2015, per the CV; a terminal degree. Excellence in Media Art award, 2014.")
amend("berklee", when="1997..", prov="cv", src=CV + "; " + by["berklee"]["src"],
      note="Student 1997–2001, support desk 2001–2005/06, part-time faculty from 2006, full-time 2015 until his 2020 move to NYC, BerkleeNYC program director from 2020 to 2025 (the program renamed Live Music Production and Design, LMPD); still teaching at Berklee Online. The life lane draws each role.")
amend("great-american-songbook-2018", note_add="GAS is the Great American Songbook show, produced with the Yo-Team (CV: 2017–2020).")
amend("queen-showcase", note_add="A Singer Showcase, produced with the Yo-Team (CV: 2017–2020).")
amend("concerts-2019", note_add="Yo-Team years, per the CV.")
amend("commencement-2019", note_add="A Commencement concert, produced with the Yo-Team (CV: 2017–2020).")
amend("synthesis-mooc", note_add="Two synthesis MOOCs are on the CV: Coursera 2015 and Kadenze 2017. Which is this folder?")
amend("bim-mooc", note_add="Is this the 2018 four-week Introduction to Music Production?")
amend("technoirganic", title="Technoirganic (NonDuo)", note_add="A NonDuo piece, Raleigh Green and Loudon (Loudon, 2026-11-17); the folder is “RalandLdon_Technoirganic”. The date is still a file-date guess.")
amend("alt-fund", note_add="ALT is Ableton Live Techniques (CV).")
amend("alt-dsp", note_add="ALT is Ableton Live Techniques (CV).")

out = list(by.values())
json.dump(out, open(V4, "w"), ensure_ascii=False, indent=1)

# ── The life lane: roles, awards, and the draft eras ─────────────────────────
life = {
  "roles": [
    {"t": "Berklee, BM — Contemporary Writing & Production and Bass Performance", "when": "1997..2001"},
    {"t": "DayJams — live sound and recording engineer", "when": "1999"},
    {"t": "Berklee — Distributed Support Representative", "when": "2001..2005", "note": "2001–2005 on the 2015 CV, 2001–2006 on the later one"},
    {"t": "Private instructor and technical consultant", "when": "2004.."},
    {"t": "Berklee — Assistant Professor, part-time", "when": "2006..2013"},
    {"t": "Berklee Online — facilitator, still teaching", "when": "2008..", "note": "Loudon, 2026-11-17: he still teaches at Berklee Online."},
    {"t": "Emerson — MFA in Media Art", "when": "2012..2015"},
    {"t": "Berklee — Associate Professor, part-time", "when": "2013..2015"},
    {"t": "Berklee — Associate Professor, full-time (Boston)", "when": "2015..2020", "note": "Loudon, 2026-11-17: it ended when he moved to NYC for BerkleeNYC."},
    {"t": "Berklee Yo-Team — GAS, Singer Showcase, Commencement", "when": "2017..2020"},
    {"t": "BerkleeNYC — Program Director, Live Experience Design, renamed Live Music Production and Design (LMPD)", "when": "2020..2025", "note": "Loudon, 2026-11-17: the program was renamed LMPD (Live Music Production and Design); he stepped down in 2025."},
  ],
  "marks": [
    {"t": "Born", "when": "1979", "note": "Loudon, 2026-11-17. The public line shows the year only."},
    {"t": "Apple Help Desk and Logic Pro certifications", "when": "2006"},
    {"t": "Ableton Certified Trainer", "when": "2009", "note": "2009 on the 2015 CV, 2018 on the later one"},
    {"t": "UPCEA Excellence in Online Education", "when": "2013"},
    {"t": "Emerson Excellence in Media Art", "when": "2014"},
    {"t": "Don Wilkins Award, curriculum development", "when": "2018"},
  ],
  "eras_status": "draft by the steward from the CV's own breaks; the names are placeholders for Loudon's",
  "eras": [
    {"name": "Childhood — left empty, by his choice", "when": "1979..1997"},
    {"name": "Student", "when": "1997..2001"},
    {"name": "The support desk, and the first lessons", "when": "2001..2006"},
    {"name": "Part-time professor: Ableton and online", "when": "2006..2012"},
    {"name": "Emerson: media art", "when": "2012..2015"},
    {"name": "Full-time: MOOCs, ALT, the Yo-Team", "when": "2015..2020"},
    {"name": "BerkleeNYC: live experience", "when": "2020..2025"},
    {"name": "After BerkleeNYC, to the palace", "when": "2025.."},
  ],
}
json.dump(life, open(LIFE, "w"), ensure_ascii=False, indent=1)

from collections import Counter
print(f"v3 {len(W)} → v4 {len(out)} works ·", dict(Counter(w["prov"] for w in out)))
