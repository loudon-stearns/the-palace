"""Stage what the film reads, into film/public/: the layout, the five pages' own icons (from each page's bundle,
made small), the two IBM Plex Mono files from the Drafting Table design system, and Kokoro's five sentences.
Copies only; nothing here is made. Run: python3 stage.py        -> film/public/..., staged.json"""
import hashlib, json, shutil, subprocess
from pathlib import Path
HERE = Path(__file__).parent; PALACE = HERE.parents[3]; PUB = HERE / "film" / "public"
graph = json.loads((HERE / "graph.json").read_text()); nar = json.loads((HERE / "narration.json").read_text())["sentences"]
(PUB / "icons").mkdir(parents=True, exist_ok=True); (PUB / "fonts").mkdir(exist_ok=True); (PUB / "audio").mkdir(exist_ok=True)
rec = {"icons": [], "fonts": [], "voice": []}
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()[:16]
by = {n["id"]: n for n in graph["nodes"]}
for i, page in enumerate(graph["path"]):
    src = PALACE / by[page]["path"][:-3] / f"{page} — icon.png"
    dst = PUB / "icons" / f"page-{i + 1}.png"
    subprocess.run(["sips", "-Z", "192", str(src), "--out", str(dst)], check=True, capture_output=True)
    rec["icons"].append({"page": page, "from": str(src.relative_to(PALACE)), "from_sha": sha(src), "to": f"icons/page-{i + 1}.png"})
for f in ("IBMPlexMono-Regular.woff2", "IBMPlexMono-SemiBold.woff2"):
    src = PALACE / "_ops/drafting-table/design-system/fonts" / f; shutil.copyfile(src, PUB / "fonts" / f); rec["fonts"].append({"from": str(src.relative_to(PALACE)), "sha": sha(src)})
for sid, s in nar.items():
    shutil.copyfile(HERE / s["file"], PUB / "audio" / f"voice-{sid}.wav"); rec["voice"].append({"from": s["file"], "to": f"audio/voice-{sid}.wav", "sha": sha(HERE / s["file"])})
shutil.copyfile(HERE / "layout.json", PUB / "layout.json"); rec["layout_sha"] = sha(HERE / "layout.json")
(HERE / "staged.json").write_text(json.dumps(rec, indent=1) + "\n"); print("staged", len(rec["icons"]), "icons,", len(rec["fonts"]), "fonts,", len(rec["voice"]), "sentences, layout")
