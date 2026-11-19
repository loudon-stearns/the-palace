#!/bin/bash
# Semantic Delay — make the package: the plugin, and the helper installed on its own.
#   ./make-package.sh    →  dist/Semantic Delay <version>.zip
# It takes the built, signed bundles from ../plugin/build (run ../plugin/plugin.sh
# build first), never rebuilds them, and checks their signatures before zipping.
set -u
HERE="$(cd "$(dirname "$0")" && pwd)"
BUNDLE="$HERE/.."
VERSION="$(/usr/bin/python3 -c 'import json,sys;print(json.load(open(sys.argv[1]))["version"])' "$BUNDLE/plugin/plugin.json")" || exit 1
ART="$BUNDLE/plugin/build/SemanticDelay_artefacts/Release"
NAME="Semantic Delay $VERSION"
OUT="$HERE/dist/$NAME"
rm -rf "$OUT" "$HERE/dist/$NAME.zip" && mkdir -p "$OUT/helper" || exit 1

for b in "VST3/Semantic Delay.vst3" "AU/Semantic Delay.component"; do
  [ -d "$ART/$b" ] || { echo "no $ART/$b — run ../plugin/plugin.sh build" >&2; exit 1; }
  ditto "$ART/$b" "$OUT/$(basename "$b")" || exit 1
  codesign --verify --deep --strict "$OUT/$(basename "$b")" || { echo "signature broken: $b" >&2; exit 1; }
done
cp "$BUNDLE/daemon/semantic_delay_daemon.py" "$BUNDLE/daemon/soulx_backend.py" \
   "$BUNDLE/daemon/client.py" "$BUNDLE/daemon/RPC-v0.2.md" "$OUT/helper/" || exit 1
cp "$HERE/install-helper.sh" "$HERE/install-plugin.sh" "$OUT/" && chmod +x "$OUT"/*.sh || exit 1
sed "s/{{VERSION}}/$VERSION/g" "$HERE/READ ME.txt" > "$OUT/READ ME.txt" || exit 1
( cd "$HERE/dist" && ditto -c -k --keepParent "$NAME" "$NAME.zip" ) || exit 1
echo "made $HERE/dist/$NAME.zip ($(du -h "$HERE/dist/$NAME.zip" | cut -f1))"
