---
title: "Tuning the Partials — Context"
born: 2026-11-25
links:
  - target: "[[Tuning the Partials]]"
    type: connects-to
    label: context-of
forward_vector: "I hold where every claim on Tuning the Partials came from, what was cut or left unconfirmed, and why the page is shaped as it is, so the next worker can change it without redoing the research. I grow when its shape changes."
---

# Tuning the Partials — Context

[[Tuning the Partials]] was deposited as D-2026-11-19-TUNEPARTIALS. It came from the Daily Page's sit on [[Dispersion Table]], which was dealt on 2026-11-16 (`_ops/daily-page/visits.jsonl`). Loudon's line was said on 2026-11-19. Loudon approved the map with "Approve the map". The Concierge drafted the page on 2026-11-25 in its own worktree, branch `deposit/tuning-the-partials`, made from main at `b0e493f0`. Two cold reads checked the draft, and their fixes are in.

## Why it is shaped this way

- **A new page, not a fold.** No page in the palace was about tuning partials toward a target. [[Categorizing Inharmonicity]] (concept, mature, 10 in) sorts the ways a series breaks. Its "Inverse design" question (`Projects/Categorizing Inharmonicity.md:277`) is about analysis: infer the type from a recording. [[Harmonicity and Inharmonicity]] (17 in) is framed by coupling, [[Piano String Inharmonicity]] by one object, and [[Bessel Functions in Synthesis]] is wrong about bells. The craft spans many objects and three goals, and none of the four could take it without bending its own frame. (In-degrees are from the map built 2026-11-18.)
- **The name.** "Modal tuning" collides with musical modes, so the page says partials.
- **One section per standard.** Each standard section gives the raw object's ratios, the target ratios and the tool that moves them. That is so [[Enrichment]] can commission one face per section, each going from the raw sound through one knob to the ideal end, and each able to test its section's claim. No figure is in the body yet, by the map's decision.
- **Placed, not locked.** This rests on `Harmonicity and Inharmonicity.md:51`, which names bowed strings, voices and reeds as self-sustained and cites Fletcher 1978. That paper treats sustained-tone instruments, wind and bowed strings, as a nonlinear source driving a nearly harmonic resonator. Brass is a wind instrument whose lips are the source. The page narrows the claim to wind instruments. The brass sources below support the resonances being aligned. I could not read Fletcher's scan to confirm it names lip valves by that word.
- **Goal two names damping as well as moving.** The cold reader saw that the bridge and the tower contradicted "away from a force": neither mode was moved. A second read added that the two are damped in different ways. The bridge's sideways sway is drained by viscous dampers, which are not tuned. Taipei 101's pendulum is tuned onto the tower's sway. Rooms were dropped from this goal; they stay in Outside music, where a room's proportions spread its modes.
- **No `contradicts` link.** Calling a bell a membrane with Bessel-zero partials is a factual error, not a productive tension. It sits at `Projects/Bessel Functions in Synthesis.md:64` and `:80`, `Projects/Categorizing Inharmonicity.md:48` and `:204`, `Projects/Inharmonic Wavetable Synthesis.md:236` and `Projects/Portamento and Physical Pitch Modeling.md:262`. Open offers already stand on two of those rich faces: Bessel's challenge item 6 (`Bessel Functions in Synthesis — rich — challenge.md:83`) and Inharmonic Wavetable Synthesis's challenge item 5 (`:128–132`). This page states the shell physics plainly and leaves each fix to its own page's rite.
- **Palace numbers used, and one not used.**
  - **Not used:** the 1 : 1.135 : 1.451 : 2.178 bell. It is `Projects/Inharmonic Wavetable Synthesis/trajectory-library/bell-brooklyn-C6.wtb.json`, made from Ableton's "Bell Brooklyn C5.aif", described as a "small struck bell". It is rank-filed against the lowest strong mode, not the prime. It is not a church bell and its tuning is unknown, so it says nothing about an untuned casting. It is kept here, out of the page.
  - **The marimba** 1 : 4.009 : 10.52 is from `Projects/Inharmonic Wavetable Synthesis/trajectory-library/marimba-C3.wtb.json`, made from Ableton's "Marimba Maple C2.aif". Its `mode_ratios` are 1.0, 2.5045, 3.0061, 4.0086, 10.524. The page names the modes near 2.5 and 3.0 and does not say what they are.
  - **The membrane** 1 : 1.59 : 2.14 : 2.30 is from `Projects/Quantum Synthesizer/proofs/drum-paragraph — draft.md:30`. It agrees with the John D. Cook source below.
  - **The Floquet glockenspiel target** is from `Projects/Floquet Time-Modulated Loops/inverse/Working Backward — first proof.md:29`.

## Sources, and what each confirmed

**Bells**
- [Wikipedia, Strike tone](https://en.wikipedia.org/wiki/Strike_tone). Ideal ratios to the prime: hum 0.5, prime 1, tierce 1.2, quint 1.5, nominal 2, then 2.5, 2.667, 3, 4 and higher. The strike note is set mainly by the octave, upper fifth and upper octave.
- [Wikipedia, Bell](https://en.wikipedia.org/wiki/Bell). The bell is clamped on a rotating table and a cutter removes metal from chosen parts, iteratively, to change chosen partials.
- [Hibbert, the upper partials of bells](https://www.hibberts.co.uk/the-upper-partials-of-bells/). Hum, prime and quint can be controlled independently of the octave nominal; the tierce cannot be significantly changed on the tuning machine. Thinning near the soundbow sharpens the octave nominal. The superquint is the fifth above the nominal, and the octave nominal is the octave above it.
- [Hibbert, the musical sound quality of church bells](https://www.hibberts.co.uk/the-musical-sound-quality-of-church-bells/). The tierce is set by the shape, especially the soundbow. Old-style tuning often has a sharp hum and a flat prime. The ear's limit is about ten cents, and carillons need more accuracy.
- [Hibbert, a history of Taylors in bell sounds](https://www.hibberts.co.uk/a-history-of-taylors-in-bell-sounds/). Background on Taylor's true-harmonic tuning from 1896. It is not used on the page.

**Marimba and xylophone**
- [Rochester PHY103 notes, bars and bells](https://www.pas.rochester.edu/~sybenzvi/courses/phy103/2015f/phy103_bars_and_bells.pdf). A free bar's second and third modes are at 2.756 and 5.404 times the first. Read as a search summary; the PDF was not opened.
- [BYU, free-free rods](https://physics.byu.edu/docs/publication/1553). The eigenvalues give 1, 2.76, 5.40 and 8.93. Read as a search summary; the page was not opened. A cold reader could not open either source (no text layer), so the free-bar numbers rest on these two summaries, which agree with each other and with the slide deck's 2.758 / 5.405.
- [Yamaha, the structure of the marimba](https://www.yamaha.com/en/musical_instrument_guide/marimba/mechanism/mechanism003.html). The marimba targets 4× and 10×.
- [HyperPhysics, xylophone and marimba](https://hyperphysics.gsu.edu/hbase/Music/xylo.html). The xylophone's first overtone goes to the third harmonic, with a shallower cut.
- [Building a xylophone, part 2](https://medium.com/@kas493/building-a-xylophone-part-2-xylo-brations-5f831a4c2b37). Removing material from the centre lowers the fundamental, because stiffness falls more than mass.

**Steel pan**
- [Hansen and Rossing, the Caribbean steelpan](https://www.hangblog.org/pdf/hansen_rossing_the-caribbean-steelpan-and-some-offsprings.pdf) and the [MRS Bulletin article](https://cambridge.org/core/journals/mrs-bulletin/article/caribbean-steel-pan-tuning-and-mode-studies/F7E1D752EAF17463DC1C0A7C713C8134). The fundamental and octave are tuned first, and the third mode goes to the twelfth or the double octave. The mellow/bright difference comes from one source. The hammering method was taken from search summaries; I did not open the full texts.

**Tabla**
- [Raman and Kumar, "Musical Drums with Harmonic Overtones", *Nature* 104, 500 (1920)](https://ui.adsabs.harvard.edu/abs/1920Natur.104..500R/abstract). Five harmonics counting the fundamental. The load is of decreasing density from the centre, of finely divided iron, with a ring-shaped second membrane at the margin.
- [Raman, "The Indian musical drums", *Proc. Indian Acad. Sci.* 1, 179–188 (1934)](https://link.springer.com/article/10.1007/BF03035705). One popular article dates it 1935; the Springer record says 1934.
- [Harmonic and timbre analysis of tabla strokes](https://arxiv.org/pdf/1510.04880). Raman's harmonic model is an approximation.

**Timpani**
- [HyperPhysics, the timpani](https://hyperphysics.gsu.edu/hbase/Music/timpani.html). Benade's measurement on Cloyd Duff's drum tuned to C3: 1.00, 1.504, 1.742, 2.00, 2.245, 2.494 and so on, beside a theory column of 1.00, 1.35, 1.67, 1.99, 2.30, 2.61. It names the principal, fifth and octave (P, Q, S) but gives no (m,n) labels, and its table pairs the two columns by order only. Measured against C2, the series runs 2, 3, 4, 5. The fundamental is highly damped and not used. The page takes Benade's measured 1 : 1.504 : 2.00 from here, not the mode assignment.
- [Purdue dissertation, mathematical modeling of the orchestral timpani](https://docs.lib.purdue.edu/dissertations/AAI8825522). Air loading and kettle shape set the modal ratios near 2 : 3 : 4 : 5.
- [Mills, NIU thesis](https://huskiecommons.lib.niu.edu/allgraduate-thesesdissertations/6350). The air's mass loading is the dominant shift.
- [Durham thesis](https://etheses.durham.ac.uk/id/eprint/5633/1/5633_3049.PDF). The literature disagrees about the air's effect. Its abstract says air loading moves the radial-only modes, (m,1), toward harmonic and damps the fundamental. Read as a search summary of the abstract, not the full text.

**Brass**
- [HyperPhysics, producing a harmonic sequence with a trumpet](https://hyperphysics.gsu.edu/hbase/Music/brassa.html). The bell raises the lower resonances, the lowest most. The mouthpiece lowers the higher ones. The pedal tone is not a resonance of the air column. With the lips at the pedal frequency, "all the harmonics above it contribute and produce a tone at this pedal tone pitch".
- [Hamilton College course notes](https://physerver.hamilton.edu/courses/Fall13/Phy175/ClassNotes/Class18_F13Brass2.pdf). The modes come out nearly harmonic, except the lowest.
- [Acoustics Today, Winter 2016](https://acousticstoday.org/issues/2016AT/2016Winter/files/basic-html/page35.html). Bell design is still more art than science.
- [Fletcher, "Mode locking in nonlinearly excited inharmonic musical oscillators", *JASA* 64(6), 1566 (1978)](https://www.phys.unsw.edu.au/music/people/publications/Fletcher1978.pdf). Sustained-tone instruments, wind and bowed strings, lock nearly harmonic modes to an exact series. Locking is likelier when the modes are near harmonic, the amplitudes large and the drive strongly nonlinear. Read from the abstract and introduction as a search reported them; the PDF itself is a scan I could not read.

**Piano**
- [Wikipedia, piano acoustics](https://en.wikipedia.org/wiki/Piano_acoustics). Matching the lowest common partial stretches an octave a little, and higher pairs stretch it more.
- [UBC, the Railsback curve](https://wiki.ubc.ca/Course:Phys341_2020/Railsback_curve). Railsback's measurements of pianos tuned by ear, 1930s.

**Gamelan**
- [Wikipedia, Ombak](https://en.wikipedia.org/wiki/Ombak) and [BYU, acoustics of the Balinese gamelan](https://physics.byu.edu/faculty/gee/gamelan). Pairs tuned a few hertz apart, and the beating is intended.
- [Hearon and Van Troyer](https://econtact.ca/10_3/hearon_troyer_gamelan.html). Beat rates vary.
- [Smith, Salukat](https://gamelan.org/wp-content/uploads/2025/07/smith_salukat.pdf). Pairing is not universal.

**Outside music**
- [Wikipedia, Millennium Bridge](https://en.wikipedia.org/wiki/Millennium_Bridge,_London). Opened 10 June 2000, closed 12 June, reopened 22 February 2002. Thirty-seven viscous fluid dampers dissipate the energy of the sway, the sideways sway among it. Fifty-two tuned mass dampers control vertical movement. A stiffer deck "was not feasible as it would greatly change its appearance." The page's sentence on the sideways sway rests on the viscous dampers. The finer split by motion (chevron dampers for lateral, others lateral, vertical and torsional) comes from the cold reader's reading of the article; my fetch returned only the counts and the vertical role of the tuned dampers.
- [Wikipedia, synchronous lateral excitation](https://en.wikipedia.org/wiki/Synchronous_lateral_excitation).
- [Guinness, largest tuned mass damper](https://www.guinnessworldrecords.com/world-records/774616-largest-tuned-mass-damper) and the [Business Insider report](https://businessinsider.nl/this-660-ton-pendulum-protects-taiwans-tallest-skyscraper-from-earthquakes/). Taipei 101, 660 tonnes.
- [Duong, Murphy and Kazerounian, guided tuning of turbine blades](https://core.ac.uk/download/357347733.pdf) and the [NATO STO lecture notes](https://www.sto.nato.int/publications/STO%20Educational%20Notes/RTO-EN-AVT-207/EN-AVT-207-06.pdf). The Campbell diagram, and tuning the first three or four modes away from low engine orders.
- [Salford, room sizing for studios](https://hub.salford.ac.uk/sirc-acoustics/?p=592). The Bolt area, and whether it helps.
- [Koch et al. 2007, arXiv cond-mat/0703002](https://arxiv.org/abs/cond-mat/0703002). The transmon needs enough anharmonicity for selective control.
- [Joliveau, Smith and Wolfe, *Nature* 427, 116 (2004)](https://www.nature.com/articles/427116a.pdf). Sopranos tune R1 to f0 near the top of their range.
- [Hutchins, ASA 1994 abstract](https://auditory.org/asamtgs/asa94mit/3pMU/3pMU9.html). Plate modes 2 and 5 tuned to octaves, on three violas.
- [Gonzalez et al., *JASA* 2021, free-plate eigenfrequency optimisation](https://re.public.polimi.it/bitstream/11311/1183562/1/JASA_EigenfreqOptimization.pdf). The datasets behind the mode 2 and 5 ratio are small, and it is unclear the ratio survives in the assembled instrument. Read only as a search summary.

## Lost branches

- **Frequency combs.** The draft had a bullet on optical frequency combs: chirped mirrors give an octave-wide laser cavity a controlled dispersion, and John Hall and Theodor Hänsch shared half of the 2005 Nobel Prize in Physics. The cold reader saw that the bullet never said why it was here. A comb's teeth are evenly spaced by mode-locking, not by tuning each mode, and no source said the dispersion control places the teeth. Cut from the page. If someone finds the real link, it probably runs through [[Dispersion]], not this page. Sources: [Nobel Prize in Physics 2005](https://www.nobelprize.org/prizes/physics/2005/9807-the-nobel-prize-in-physics-2005-2005-6/), [IntechOpen, chirped mirrors](https://intechopen.com/chapters/8434), [Kärtner et al.](https://searchworks.jioinstitute.edu.in/articles/edo__ejs18657222).
- **The violin's later doubt.** The draft said "later work has questioned" plate tuning. The only peer-reviewed source found (Gonzalez et al. 2021) says the evidence is thin, not that it was refuted, and I read only a summary of it. The page now says only that Hutchins promoted the practice.
- **Biography.** The draft's Origin said what Loudon has and hasn't practised. Cut. The page keeps only his quoted line and what he asked for.

## Cut, or left unconfirmed

- **Bells cut "from the inside".** The map's draft said founders turn metal from the inside of the profile. Only a 1934 newspaper says so, and it would not open. The page says "from chosen parts" instead.
- **An untuned bell's ratios.** No source found. The page gives old-style tuning as the nearest thing.
- **Untuned steel pan partials.** No source found. The page says so.
- **How gamelan bars are tuned.** Not verified. The page says so.
- **The timpani's mode labels.** The page follows the (m,1) ladder reading. The (1,1), (2,1), (3,1), (4,1) and (5,1) modes, ideally 1 : 1.34 : 1.66 : 1.98 : 2.29 (Bessel zeros), are pulled by air loading to near 2 : 3 : 4 : 5 : 6, measured from a note an octave below the heard one. So the three that carry the note go from 1 : 1.34 : 1.66 to about 1 : 1.5 : 2. The assignment comes from the Durham thesis abstract (search summary) and the standard textbook account. Rossing's own table, in Fletcher and Rossing and his Physics Today kettledrum article, was not read. HyperPhysics pairs its theory column with the measured values by order alone, so it is not evidence for which mode is which. An earlier draft followed that pairing (1 : 1.35 : 1.99) and was reverted.
- **The timpani's missing fundamental.** The measurements run 2, 3, 4, 5 against a note an octave lower, but no source I read says the ear hears that note. The page marks it unconfirmed.
- **Raman's 1920 paper** was read only as an abstract, and the 1934 paper only as a summary.
- **Taipei 101's floors and cables** differ between sources, so the page gives only its mass.
- **Nothing was heard.** No agent listened to anything for this page.

## Links

[[Tuning the Partials]] · [[Dispersion Table]] · [[Categorizing Inharmonicity]] · [[Floquet Time-Modulated Loops]] · [[Harmonicity and Inharmonicity]] · [[Piano String Inharmonicity]] · [[Inharmonic Wavetable Synthesis]] · [[Bessel Functions in Synthesis]] · [[Enrichment]] · [[Dispersion]]
