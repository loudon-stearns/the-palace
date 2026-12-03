"""Builds room-or-prism.html beside it: three blind takes, two marks each, then the reveal.
Head, look and player are the steward's listening pages' (proofs/2026-10-22-interval-listening.html)."""
import base64, html, json, re, subprocess
from pathlib import Path

HERE = Path(__file__).parent
TPL = (Path(__file__).resolve().parent.parent / "2026-10-22-interval-listening.html").read_text()
HEAD = TPL[TPL.index('<meta name="theme-color"'):TPL.index("</head>")]
F = json.loads((HERE / "findings.json").read_text())
ORDER = F["blind_order"]  # {"A": "room", ...}


def mp3(name, cap=9.0):
    # every take cut at the same length with the same fade, so length gives nothing away
    return subprocess.run(["ffmpeg", "-v", "error", "-i", str(HERE / "takes" / f"{name}.wav"),
                           "-af", f"atrim=0:{cap},afade=t=out:st={cap - 0.6}:d=0.6,apad=whole_dur={cap}",
                           "-b:a", "128k", "-f", "mp3", "-"], capture_output=True, check=True).stdout


def take(key, name, note):
    return f'''<div class="take" data-take="{key}">
  <button class="play" type="button" data-src="{key}" aria-label="Play {html.escape(name)}"><span class="glyph">▸</span></button>
  <div class="take-text"><div class="take-name">{html.escape(name)}</div><div class="take-note">{note}</div></div>
  <div class="bar"><span></span></div>
</div>'''


def marks(label):
    def row(axis, q):
        o = "".join(f'<label class="opt"><input type="radio" name="{label}-{axis}" value="{v}"> {v}</label>' for v in ("no", "a little", "yes"))
        return f'<div class="review-q">{q}</div><div class="opts">{o}</div>'
    return f'''<div class="review" data-label="{label}">{row("space", "is it a space?")}{row("colour", "does it split the sound into colours?")}
  <input class="note" type="text" placeholder="a word on what you heard (optional)" data-note="{label}"></div>'''


blind = "".join(f'''<section id="take-{L}"><h2>Take {L}</h2>{take(L, f"take {L}", "The chord, and whatever this one does with it.")}{marks(L)}</section>''' for L in "ABC")

WHAT = {
    "room": ("a room", "A plain Schroeder reverb, 1962: four combs and two all-passes. A space, and no prism. The control."),
    "shimmer": ("the page's own text", "The H3000 move the page's first section describes: a room whose tail goes up an octave every trip round the loop."),
    "prism": ("the lens cloud", "The steward's cloud with its own tail: sixteen trips, each through a fresh cloud of 600 lenses that delay each frequency by its own amount (cycle 3, 9 November)."),
}
reveal_rows = "".join(f'<tr><td>{L}</td><td><b>{WHAT[k][0]}</b><br><span class="take-note">{WHAT[k][1]}</span></td><td id="mark-{L}">—</td></tr>' for L, k in ORDER.items())

body = f'''
<section id="meet"><h2>The chord</h2><p class="lead">The steward's struck chord, dry: C, G, E, B, one sharp strike. Every take below is this chord with the same dry in the centre, the wet at −3 dB, levelled on the strike so loudness doesn't vote, and cut to the same nine seconds.</p>
<div class="takes">{take("dry", "the chord, dry", "Struck once, 2.6 s.")}</div></section>
{blind}
<section id="reveal"><h2>What they were</h2><p class="lead">Mark all three first. Then open this.</p>
<button id="open" type="button" class="opt" style="cursor:pointer">show me</button>
<div id="answer" hidden>
<table style="width:100%;border-collapse:collapse;margin:10px 0"><thead><tr><th>take</th><th>what it was</th><th>your marks</th></tr></thead><tbody>{reveal_rows}</tbody></table>
<p class="lead"><b>What the page claims.</b> Its forward vector says the cloud is "a reverb that is also a prism", where "the population of lenses itself becomes the space". If that holds, the lens cloud is the only take you marked yes on both. If the room beats it on space, the cloud is a prism that hangs, not yet a room. If the shimmer beats it on colour, the page's first section, the H3000 idea, was the prism all along.</p>
<p class="lead"><b>One more, now that you know.</b> The whole cloud the steward built and nobody has heard: the same lenses run backward in time, so the cloud arrives two seconds before the strike and grows into it, then the tail.</p>
<div class="takes">{take("whole", "the whole cloud: swell, strike, tail", "In before the chord, out after it. The swell needs to hear the sound first, so it works on a track, not on a live mic.")}</div>
</div></section>
<section id="verdict"><h2>What you heard</h2><p class="lead">Your marks gather here. Nothing is saved; say it aloud, or copy it into the morning.</p><textarea id="summary" readonly></textarea></section>'''

src_js = ",\n".join(f'  "{k}": "data:audio/mpeg;base64,{base64.b64encode(mp3(n, 11.2 if n == "whole" else 9.0)).decode()}"'
                    for k, n in [("dry", "dry"), *ORDER.items(), ("whole", "whole")])
script = re.search(r"<script>(.*?)</script>", TPL, re.S).group(1)
script = re.sub(r"const SRC = \{.*?\};", lambda m: "const SRC = {\n" + src_js + "\n};", script, flags=re.S)
script = script[:script.index("function summarize()")] + '''
function summarize() {
  const lines = ['Shimmer Cloud · room or prism · ' + new Date().toISOString().slice(0, 10)];
  document.querySelectorAll('.review').forEach(r => {
    const L = r.dataset.label;
    const s = r.querySelector('input[name="' + L + '-space"]:checked');
    const c = r.querySelector('input[name="' + L + '-colour"]:checked');
    const note = r.querySelector('.note').value.trim();
    const m = 'space ' + (s ? s.value : '—') + ', colour ' + (c ? c.value : '—');
    const cell = document.getElementById('mark-' + L); if (cell) cell.textContent = m;
    lines.push('- take ' + L + ': ' + m + (note ? ' — ' + note : ''));
  });
  if (!document.getElementById('answer').hidden) lines.push('(revealed: ' + REVEAL + ')');
  document.getElementById('summary').value = lines.join('\\n');
}
const REVEAL = ''' + json.dumps(", ".join(f"{L} {WHAT[k][0]}" for L, k in ORDER.items())) + ''';
document.querySelectorAll('.review input').forEach(i => i.addEventListener('input', summarize));
document.getElementById('open').addEventListener('click', () => { document.getElementById('answer').hidden = false; summarize(); });
summarize();
'''

page = f'''<!doctype html>
<!--
  title: Shimmer Cloud — room or prism?, a Daily Page rough, 2026-11-26
  born: 2026-11-26
  parent: [[Shimmer Cloud]]
  made by: the Daily Page's prep, 2026-11-26; built by make_page.py from takes rendered by render.py beside it.
-->
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Shimmer Cloud · room or prism?</title>
{HEAD}</head>
<body><main>
<div class="eyebrow">Shimmer Cloud · the Daily Page · a blind test</div>
<h1>Room, or prism?</h1>
<p class="intro">Three ways to make a struck chord hang in the air. You don't know which is which. Mark each one twice: does it sound like a space, and does it split the sound into colours? Then open the answer. Nothing plays until you click.</p>
{body}
<footer>Loud’n Live</footer></main>
<script>{script}</script></body></html>'''
out = HERE / "room-or-prism.html"
out.write_text(page)
print(out, round(len(page) / 1e3), "KB")
