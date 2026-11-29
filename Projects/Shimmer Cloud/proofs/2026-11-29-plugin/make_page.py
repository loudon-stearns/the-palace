"""Builds ../2026-11-29-plugin-listening.html: the plugin's first takes inlined as MP3, silent
until clicked. Head, look and player are the swell page's (../2026-11-09-swell-listening.html)."""
import base64, html, json, re, subprocess
from pathlib import Path
HERE = Path(__file__).parent
TPL = (HERE.parent / "2026-11-09-swell-listening.html").read_text()
HEAD = TPL[TPL.index('<meta name="theme-color"'):TPL.index("</head>")]
T = json.loads((HERE / "findings.json").read_text())["takes"]
SRC = {k: HERE / "takes" / f"{k}.wav" for k in ["dry", *T]}

def take(key, name, note):
    return f'''<div class="take" data-take="{key}">
  <button class="play" type="button" data-src="{key}" aria-label="Play {html.escape(name)}"><span class="glyph">▸</span></button>
  <div class="take-text"><div class="take-name">{html.escape(name)}</div><div class="take-note">{note}</div></div>
  <div class="bar"><span></span></div>
</div>'''
def review(sec, opts):
    o = "".join(f'<label class="opt"><input type="radio" name="{sec}" value="{html.escape(v)}"> {html.escape(v)}</label>' for v in opts)
    return f'''<div class="review" data-section="{sec}"><div class="review-q">your ear</div><div class="opts">{o}</div>
  <input class="note" type="text" placeholder="a word on what you heard (optional)" data-note="{sec}"></div>'''
def section(sid, title, lead, takes, opts):
    return f'''<section id="{sid}"><h2>{title}</h2><p class="lead">{lead}</p>
  <div class="takes">{"".join(take(*t) for t in takes)}</div>{review(sid, opts)}</section>'''
def gap(k):
    d = T[k]["highs_minus_lows_s"]; return f"struck with a click, its highs land {abs(d)*1000:.0f} ms {'after' if d > 0 else 'before'} its lows"

body = "".join([
 f'''<section id="meet"><h2>The phrase, and the plugin as it opens</h2><p class="lead">Spread 300 ms, bend +0.7, 128 lenses, 3 cents of drift, mix 50 %. It is what you get when you drop Shimmer Cloud on a track: {gap("default")}.</p>
 <div class="takes">{take("dry","the phrase, dry","Kokoro reading “the prism, and the cloud.”")}{take("default","the plugin as it opens",gap("default").capitalize()+".")}</div>{review("meet", ["a good place to open", "too subtle", "too much"])}</section>''',
 section("bend", "One knob, both ways of the light", "You asked for both directions on one knob. Bend at +1 sorts the highs last, at −1 the lows last, and at 0 it doesn't sort at all: every lens lands somewhere in the smear at random. Spread is 1.5 s in all three.",
   [("highs", "A · bend +1, highs last", gap("highs").capitalize()+"."),
    ("scatter", "B · bend 0, no sort", gap("scatter").capitalize()+": nothing sorted, a scattered cloud."),
    ("lows", "C · bend −1, lows last", gap("lows").capitalize()+".")],
   ["A highs last", "B no sort", "C lows last", "the knob between them is the point"]),
 section("far", "Pushed far", f"Spread 6 s, a 20 s tail, all 256 lenses. Speech stops being speech here: {gap('far')}. The knob goes to 8 s.",
   [("far", "pushed far", f"Hangs {T['far']['hangs_past_words_s_40dB']:.1f} s past the words, to −40 dB.")],
   ["still a reverb", "a drone now, and good", "too far", "push further"]),
 section("door", "A fifth at the door", "October's interval lens, as a knob: the phrase jumps a fifth once on the way in, then only drifts (12 cents here) as it goes round the tail.",
   [("fifth", "a fifth, then the cloud", f"Spread 800 ms, tail 8 s. Hangs {T['fifth']['hangs_past_words_s_40dB']:.1f} s.")],
   ["keeps the fifth", "plain is better", "both have a place"]),
 section("tiny", "Very small amounts", "The other half of your ask: fine resolution near nothing. Spread 4 ms and 0.05 cents of drift: no echo at all, only a colour on the voice, the lenses combing it.",
   [("tiny", "4 ms, 0.05 cents", "A colour, not a space.")],
   ["useful", "too coloured", "can't hear it"]),
])
png = base64.b64encode((HERE / "editor-900x560.png").read_bytes()).decode()
how = f'''<section id="how"><h2>What's in the plugin</h2>
<p class="lead">Shimmer Cloud is now a VST3 and AU under Plug-Ins → Loudon Live. Rescan in Live to see it. The input jumps once at the door, splits into 16 bands from 80 Hz to 11 kHz, and every lens reads one band at its own delay, so each frequency leaves at its own time. Each band feeds its lenses back into itself for the tail.</p>
<div class="equation">delay(lens) = spread · ( (1 − |bend|)·u + |bend|·x ) + drift wobble<span class="worded">(when this lens's light arrives) = spread × ( (1 − |bend|) × its random place + |bend| × its place low to high, flipped when bend is negative ) + a slow breath of a few cents</span></div>
<img src="data:image/png;base64,{png}" alt="the plugin's editor: Spread and Bend large, then Lenses, Drift, Interval, Tail and Mix" style="width:100%;border:1px solid var(--border-soft);margin:6px 0 14px">
<p class="lead">The editor is still the template's own knobs. The screen drawing light through a prism is the next step. The swell, the cloud arriving before the sound, isn't in this build: it needs lookahead reported to Live, and the template can't report that yet. These takes come from the sketch, and the plugin matches the sketch sample for sample on all five test passages.</p></section>
<section id="verdict"><h2>What you heard</h2><p class="lead">Your choices gather here as you make them. Nothing is saved; copy it into the board, or just say it aloud.</p><textarea id="summary" readonly></textarea></section>'''
def mp3(p):
    return subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-b:a", "192k", "-f", "mp3", "-"], capture_output=True, check=True).stdout
src_js = ",\n".join(f'  "{k}": "data:audio/mpeg;base64,{base64.b64encode(mp3(p)).decode()}"' for k, p in SRC.items())
script = re.search(r"<script>(.*?)</script>", TPL, re.S).group(1)
script = re.sub(r"const SRC = \{.*?\};", lambda m: "const SRC = {\n" + src_js + "\n};", script, flags=re.S)
script = script.replace("Shimmer Cloud · swell · ", "Shimmer Cloud · plugin · ")
page = f'''<!doctype html>
<!--
  title: Shimmer Cloud — the plugin's first takes, 2026-11-29
  born: 2026-11-29
  parent: [[Shimmer Cloud]]
  made by: the Shimmer Cloud steward, cycle 6; built by proofs/2026-11-29-plugin/make_page.py from the takes beside it.
-->
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Shimmer Cloud · plugin</title>
{HEAD}</head>
<body><main>
<div class="eyebrow">Shimmer Cloud · the plugin · first takes</div>
<h1>The prism, as a plugin</h1>
<p class="intro">Shimmer Cloud is a VST now. These are its first takes, on the phrase you've heard before: the plugin as it opens, the bend knob at both ends and the middle, pushed far, a fifth at the door, and the smallest amounts. Every take is levelled alike. Nothing plays until you click, one take at a time.</p>
{body}{how}
<footer>Loud’n Live</footer></main>
<script>{script}</script></body></html>'''
out = HERE.parent / "2026-11-29-plugin-listening.html"
out.write_text(page); print(out, round(len(page) / 1e6, 2), "MB")
