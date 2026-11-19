#!/bin/bash
# Semantic Delay — copy the VST3 and AU into your plug-in folders.
#   ./install-plugin.sh [--dest DIR]   (DIR stands in for ~/Library/Audio/Plug-Ins, for tests)
set -u
HERE="$(cd "$(dirname "$0")" && pwd)"
DEST="$HOME/Library/Audio/Plug-Ins"
[ "${1:-}" = "--dest" ] && DEST="$2"
mkdir -p "$DEST/VST3" "$DEST/Components" || exit 1
rm -rf "$DEST/VST3/Semantic Delay.vst3" "$DEST/Components/Semantic Delay.component"
ditto "$HERE/Semantic Delay.vst3" "$DEST/VST3/Semantic Delay.vst3" || exit 1
ditto "$HERE/Semantic Delay.component" "$DEST/Components/Semantic Delay.component" || exit 1
# A zip from another Mac arrives quarantined; this build is signed only for this one.
xattr -dr com.apple.quarantine "$DEST/VST3/Semantic Delay.vst3" "$DEST/Components/Semantic Delay.component" 2>/dev/null
echo "installed the VST3 and AU in $DEST. Rescan plug-ins in Live."
