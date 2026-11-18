// Theory-core tests for Cycle 5 Explorer.
// Extracts the pure theory code from ../cycle5-explorer.html (everything before the audio section)
// and checks spelling, degrees, chord symbols, tensions/avoid notes and borrowing.
// Run: node "Projects/Cycle 5 Explorer/tests/theory.test.mjs"
import { readFileSync } from "node:fs";
import { fileURLToPath } from "node:url";
import { dirname, join } from "node:path";
import assert from "node:assert/strict";

const here = dirname(fileURLToPath(import.meta.url));
const html = readFileSync(join(here, "..", "cycle5-explorer.html"), "utf8");
const core = html.split("<script>")[1].split("/* ============ audio")[0];
// scaleKs lives in the audio section of the page; mirror it here for testing.
const scaleKsSrc = `function scaleKs(tonicK = T(), mode = S.m) { const ds = []; for (let d = -mode; d <= 6 - mode; d++) ds.push(d); ds.sort((a, b) => stepOf(a) - stepOf(b)); return ds.map(d => tonicK + d); }`;
const api = new Function(core + "\n" + scaleKsSrc + "\nreturn { S, T, nm, SD, CT, resolve, roman, symbol, slotNote, slotChord, outside, MODES, scaleKs, pent, pentOver, semis };")();
const { S, T, nm, SD, CT, resolve, roman, symbol, slotNote, slotChord, outside, MODES, scaleKs, pent, pentOver, semis } = api;

let n = 0;
const eq = (a, b, msg) => { assert.equal(a, b, msg); n++; };
const set = (tonic, mode) => { S.m = mode; S.L = tonic - mode; S.dialect = "berklee"; };

// --- spelling on the line of fifths
eq([-1, 0, 1, 6, 7, -2, -7, 12, 13, -13].map(nm).join(" "), "F C G F♯ C♯ B♭ C♭ B♯ F𝄪 G𝄫", "note spelling");

// --- scales spell correctly at the extremes
set(0, 1);  eq(scaleKs().map(nm).join(" "), "C D E F G A B", "C Ionian");
set(1, 1);  eq(scaleKs().map(nm).join(" "), "G A B C D E F♯", "G major uses F♯ not G♭");
set(7, 0);  eq(scaleKs().map(nm).join(" "), "C♯ D♯ E♯ F𝄪 G♯ A♯ B♯", "C♯ Lydian reaches F𝄪");
set(-7, 6); eq(scaleKs().map(nm).join(" "), "C♭ D𝄫 E𝄫 F♭ G𝄫 A𝄫 B𝄫", "C♭ Locrian reaches G𝄫");

// --- ♯4 in Lydian vs ♭5 in Locrian (the issue from the original video)
set(-1, 0); eq(SD(6), "♯4", "Lydian has ♯4");
set(-1 + 6, 6); eq(SD(-6), "♭5", "Locrian has ♭5");

// --- diatonic chord symbols and Roman numerals in C major (Berklee)
set(0, 1);
const row = d => `${symbol({ d, src: "c" })} ${roman({ d, src: "c" })}`;
eq(row(0), "Cmaj7 Imaj7"); eq(row(1), "G7 V7"); eq(row(2), "D–7 II–7");
eq(row(5), "B–7(♭5) VII–7(♭5)"); eq(row(-1), "Fmaj7 IVmaj7");

// --- dialects
eq(roman({ d: 2, src: "c" }, "classical"), "ii7", "classical lowercase minor");
eq(roman({ d: 5, src: "c" }, "classical"), "viiø7", "classical half-dim");
eq(symbol({ d: 0, src: "c" }, "jazz"), "CΔ7", "jazz shorthand");
eq(symbol({ d: 2, src: "c" }, "lead"), "Dm7", "lead sheet minor");

// --- tensions and avoid notes (Berklee half-step rule); * marks avoid
const tens = d => resolve({ d, src: "c" }).tens.map(x => CT(x.e) + (x.avoid ? "*" : "")).sort().join(",");
eq(tens(0), "11*,13,9", "Cmaj7: 11 avoid");
eq(tens(1), "11*,13,9", "G7: 11 avoid");
eq(tens(2), "11,13,9", "D–7 (Dorian): no avoids");
eq(tens(4), "11,♭13*,♭9*", "E–7 (Phrygian): ♭9 and ♭13 avoid");
eq(tens(-1), "13,9,♯11", "Fmaj7 (Lydian): ♯11 available");

// --- borrowed chords on C
const b = (d, src) => `${symbol({ d, src })} ${roman({ d, src })} ${MODES[resolve({ d, src }).src].name}`;
eq(b(-1, 4), "F–7 IV–7 Aeolian", "minor IV");
eq(b(-2, 4), "B♭7 ♭VII7 Aeolian", "backdoor ♭VII7");
eq(b(-4, 4), "A♭maj7 ♭VImaj7 Aeolian", "♭VI");
eq(b(-5, 5), "D♭maj7 ♭IImaj7 Phrygian", "Phrygian ♭II");

// --- outside slots on the wheel: C Ionian shows F♯ (from Lydian) and the four flats
set(0, 1);
eq([7, 8, 9, 10, 11].map(s => `${nm(slotNote(s))}:${SD(slotChord(s).d)}:${MODES[outside(s).src].name}`).join(" "),
  "F♯:♯4:Lydian D♭:♭2:Phrygian A♭:♭6:Aeolian E♭:♭3:Dorian B♭:♭7:Mixolydian", "outside slots");

// --- the pentatonic: five in a row on the line, inside three modes on its tonic
const pt = (kind) => { const p = pent(kind); return `${p.ks.map(nm).join(" ")} | ${p.byStep.map(SD).join(" ")} | ${p.holds.map(r => MODES[r].name).join(",")} | out ${p.out.map(SD).join(" ") || "-"}`; };
set(0, 1); eq(pt("major"), "C D E G A | 1 2 3 5 6 | Lydian,Ionian,Mixolydian | out -", "C major pentatonic in C Ionian");
set(0, 1); eq(pt("minor"), "C E♭ F G B♭ | 1 ♭3 4 5 ♭7 | Dorian,Aeolian,Phrygian | out ♭3 ♭7", "C minor pentatonic over C Ionian brings ♭3 ♭7");
set(3, 4); eq(pt("minor"), "A C D E G | 1 ♭3 4 5 ♭7 | Dorian,Aeolian,Phrygian | out -", "A minor pentatonic = C major's notes");
set(6, 1); eq(pt("major"), "F♯ G♯ A♯ C♯ D♯ | 1 2 3 5 6 | Lydian,Ionian,Mixolydian | out -", "F♯ major pentatonic spelled on the sharp side");
set(-6, 4); eq(pt("minor"), "G♭ B𝄫 C♭ D♭ F♭ | 1 ♭3 4 5 ♭7 | Dorian,Aeolian,Phrygian | out -", "G♭ minor pentatonic reaches B𝄫");
set(0, 6); eq(pt("minor").split(" | ")[3], "out 5", "Locrian holds neither: minor pentatonic brings in the natural 5");
// no half step inside any pentatonic, in any key
for (let t = -7; t <= 7; t++) for (const kind of ["major", "minor"]) {
  set(t, 1); const pcs = pent(kind).ks.map(k => semis(k));
  eq(pcs.some(a => pcs.includes((a + 1) % 12)), false, `no half step in ${nm(t)} ${kind} pentatonic`);
}

// --- the pentatonic over each chord: where it sits (no avoid note, nothing outside the chord's scale)
const sitsOn = (kind, chords) => chords.filter(([d, src]) => pentOver({ d, src }, kind).sits).map(([d, src]) => symbol({ d, src })).join(" ");
const diat = () => [0, 1, 2, 3, 4, 5, 6].map(i => [i - S.m, "c"]).sort((a, b) => ((a[0] % 7) + 7) % 7 - ((b[0] % 7) + 7) % 7 || 0);
set(0, 1); eq(sitsOn("major", diat()).split(" ").sort().join(" "), "A–7 Cmaj7 D–7 Fmaj7", "C major pentatonic sits on I, II, IV, VI of C major");
set(0, 1); eq(pentOver({ d: 1, src: "c" }, "major").notes.filter(n => n.role === "avoid").map(n => `${nm(n.k)}=${CT(n.e)}`).join(), "C=11", "over G7 its C is the avoid 11");
set(0, 1); eq(pentOver({ d: -1, src: 4 }, "major").notes.filter(n => n.role === "outside").map(n => nm(n.k)).join(), "E,A", "over borrowed F–7 its E and A are outside the chord's scale");
set(3, 4); eq(sitsOn("minor", diat()).split(" ").sort().join(" "), "A–7 Cmaj7 D–7 Fmaj7", "A minor pentatonic in A Aeolian sits on the same four chords: same five notes, same seven chords");
set(0, 1); eq(sitsOn("minor", diat()), "", "C minor pentatonic over C major sits on none of its chords: its E♭ and B♭ are outside every one");
console.log(`theory core: ${n} checks passed`);
