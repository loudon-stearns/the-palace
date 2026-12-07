#!/bin/zsh
# Build "LDN RTM.app" into ~/Applications: one click opens the recording control panel, starting it
# first if it is not running. Find it with Spotlight (Cmd-Space, "LDN RTM") or drag it to the Dock.
#
#   zsh "Projects/LDN RTM/obs/launcher/make-app.sh"      # run from the palace's MAIN checkout
#
# It bakes in this checkout's obs/ folder, the python3 and the PATH of the shell that runs it (the
# panel shells out to ffmpeg and osascript by name, and an app's shell has a bare PATH). Run it again
# whenever python or the checkout moves. Built from a worktree it would serve the worktree's panel,
# so it refuses one.
set -eu
here=${0:A:h}
obs=${here:h}
top=$(git -C "$obs" rev-parse --show-toplevel)
if [[ "$(git -C "$obs" rev-parse --git-dir)" == *worktrees* ]]; then
  echo "make-app: $top is a worktree -- run this from the palace's main checkout" >&2; exit 1
fi
py=$(command -v python3)
"$py" -c "import websocket" 2>/dev/null || { echo "make-app: $py has no websocket module (pip install websocket-client)" >&2; exit 1; }
app="$HOME/Applications/LDN RTM.app"
log="$HOME/Library/Logs/ldn-rtm-panel.log"
mkdir -p "$HOME/Applications" "$HOME/Library/Logs"
src=$(mktemp -t ldn-rtm).applescript
sed -e "s|@@PANEL_DIR@@|$obs|" -e "s|@@PYTHON@@|$py|" -e "s|@@PATH@@|$PATH|" -e "s|@@LOG@@|$log|" \
  "$here/LDN RTM.applescript" > "$src"
rm -rf "$app"
osacompile -o "$app" "$src"
rm -f "$src"
echo "built $app"
echo "  panel:  $obs/panel.py"
echo "  python: $py"
echo "  log:    $log"
