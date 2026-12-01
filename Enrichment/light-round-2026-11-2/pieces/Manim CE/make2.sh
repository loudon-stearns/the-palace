#!/bin/zsh
# The second cut. Manim CE writes PNG frames straight (--format png), so no video codec touches them;
# ffmpeg scales those PNGs to 1000 px wide (RGB to RGB); img2webp assembles losslessly; check.py measures.
set -u
cd "${0:A:h}"
T=$(mktemp -d) || exit 1
trap 'rm -rf "$T"' EXIT
manim -qh --format png --disable_caching --media_dir "$T/media" -o order-decides-2 loop2.py OrderDecides || exit 1
n=$(ls "$T"/media/images/loop2/order-decides-2*.png | wc -l | tr -d ' ')
[[ $n == 75 ]] || { echo "expected 75 frames, got $n"; exit 1; }
mkdir "$T/frames" || exit 1
ffmpeg -v error -y -start_number 0 -i "$T/media/images/loop2/order-decides-2%04d.png" -vf "scale=1000:-1:flags=lanczos" -pix_fmt rgb24 "$T/frames/f%03d.png" || exit 1
img2webp -loop 0 -d 40 -lossless "$T"/frames/f*.png -o order-decides-2.webp || exit 1
cp "$T/frames/f031.png" order-decides-2-frame31.png || exit 1
~/.local/pipx/venvs/manim/bin/python check2.py || exit 1
