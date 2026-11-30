#!/usr/bin/env bash
# Makes the venv the manim-voiceover route needs, inside this folder, without touching the shared pipx Manim.
# A fresh venv on the same Python as pipx Manim, a .pth line that lets it see pipx Manim's packages, then manim-voiceover on top.
# (.venvs is git-ignored palace-wide.)  Run: bash setup-vo.sh
set -euo pipefail
cd "$(dirname "$0")"
PIPX_PY="$HOME/.local/pipx/venvs/manim/bin/python"
[ -x .venvs/vo/bin/python ] || "$PIPX_PY" -m venv .venvs/vo
SP=$(.venvs/vo/bin/python -c "import site;print(site.getsitepackages()[0])")
"$PIPX_PY" -c "import site;print(site.getsitepackages()[0])" > "$SP/pipx-manim.pth"
.venvs/vo/bin/python -c "import manim_voiceover" 2>/dev/null || .venvs/vo/bin/pip install -q "manim-voiceover==0.4.0"
.venvs/vo/bin/python -c "import manim, manim_voiceover, importlib.metadata as m; print('manim', manim.__version__, '· manim-voiceover', m.version('manim-voiceover'))" 2>/dev/null
