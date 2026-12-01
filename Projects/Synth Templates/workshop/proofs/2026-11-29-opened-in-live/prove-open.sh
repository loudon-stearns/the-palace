#!/bin/zsh
# prove-open.sh <set.als> <tag>: open the Set in Live 12, read Live's log for what loaded, one capture, quit. No playback.
set -u
H="${0:A:h}"; SET="$1"; TAG="$2"
for t in postkey windows; do [ -x "$H/bin/$t" ] || swiftc -O "$H/bin/$t.swift" -o "$H/bin/$t" || exit 1; done   # binaries are not committed
LOG="$HOME/Library/Preferences/Ableton/Live 12.4.16/Log.txt"
say() { echo "$(date +%H:%M:%S) $*"; }
BEFORE="$(osascript -e 'tell application "System Events" to get name of first process whose frontmost is true' 2>/dev/null)"
say "frontmost before: $BEFORE"
N0=$(wc -l < "$LOG")
OLD="$(pgrep -f 'Ableton Live 12 Suite.app/Contents/MacOS/Live' | tr '\n' ' ')"
open -n -a "Ableton Live 12 Suite" "$SET"
sleep 4
PID=""
for p in $(pgrep -f 'Ableton Live 12 Suite.app/Contents/MacOS/Live'); do case " $OLD " in *" $p "*) ;; *) PID=$p;; esac; done
say "instance pid: $PID (others: $OLD)"
[ -z "$PID" ] && { say "no new instance"; exit 1; }
NAME="$(basename "$SET" .als)"
# Wait on Live's own log, not the window: on a locked screen the window has no name and nothing can be captured.
# A recovery question ("Live unexpectedly quit while you were working on …") is modal, and keys can't reach it in a background Live:
# the Set never loads. A SIGTERM below leaves Live's CrashDetection.cfg at "Running", so the next open asks (2026-12-01, after the
# acid bass proof of 2026-11-29). Stop at once, end only this instance, and say so: the question is Loudon's to answer, once, in his Live.
LOADED=""
for i in $(seq 1 120); do
  tail -n +$((N0+1)) "$LOG" | grep -q "Loading command-line document: done" && { LOADED=1; break; }
  if tail -n +$((N0+1)) "$LOG" | grep -q "Message Box: Live unexpectedly quit"; then
    say "Live is asking to recover a crashed Set: $(tail -n +$((N0+1)) "$LOG" | grep -o 'working on the Live Set "[^"]*"' | head -1)"
    kill -TERM "$PID"; say "ended this instance; answer the recovery question once in Live, then run this again"; exit 2
  fi
  sleep 2
done
[ -z "$LOADED" ] && { say "the document never logged done in 240 s"; kill -TERM "$PID"; exit 3; }
say "document loaded after $((i*2)) s"
sleep 8
osascript -e "tell application \"System Events\" to set frontmost of (first process whose unix id is $PID) to true" >/dev/null 2>&1
sleep 2
screencapture -x "$H/$TAG-open.png"; say "captured (open)"
# Keep only the load lines: the full log carries licence keys and must never be committed.
tail -n +$((N0+1)) "$LOG" | grep -E "Loading document|VST3: |Vst3: |Loaded document|Loading command-line document: done" > "$H/$TAG-live-log.txt"
"$H/bin/postkey" "$PID" 12 cmd >/dev/null; say "cmd+Q: quit"
for i in $(seq 1 15); do kill -0 "$PID" 2>/dev/null || break; sleep 1; done
# A freshly written Set asks to be saved on quit, and keys posted to a background Live never reach that dialog.
# Once Live has logged OnQuit, SIGTERM finishes the quit and leaves the Set unchanged, but it can leave a crash-recovery entry: the acid
# bass proof of 2026-11-29 did, and the next open stopped on the recovery question (above).
if kill -0 "$PID" 2>/dev/null; then
  screencapture -x "$H/$TAG-quit-dialog.png" 2>/dev/null
  if tail -n +$((N0+1)) "$LOG" | grep -q "Begin OnQuit"; then kill -TERM "$PID"; sleep 5; say "save dialog left open; SIGTERM after OnQuit"; else say "instance still running after 15 s, no OnQuit logged: quit it by hand"; fi
else say "instance quit after $i s"; fi
case "$BEFORE" in ""|loginwindow|Live) ;; *) osascript -e "tell application \"$BEFORE\" to activate" >/dev/null 2>&1;; esac
say "done"
