#!/bin/bash
# Semantic Delay — install the helper so it starts at login.
#
# The plugin is the thin half; the helper holds the voice model. This puts the
# helper's three Python files in one place and hands launchd a plist that runs
# them with the soulx Python, at login and again if it ever stops. The plugin
# finds it at the helper's default socket, /tmp/semantic-delay-<uid>/daemon.sock.
#
#   ./install-helper.sh              check, copy, write the plist, start it
#   ./install-helper.sh --status     is it running, and does it answer?
#   ./install-helper.sh --uninstall  stop it and remove the plist (keeps the singers)
#
# Options (mostly for tests): --python PATH  --soulx-root DIR  --backend soulx|stub
#   --prefix DIR (where the helper files go)  --agents-dir DIR (where the plist goes)
#   --label NAME  --sock PATH  --prompts-dir DIR  --log-dir DIR  --no-load (write everything, start nothing)
set -u

HERE="$(cd "$(dirname "$0")" && pwd)"
PYTHON="$HOME/miniconda3/envs/soulx/bin/python"
SOULX_ROOT="$HOME/Documents/soulx/SoulX-Singer"
BACKEND="soulx"
PREFIX="$HOME/Library/Application Support/Semantic Delay/helper"
AGENTS_DIR="$HOME/Library/LaunchAgents"
LABEL="com.LoudonLive.SemanticDelay.helper"
SOCK="/tmp/semantic-delay-$(id -u)/daemon.sock"
PROMPTS_DIR="$HOME/.local/share/semantic-delay/prompts"
LOGDIR="$HOME/Library/Logs/Semantic Delay"
LOAD=1
MODE=install

while [ $# -gt 0 ]; do
  case "$1" in
    --python) PYTHON="$2"; shift 2 ;;
    --soulx-root) SOULX_ROOT="$2"; shift 2 ;;
    --backend) BACKEND="$2"; shift 2 ;;
    --prefix) PREFIX="$2"; shift 2 ;;
    --agents-dir) AGENTS_DIR="$2"; shift 2 ;;
    --label) LABEL="$2"; shift 2 ;;
    --sock) SOCK="$2"; shift 2 ;;
    --prompts-dir) PROMPTS_DIR="$2"; shift 2 ;;
    --log-dir) LOGDIR="$2"; shift 2 ;;
    --no-load) LOAD=0; shift ;;
    --status) MODE=status; shift ;;
    --uninstall) MODE=uninstall; shift ;;
    *) echo "unknown option: $1" >&2; exit 2 ;;
  esac
done

PLIST="$AGENTS_DIR/$LABEL.plist"
DOMAIN="gui/$(id -u)"
SRC="$HERE/helper"
[ -d "$SRC" ] || SRC="$HERE/../daemon"   # run from the bundle, not a package

say() { printf '%s\n' "$*"; }
fail() { printf 'NOT INSTALLED: %s\n' "$*" >&2; exit 1; }

status() {
  if launchctl print "$DOMAIN/$LABEL" >/dev/null 2>&1; then
    say "launchd: $LABEL is loaded"
  else
    say "launchd: $LABEL is not loaded"
  fi
  "$PYTHON" - "$PREFIX" "$SOCK" <<'PY'
import sys
sys.path.insert(0, sys.argv[1])
from client import DaemonClient
c = DaemonClient(sys.argv[2])
try:
    c.connect()
    h = c.hello()
    print("helper: answers at", sys.argv[2], "-", h.get("result", h))
except OSError as e:
    print("helper: no answer at", sys.argv[2], "-", e)
    sys.exit(1)
PY
}

case "$MODE" in
  status) status; exit $? ;;
  uninstall)
    launchctl bootout "$DOMAIN/$LABEL" 2>/dev/null && say "stopped $LABEL"
    rm -f "$PLIST" && say "removed $PLIST"
    say "kept the helper files in $PREFIX and the singers in ~/.local/share/semantic-delay"
    exit 0 ;;
esac

# --- check before touching anything ---
[ -x "$PYTHON" ] || fail "no Python at $PYTHON (pass --python, the soulx env's python)"
for f in semantic_delay_daemon.py soulx_backend.py client.py; do
  [ -f "$SRC/$f" ] || fail "missing $SRC/$f"
done
if [ "$BACKEND" = soulx ]; then
  [ -f "$SOULX_ROOT/pretrained_models/SoulX-Singer/model-svc.pt" ] \
    || fail "no model-svc.pt under $SOULX_ROOT/pretrained_models/SoulX-Singer (pass --soulx-root)"
  "$PYTHON" -c "import torch, numpy" 2>/dev/null \
    || fail "$PYTHON cannot import torch and numpy"
fi
say "checked: python, helper files, backend $BACKEND"

# --- copy ---
mkdir -p "$PREFIX" "$LOGDIR" "$AGENTS_DIR" || fail "cannot make folders"
cp "$SRC/semantic_delay_daemon.py" "$SRC/soulx_backend.py" "$SRC/client.py" "$PREFIX/" || fail "copy failed"
say "copied the helper to $PREFIX"

# --- the plist ---
xml() { printf '%s' "$1" | sed -e 's/&/\&amp;/g' -e 's/</\&lt;/g' -e 's/>/\&gt;/g'; }
cat > "$PLIST" <<EOF
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
  <key>Label</key><string>$(xml "$LABEL")</string>
  <key>ProgramArguments</key>
  <array>
    <string>$(xml "$PYTHON")</string>
    <string>$(xml "$PREFIX/semantic_delay_daemon.py")</string>
    <string>--backend</string><string>$(xml "$BACKEND")</string>
    <string>--soulx-root</string><string>$(xml "$SOULX_ROOT")</string>
    <string>--sock</string><string>$(xml "$SOCK")</string>
    <string>--prompts-dir</string><string>$(xml "$PROMPTS_DIR")</string>
    <string>--pidfile</string><string>$(xml "$(dirname "$SOCK")/daemon.pid")</string>
  </array>
  <key>WorkingDirectory</key><string>$(xml "$PREFIX")</string>
  <key>EnvironmentVariables</key>
  <dict>
    <key>PYTORCH_ENABLE_MPS_FALLBACK</key><string>1</string>
    <key>PYTHONUNBUFFERED</key><string>1</string>
  </dict>
  <key>RunAtLoad</key><true/>
  <key>KeepAlive</key><dict><key>SuccessfulExit</key><false/></dict>
  <key>ThrottleInterval</key><integer>30</integer>
  <key>ProcessType</key><string>Interactive</string>
  <key>StandardOutPath</key><string>$(xml "$LOGDIR/helper.log")</string>
  <key>StandardErrorPath</key><string>$(xml "$LOGDIR/helper.log")</string>
</dict>
</plist>
EOF
plutil -lint "$PLIST" >/dev/null || fail "the plist did not lint: $PLIST"
say "wrote $PLIST"

if [ "$LOAD" = 1 ]; then
  launchctl bootout "$DOMAIN/$LABEL" 2>/dev/null
  launchctl bootstrap "$DOMAIN" "$PLIST" || fail "launchctl would not load $PLIST"
  say "started $LABEL; the model takes about 15 s to load. Log: $LOGDIR/helper.log"
  say "check it with: $0 --status"
else
  say "not started (--no-load)"
fi
say "INSTALLED"
