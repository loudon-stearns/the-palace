#!/bin/zsh
# One command makes the placed files: Manim CE renders, ffmpeg cuts frames, img2webp assembles, check.py measures.
# Manim's media folder and the cut frames live in a temporary folder and are removed after.
set -u
cd "${0:A:h}"
T=$(mktemp -d) || exit 1
trap 'rm -rf "$T"' EXIT
manim -qh --disable_caching --media_dir "$T/media" -o order-decides loop.py OrderDecides || exit 1
cp "$T/media/videos/loop/760p25/order-decides.mp4" order-decides.mp4 || exit 1
mkdir "$T/frames" || exit 1
ffmpeg -v error -y -i order-decides.mp4 -vf "scale=1000:-1:flags=lanczos" "$T/frames/f%03d.png" || exit 1
img2webp -loop 0 -d 40 -lossless "$T"/frames/f*.png -o order-decides.webp || exit 1
~/.local/pipx/venvs/manim/bin/python check.py || exit 1
