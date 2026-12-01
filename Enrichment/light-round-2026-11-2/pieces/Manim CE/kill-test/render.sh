#!/bin/zsh
# The kill test: the original a94481f0 scene and the order-swapped copy, -ql, one at a time.
set -u
setopt pipefail
cd "${0:A:h}"
T=$(mktemp -d) || exit 1
trap 'rm -rf "$T"' EXIT
{
echo "prediction.md sha256: $(shasum -a 256 prediction.md)"; cat prediction.sha256
diff original.py swapped.py
for n in original swapped; do
  /usr/bin/time -p manim -ql --disable_caching --media_dir "$T/media" -o "$n" "$n.py" SyncArriving || exit 1
  cp "$T"/media/videos/$n/480p15/$n.mp4 ./$n.mp4 || exit 1
done
} 2>&1 | tee render.log || exit 1
~/.local/pipx/venvs/manim/bin/python diff.py
