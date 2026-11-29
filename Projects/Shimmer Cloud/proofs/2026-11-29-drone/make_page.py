"""Builds ../2026-11-29-drone-listening.html: where shimmer turns to drone. The four takes and
the dry, inlined as MP3, silent until clicked; the Spread x Tail grid; the face's two stills.
Head, look and player are the swell page's (../2026-11-09-swell-listening.html)."""
import base64, html, json, re, subprocess
from pathlib import Path
HERE = Path(__file__).parent
TPL = (HERE.parent / "2026-11-09-swell-listening.html").read_text()
HEAD = TPL[TPL.index('<meta name="theme-color"'):TPL.index("</head>")]
G = json.loads((HERE / "grid.json").read_text())
GAP = json.loads((HERE / "gap.json").read_text())
C = {(c["spread_ms"], c["tail_s"]): c["swing_db"] for c in G["cells"]}
SRC = {k: HERE / "takes" / f"{k}.wav" for k in ["dry", "a-cloud", "b-edge", "c-over", "d-drone"]}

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
def sw(sp, tl): return f"its level still swings {C[(sp, tl)]:.0f} dB while the phrases play"
def img(name, alt):
    b = base64.b64encode((HERE / name).read_bytes()).decode()
    return f'<img src="data:image/png;base64,{b}" alt="{html.escape(alt)}" style="width:100%;border:1px solid var(--border-soft);margin:6px 0 14px">'

T = sorted({k[1] for k in C}); S = sorted({k[0] for k in C})
def cell(v):
    a = max(0.0, min(1.0, (v - 4) / 40)); return f'<td style="background:rgba(124,255,178,{0.05 + 0.3 * a:.2f})">{v:.0f}</td>'
fmt = lambda ms: f"{ms / 1000:g} s" if ms >= 1000 else f"{ms:g} ms"
grid = ('<table style="width:100%;border-collapse:collapse;font-family:var(--mono);font-size:13px;text-align:center">'
        '<tr><th style="text-align:left">Spread ↓ · Tail →</th>' + "".join(f"<th>{t:g} s</th>" for t in T) + "</tr>"
        + "".join(f'<tr><th style="text-align:left">{fmt(s)}</th>' + "".join(cell(C[(s, t)]) for t in T) + "</tr>" for s in S)
        + "</table>")
gaps = sorted({r["gap_s"] for r in GAP if r["gap_s"] >= 2.5}); gsp = sorted({r["spread_ms"] for r in GAP})
gt = ('<table style="width:100%;border-collapse:collapse;font-family:var(--mono);font-size:13px;text-align:center">'
      '<tr><th style="text-align:left">phrases apart ↓ · Spread →</th>' + "".join(f"<th>{fmt(s)}</th>" for s in gsp) + "</tr>"
      + "".join(f'<tr><th style="text-align:left">{g:g} s</th>' + "".join(cell(next(r["swing_db"] for r in GAP if r["gap_s"] == g and r["spread_ms"] == s)) for s in gsp) + "</tr>" for g in gaps)
      + "</table>")

body = f'''<section id="walk"><h2>Four steps from shimmer to drone</h2><p class="lead">The phrase three times, 2.5 seconds apart, through the plugin at full wet. Bend +0.7, 256 lenses, 3 cents of drift. Each take turns Spread and Tail up together. Listen for the moment you stop hearing three phrases and start hearing one held thing.</p>
<div class="takes">{take("dry", "the three phrases, dry", "Kokoro reading “the prism, and the cloud,” three times.")}
{take("a-cloud", "A · spread 300 ms, tail 2 s", sw(300., 2.).capitalize() + ": a cloud that follows the words.")}
{take("b-edge", "B · spread 1 s, tail 8 s", sw(1000., 8.).capitalize() + ": still three phrases, blurring.")}
{take("c-over", "C · spread 3 s, tail 30 s", sw(3000., 30.).capitalize() + ": past the breath. Each phrase is still leaving when the next one comes in.")}
{take("d-drone", "D · spread 8 s, tail 60 s", sw(8000., 60.).capitalize() + ": the plugin's far end. One held tone.")}</div>
{review("walk", ["it turns between A and B", "between B and C", "between C and D", "D still isn't a drone"])}</section>
<section id="drone-good"><h2>Feature or edge?</h2><p class="lead">Your entry asks whether the place where shimmer becomes drone is a feature or a boundary. Takes C and D are what's past it.</p>
{review("drone-good", ["the drone is a feature: keep it in reach", "the drone is the edge: the knob should stop before it", "both, depending on the music"])}</section>
<section id="grid"><h2>Where it turns: Spread is the dial</h2>
<p class="lead">How much the wet level still swings while the phrases play, in dB (the dry swings {G["dry_swing_db"]:.0f}). Bright cells follow the music; dark ones hold still. The cloud stops following the phrasing between 1 and 3 seconds of Spread. Tail hardly moves that line: at 3 s of Spread, a half-second tail is as much a drone as a minute-long one.</p>{grid}
<p class="lead" style="margin-top:14px">And the line isn't fixed. It follows the music. The same measure, Tail 2 s, with the phrases at two spacings: 2.5 s apart it turns near 2.4 s of Spread; 5 s apart, just past 5 s.</p>{gt}
<p class="lead" style="margin-top:14px">So the edge is about one breath of the music: shimmer turns to drone once Spread reaches the time between the phrases' starts, because by then each phrase is still leaving when the next arrives.</p></section>
<section id="face"><h2>The face now shows the edge</h2>
<p class="lead">The plugin's screen listens for the gaps between your phrases, a start of sound after a quiet, and draws that time on its clock as a dashed line: the music's breath. When the cloud's far edge crosses it, the line turns amber and DRONE lights up in the corner. Music with no quiets in it draws no line. Below, the same phrases 2.5 s apart: Spread at 1 s, then at 3 s.</p>
{img("face-shimmer-1s.png", "the face at Spread 1 s: the dashed breath line at 2.5 s, the cloud short of it")}
{img("face-drone-3s.png", "the face at Spread 3 s: the cloud past the breath line, which has turned amber, and DRONE in the corner")}
<p class="lead">To drag it yourself: <a href="2026-11-29-drone-face.html">the face, replaying these phrases</a>. It's in the plugin too: rescan in Live.</p></section>
<section id="verdict"><h2>What you heard</h2><p class="lead">Your choices gather here as you make them. Nothing is saved; copy it into the board, or just say it aloud.</p><textarea id="summary" readonly></textarea></section>'''
def mp3(p):
    return subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-b:a", "160k", "-f", "mp3", "-"], capture_output=True, check=True).stdout
src_js = ",\n".join(f'  "{k}": "data:audio/mpeg;base64,{base64.b64encode(mp3(p)).decode()}"' for k, p in SRC.items())
script = re.search(r"<script>(.*?)</script>", TPL, re.S).group(1)
script = re.sub(r"const SRC = \{.*?\};", lambda m: "const SRC = {\n" + src_js + "\n};", script, flags=re.S)
script = script.replace("Shimmer Cloud · swell · ", "Shimmer Cloud · drone · ")
page = f'''<!doctype html>
<!--
  title: Shimmer Cloud — where shimmer turns to drone, 2026-11-29
  born: 2026-11-29
  parent: [[Shimmer Cloud]]
  made by: the Shimmer Cloud steward, cycle 8; built by proofs/2026-11-29-drone/make_page.py from the takes and measures beside it.
-->
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Shimmer Cloud · drone</title>
{HEAD}</head>
<body><main>
<div class="eyebrow">Shimmer Cloud · pushed past where it breaks</div>
<h1>Where shimmer turns to drone</h1>
<p class="intro">You asked to hear the instrument pushed much further, and the plan's next step is to push it until it stops being a reverb and mark that place on the face. Here are four steps to the plugin's far end, the measurement of where it turns, and the face that now draws the line. Every take is levelled alike. Nothing plays until you click, one take at a time.</p>
{body}
<footer>Loud’n Live</footer></main>
<script>{script}</script></body></html>'''
out = HERE.parent / "2026-11-29-drone-listening.html"
out.write_text(page); print(out, round(len(page) / 1e6, 2), "MB")
