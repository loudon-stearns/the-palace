#!/usr/bin/env python3
"""One-time patch: teach the sketch the CV's provenance, a life lane, and era bands.

Adds a `const LIFE = …;` data line (re-injected by build-sketch.py), a `cv` provenance drawn
in datasheet blue with its own row in "by how sure", a LIFE lane of roles and award marks at
the top, faint era bands behind every lane with their names above, and a line from his birth year.
"""
import os
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "The Gallery — sketch — timeline.html")
h = open(P).read()

def sub(old, new, count=1):
    global h
    assert h.count(old) >= 1, f"not found: {old[:70]}"
    h = h.replace(old, new, count)

sub(".prov-hold{color:var(--ms);font-weight:600}",
    ".prov-hold{color:var(--ms);font-weight:600}.prov-cv{color:var(--ds);font-weight:600}")
sub("<title>The Gallery — sketch timeline · before the era map</title>",
    "<title>The Gallery — sketch timeline · the era map begins</title>")
sub("BY THE STEWARD, CYCLE 4</div>", "BY THE STEWARD, CYCLE 4; WITH HIS CV, CYCLE 5</div>")
sub("<h1>Everything the drive and the palace already know, before you tell me the eras</h1>",
    "<h1>Everything the drive, the palace and the CV know, with the eras drafted in pencil</h1>")
sub('<p class="note">Each bar is a folder',
    '<p class="note">New in cycle 5: Loudon\'s two CVs (2015 and about 2020). The top lane is his life: roles as bars, awards as diamonds. '
    'The faint bands behind every lane are draft eras cut at the CV\'s own breaks, named in pencil for him to rename. '
    'Bars outlined in solid blue with a bold card date come from the CV. Each bar is a folder')
sub("const PROVS=[\"datasheet\",\"assumed\",\"hold\"];", "const PROVS=[\"cv\",\"datasheet\",\"assumed\",\"hold\"];")
sub("const PROVNAME={datasheet:", "const PROVNAME={cv:\"from his CV\",datasheet:")
# a line from his birth year
sub("let mode=\"kind\",x0=2004.5,x1=2027", "let mode=\"kind\",x0=1978.5,x1=2027.2")
sub("document.getElementById(\"reset\").onclick=()=>{x0=2004.5;x1=2027;draw();};",
    "document.getElementById(\"reset\").onclick=()=>{x0=1978.5;x1=2027.2;draw();};")
sub("let span=Math.min(24,", "let span=Math.min(50,")
# the life lane above the work lanes, era bands behind
sub("const Wd=wrap.clientWidth,L=96,R=150,top=22,rowH=13,pad=8;",
    "const Wd=wrap.clientWidth,L=96,R=150,top=40,rowH=13,pad=8;\n"
    "  const LR=LIFE.roles.map(r=>({...r,span:parse(r.when)})).sort((a,b)=>a.span[0]-b.span[0]);\n"
    "  const lrows=[];const lplaced=LR.map(r=>{let i=0;while(lrows[i]!==undefined&&lrows[i]>r.span[0]-.1)i++;lrows[i]=r.span[1];return [r,i];});\n"
    "  const lifeH=Math.max(1,lrows.length)*rowH+pad*2+12;")
sub("let y=top;const laneY={};", "let y=top+lifeH;const laneY={};")
sub("  lanes.forEach(l=>{const yy=laneY[l];\n",
    "  // era bands, behind everything\n"
    "  LIFE.eras.forEach((e,i)=>{const sp=parse(e.when);const xa=Math.max(L,X(sp[0])),xb=Math.min(Wd-R,X(sp[1]));if(xb<=xa)return;\n"
    "    s+=`<rect x=\"${xa}\" y=\"${top-14}\" width=\"${xb-xa}\" height=\"${gapY+28-top+14}\" fill=\"${i%2?css(\"--g0\"):css(\"--rs\")}\" fill-opacity=\"${i%2?0:.28}\"/>`;\n"
    "    s+=`<text class=\"yr\" x=\"${xa+3}\" y=\"${top-4}\" font-style=\"italic\" fill=\"${css(\"--ink2\")||\"#3a3a35\"}\">${e.name.slice(0,Math.max(0,Math.floor((xb-xa-8)/7.4)))}</text>`;});\n"
    "  // the life lane: roles as bars, awards as diamonds\n"
    "  s+=`<text class=\"lane-label\" x=\"6\" y=\"${top+10}\">life</text>`;\n"
    "  s+=`<g clip-path=\"url(#plot)\">`;\n"
    "  lplaced.forEach(([r,i])=>{const xa=X(r.span[0]),xb=X(r.span[1]);const yy=top+pad/2+i*rowH;\n"
    "    s+=`<g><rect x=\"${xa}\" y=\"${yy}\" width=\"${Math.max(6,xb-xa)}\" height=\"${rowH-4}\" fill=\"${css(\"--ink\")}\" fill-opacity=\".12\" stroke=\"${css(\"--ink\")}\" stroke-width=\"1\"/>`+\n"
    "      (xb-xa>60?`<text x=\"${xa+3}\" y=\"${yy+7.5}\" font-size=\"8.5\" fill=\"${css(\"--ink\")}\">${r.t.slice(0,Math.floor((xb-xa)/5.4))}</text>`:\"\")+`<title>${r.t} · ${r.when}${r.note?\" · \"+r.note:\"\"}</title></g>`;});\n"
    "  const my=top+pad/2+lrows.length*rowH+4;\n"
    "  LIFE.marks.forEach(m=>{const sp=parse(m.when);const xx=X(sp[0]+.5);\n"
    "    s+=`<g><path d=\"M${xx},${my-5} l5,5 l-5,5 l-5,-5z\" fill=\"${css(\"--ds\")}\"/><title>${m.t} · ${m.when}${m.note?\" · \"+m.note:\"\"}</title></g>`;});\n"
    "  s+=`</g>`;\n"
    "  s+=`<line x1=\"0\" x2=\"${Wd}\" y1=\"${top-pad/2}\" y2=\"${top-pad/2}\" stroke=\"${css(\"--rule\")}\"/>`;\n"
    "  lanes.forEach(l=>{const yy=laneY[l];\n")
sub("l.replace(\"datasheet\",\"sure\")", "l.replace(\"cv\",\"his cv\").replace(\"datasheet\",\"sure\")")
sub("const pc={datasheet:css(\"--ds\"),", "const pc={cv:css(\"--ds\"),datasheet:css(\"--ds\"),")
# the LIFE data line sits right under W
if "\nconst LIFE = " not in h:
    import re
    h = re.sub(r"^(const W = .*?;)$", r"\1\nconst LIFE = {};", h, count=1, flags=re.M)
open(P, "w").write(h)
print("patched")
