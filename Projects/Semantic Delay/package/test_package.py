"""Semantic Delay — test the package the way a fresh install meets it.

Unzips dist/Semantic Delay <v>.zip into a scratch folder, installs the plugin
and the helper from it into scratch folders (a test label, its own socket,
singers, logs), lets launchd start the helper with the real model, sings one
phrase through it, kills it to see launchd bring it back, then uninstalls and
checks nothing is left running. Nothing it does touches the real install.

    ~/miniconda3/envs/soulx/bin/python test_package.py   →  proofs/package-<v>/
"""
from __future__ import annotations

import json
import os
import shutil
import signal
import subprocess
import sys
import tempfile
import time
from pathlib import Path

import librosa
import numpy as np
import soundfile as sf

HERE = Path(__file__).resolve().parent
BUNDLE = HERE.parent
VERSION = json.loads((BUNDLE / "plugin/plugin.json").read_text())["version"]
NAME = f"Semantic Delay {VERSION}"
ZIP = HERE / "dist" / f"{NAME}.zip"
OUT = HERE / "proofs" / f"package-{VERSION}"
SOULX = Path.home() / "Documents/soulx/SoulX-Singer"
LABEL = "com.LoudonLive.SemanticDelay.helper.packagetest"
DOMAIN = f"gui/{os.getuid()}"
SR = 44100


def run(*cmd, **kw):
    r = subprocess.run([str(c) for c in cmd], capture_output=True, text=True, **kw)
    return r.returncode, (r.stdout + r.stderr).strip()


def launchd_pid():
    code, out = run("launchctl", "print", f"{DOMAIN}/{LABEL}")
    if code != 0:
        return None
    for line in out.splitlines():
        if line.strip().startswith("pid ="):
            return int(line.split("=")[1])
    return 0


def wait_hello(client_cls, sock, want_loaded, timeout=120):
    t0 = time.monotonic()
    while time.monotonic() - t0 < timeout:
        try:
            with client_cls(sock) as c:
                h = c.hello()
            if not want_loaded or h["model"]["loaded"]:
                return h, time.monotonic() - t0
        except (OSError, KeyError):
            pass
        time.sleep(0.5)
    raise TimeoutError(f"no {'loaded ' if want_loaded else ''}hello at {sock} in {timeout}s")


def main() -> int:
    if not ZIP.exists():
        sys.exit(f"no {ZIP}: run ./make-package.sh first")
    OUT.mkdir(parents=True, exist_ok=True)
    scratch = Path(tempfile.mkdtemp(prefix="sd-pkg-"))
    sock = Path(tempfile.mkdtemp(prefix="sd-pkg-run-", dir="/tmp")) / "daemon.sock"
    checks: list[dict] = []

    def check(name, ok, detail=""):
        checks.append({"check": name, "passed": bool(ok), "detail": detail})
        print(("PASS " if ok else "FAIL ") + name + (f" — {detail}" if detail else ""), flush=True)
        return ok

    code, out = run("ditto", "-x", "-k", ZIP, scratch)
    pkg = scratch / NAME
    check("the zip unpacks", code == 0 and pkg.is_dir(), str(pkg))

    plugdest = scratch / "Plug-Ins"
    code, out = run(pkg / "install-plugin.sh", "--dest", plugdest)
    vst, au = plugdest / "VST3/Semantic Delay.vst3", plugdest / "Components/Semantic Delay.component"
    check("install-plugin.sh copies the VST3 and AU", code == 0 and vst.is_dir() and au.is_dir(), out.splitlines()[-1] if out else "")
    for b in (vst, au):
        c2, o2 = run("codesign", "--verify", "--deep", "--strict", b)
        check(f"{b.suffix[1:].upper()} signature holds after the copy", c2 == 0, o2 or "valid")

    prefix, agents, prompts, logs = (scratch / d for d in ("helper", "LaunchAgents", "prompts", "logs"))
    # it must refuse cleanly when the model is missing, and change nothing
    code, out = run(pkg / "install-helper.sh", "--soulx-root", scratch / "nowhere", "--prefix", prefix,
                    "--agents-dir", agents, "--label", LABEL, "--sock", sock, "--no-load")
    check("install-helper.sh refuses with no model, and writes nothing",
          code != 0 and "NOT INSTALLED" in out and not prefix.exists() and not agents.exists(), out)

    t_install = time.monotonic()
    code, out = run(pkg / "install-helper.sh", "--prefix", prefix, "--agents-dir", agents,
                    "--label", LABEL, "--sock", sock, "--prompts-dir", prompts, "--log-dir", logs)
    check("install-helper.sh installs and starts the helper", code == 0 and "INSTALLED" in out, out.splitlines()[-1])
    report: dict = {"version": VERSION, "zip_bytes": ZIP.stat().st_size, "install_output": out}
    try:
        sys.path.insert(0, str(prefix))
        from client import DaemonClient  # the copy the installer made

        pid1 = launchd_pid()
        check("launchd holds the helper", bool(pid1), f"pid {pid1}")
        h, secs = wait_hello(DaemonClient, sock, want_loaded=True)
        report["hello"] = {"device": h["model"]["device"], "loaded": h["model"]["loaded"],
                           "seconds_from_install_to_ready": round(time.monotonic() - t_install, 1)}
        check("the model loads under launchd", h["model"]["loaded"], f"device {h['model']['device']}, "
              f"ready {report['hello']['seconds_from_install_to_ready']} s after install")

        # one phrase through the launchd helper: the model runs on the GPU from a login agent
        prompt, _ = librosa.load(str(SOULX / "example/audio/zh_prompt.mp3"), sr=SR)
        full, _ = librosa.load(str(SOULX / "example/audio/music.mp3"), sr=SR)
        phrase = full[int(10.0 * SR): int(14.0 * SR)].astype(np.float32)
        with DaemonClient(sock) as c:
            reg = c.prompts_register("packagetest.singer", "SoulX example singer",
                                     prompt.astype(np.float32).tobytes(), SR)
            r = c.convert("packagetest.singer", phrase.tobytes(), SR, n_steps=16, output_sample_rate=SR)
        sung = np.frombuffer(r.audio_out, dtype=np.float32)
        sf.write(OUT / "phrase-in.wav", phrase, SR, subtype="PCM_16")
        sf.write(OUT / "phrase-sung-by-launchd-helper.wav", sung, SR, subtype="PCM_16")
        n = min(len(sung), len(phrase))
        corr = float(np.corrcoef(sung[:n], phrase[:n])[0, 1]) if n else 1.0
        report["convert"] = {"registered": reg.get("f0_cached"), "seconds_in": round(len(phrase) / SR, 2),
                             "seconds_out": round(len(sung) / SR, 2), "rtf": round(r.rtf, 2),
                             "wall_clock_ms": r.wall_clock_ms, "waveform_corr_with_input": round(corr, 3),
                             "peak": round(float(np.abs(sung).max()), 3)}
        check("a phrase is sung through the launchd helper",
              abs(len(sung) - len(phrase)) < SR // 10 and abs(corr) < 0.5 and np.abs(sung).max() > 0.01,
              f"{report['convert']['seconds_out']} s out, RTF {r.rtf:.2f}, waveform corr with the input {corr:.3f}")

        # kill it hard: launchd should bring it back on its own
        os.kill(pid1, signal.SIGKILL)
        t_kill = time.monotonic()
        pid2 = None
        while time.monotonic() - t_kill < 60:
            p = launchd_pid()
            if p and p != pid1:
                pid2 = p
                break
            time.sleep(0.5)
        h2, _ = wait_hello(DaemonClient, sock, want_loaded=True) if pid2 else (None, 0)
        report["restart"] = {"old_pid": pid1, "new_pid": pid2, "seconds_to_ready_again": round(time.monotonic() - t_kill, 1)}
        check("launchd restarts the helper after a crash, and it loads again",
              bool(pid2) and h2 is not None, f"pid {pid1} → {pid2}, ready again in {report['restart']['seconds_to_ready_again']} s")
        with DaemonClient(sock) as c:
            ids = [p["id"] for p in c.prompts_list().get("prompts", [])]
        check("the singer survives the restart", "packagetest.singer" in ids, ", ".join(ids))

        code, out = run(pkg / "install-helper.sh", "--status", "--prefix", prefix, "--label", LABEL, "--sock", sock)
        check("--status sees it", code == 0 and "answers" in out, out.splitlines()[-1][:160])
    finally:
        code, out = run(pkg / "install-helper.sh", "--uninstall", "--prefix", prefix,
                        "--agents-dir", agents, "--label", LABEL)
        time.sleep(2)
        gone = launchd_pid() is None
        check("--uninstall stops it and removes the plist",
              code == 0 and gone and not (agents / f"{LABEL}.plist").exists(), out.replace("\n", "; "))
        check("nothing answers on the socket afterwards", not sock.exists() or _dead(sock))
        if (logs / "helper.log").exists():
            shutil.copy(logs / "helper.log", OUT / "helper-under-launchd.log")
        report["checks"] = checks
        report["passed"] = all(c["passed"] for c in checks)
        (OUT / "report.json").write_text(json.dumps(report, indent=2) + "\n")
        shutil.rmtree(scratch, ignore_errors=True)
        shutil.rmtree(sock.parent, ignore_errors=True)
    print("ALL PASSED" if report["passed"] else "SOME FAILED", "→", OUT / "report.json")
    return 0 if report["passed"] else 1


def _dead(sock: Path) -> bool:
    import socket as s
    x = s.socket(s.AF_UNIX, s.SOCK_STREAM)
    try:
        x.connect(str(sock))
        return False
    except OSError:
        return True
    finally:
        x.close()


if __name__ == "__main__":
    sys.exit(main())
