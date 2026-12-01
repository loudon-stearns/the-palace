#!/usr/bin/env python3
"""Synth Templates — the state a VST3 plugin hands Live, for each synth whose preset this project wrote, so a Live Set can
load the plugin itself with the preset in it, not a Sampler playing its render.

Usage: ~/.venvs/palace-vital/bin/python plugin-states.py <sitting folder> [vital=<.vital>] [serum=<.SerumPreset>] [card=pluck-bass | acid-bass | moog-bass]
  writes <synth>.component (and <synth>.controller when the plugin keeps one) and plugins.json into the sitting folder;
  on-live.mjs puts the plugin on its track when it finds them.

Live keeps a VST3 instrument's state as the plugin's own IComponent bytes (ProcessorState) and IEditController bytes
(ControllerState), hex. pedalboard hosts the VST3 through JUCE, whose state is XML holding the same two byte strings in JUCE's
6-bit encoding, so the bytes Live wants are read straight out of pedalboard once the preset is loaded. Read from two of
Loudon's own Sets on 2026-11-29: Serum 2's ProcessorState begins XferJson with a "processor" header and its ControllerState
XferJson with a "controller" one; Vital's ProcessorState is a VST2-style fxb (VstW, CcnK, FBCh 'Vita'), the preset JSON
inside, a JUCEPrivateData trailer, and no ControllerState. The class ids are from those same Sets.

The check: a fresh plugin given only the extracted component bytes must play what the preset played, the take the sitting
was built from. Each synth's render here is compared with its own take by correlation and by the level of the difference.
"""
import sys, re, json, struct, pathlib, importlib.util
import numpy as np, pedalboard, yaml
from scipy.io import wavfile

HERE = pathlib.Path(__file__).parent
sys.path.insert(0, str(HERE.parents[1] / "Generative Preset Development" / "vital"))
from juceb64 import dec, enc

def mod(name):
    spec = importlib.util.spec_from_file_location(name.replace("-", "_"), HERE / f"{name}.py"); m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m); return m

UID = {"vital": [1448301654, 1769234806, 1769234796, 0],              # from Loudon's Finallyv4 Set (Vital 1.5.5, VST3)
       "serum": [1448297816, 1718833267, 1701999981, 540147712]}     # from Loudon's Enjoy the Silence Remix Set (Serum 2, VST3)
NAME = {"vital": "Vital", "serum": "Serum 2"}


def parts(plugin):
    s = plugin.raw_state[8:].decode()
    get = lambda tag: (lambda m: dec(m.group(1)) if m and m.group(1) else None)(re.search(rf"<{tag}>([^<]*)</{tag}>", s))
    return get("IComponent"), get("IEditController")


def put_component(plugin, comp):
    x = plugin.raw_state[8:].decode().rstrip("\x00")
    x = re.sub(r"<IComponent>[^<]*</IComponent>", "<IComponent>" + enc(comp) + "</IComponent>", x)
    body = x.encode() + b"\x00"; plugin.raw_state = b"VC2!" + struct.pack("<I", len(body) - 1) + body


def same(a, b):
    """correlation and the difference's level under the take, after the one gain that best matches them"""
    n = min(a.shape[-1], b.shape[-1]); a = a[..., :n].mean(0); b = b[..., :n].mean(0)
    g = float(a @ b / (b @ b)); d = a - g * b
    return round(float(np.corrcoef(a, b)[0, 1]), 5), round(float(20 * np.log10(np.sqrt(np.mean(d ** 2)) / np.sqrt(np.mean(a ** 2)) + 1e-12)), 1)


def take(path):
    sr, x = wavfile.read(path); x = x.astype(np.float64) / 32768.0
    return (x.T if x.ndim == 2 else x[None, :]), sr


def main():
    out = pathlib.Path(sys.argv[1]).resolve(); args = dict(a.split("=", 1) for a in sys.argv[2:])
    cid = args.pop("card", "house-bass"); card = yaml.safe_load(open(HERE / "cards" / f"{cid}.yaml")); report = {}
    if cid != "house-bass": return line(out, cid, card, args)
    if "vital" in args:
        V = mod("on-vital"); vh = V.vh; preset = json.load(open(args["vital"]))
        notes, vel = V.schedule(card)
        p = pedalboard.load_plugin(vh.VST); x0 = V.render(p, preset, notes, vel); comp, ctrl = parts(p)
        q = pedalboard.load_plugin(vh.VST); put_component(q, comp); q.reset()
        # on-vital's render loads a preset first; play the bare state on the same schedule, half a second of lead dropped
        import mido
        lead = 0.5; msgs = []
        for on, off in notes:
            msgs += [mido.Message("note_on", note=36, velocity=vel, time=on + lead), mido.Message("note_off", note=36, velocity=0, time=off + lead)]
        q.reset(); x1 = q(msgs, duration=2.5 + lead, sample_rate=V.SR, num_channels=2)[:, int(lead * V.SR):]
        t, _ = take(pathlib.Path(args["vital"]).with_name("house-bass-vital.wav"))
        report["vital"] = {"name": NAME["vital"], "vst3": vh.VST, "uid": UID["vital"], "preset": str(pathlib.Path(args["vital"]).resolve()),
                           "component_bytes": len(comp), "controller_bytes": len(ctrl) if ctrl else 0,
                           "state_vs_preset": same(x0, x1), "state_vs_take": same(t, x1),
                           "preset_name": V.vh.current(q).get("preset_name")}
        (out / "vital.component").write_bytes(comp)
        if ctrl: (out / "vital.controller").write_bytes(ctrl)
    if "serum" in args:
        S = mod("on-serum"); notes, vel = S.schedule(card)
        p = pedalboard.load_plugin(S.VST, plugin_name=S.PLUG)
        meta, ver, _ = S.xfer_unpack(S.get_chunk(p)); _, _, pobj = S.xfer_unpack(pathlib.Path(args["serum"]).read_bytes())
        S.put_chunk(p, S.xfer_pack(meta, ver, pobj)); x0 = S.render(p, notes, vel); comp, ctrl = parts(p)
        q = pedalboard.load_plugin(S.VST, plugin_name=S.PLUG); put_component(q, comp); x1 = S.render(q, notes, vel)
        t, _ = take(pathlib.Path(args["serum"]).with_name("house-bass-serum.wav"))
        report["serum"] = {"name": NAME["serum"], "vst3": S.VST, "uid": UID["serum"], "preset": str(pathlib.Path(args["serum"]).resolve()),
                           "component_bytes": len(comp), "controller_bytes": len(ctrl) if ctrl else 0,
                           "state_vs_preset": same(x0, x1), "state_vs_take": same(t, x1),
                           "shows": {k: q.parameters[k].string_value.strip() for k in ["filter_1_type", "filter_1_freq_hz", "env_2_decay", "mod_1_amount", "a_wt_pos", "mono_toggle"]}}
        (out / "serum.component").write_bytes(comp)
        if ctrl: (out / "serum.controller").write_bytes(ctrl)
    json.dump(report, open(out / "plugins.json", "w"), indent=1)
    print(json.dumps(report, indent=1))


def line(out, cid, card, args):
    """a card whose line has its own pitches and velocities: on-plugins.py's schedule and render for the pluck bass, on-acid.py's (with
    its tied notes) for the acid bass, the same check"""
    P = mod({"acid-bass": "on-acid", "moog-bass": "on-moog"}.get(cid, "on-plugins")); notes = P.schedule(card); report = {}
    if "vital" in args:
        vh = P.vh; preset = json.load(open(args["vital"]))
        p = pedalboard.load_plugin(vh.VST); vh.load(p, preset); x0 = P.render(p, notes); comp, ctrl = parts(p)
        q = pedalboard.load_plugin(vh.VST); put_component(q, comp); x1 = P.render(q, notes)
        t, _ = take(pathlib.Path(args["vital"]).with_name(f"{cid}-vital.wav"))
        report["vital"] = {"name": NAME["vital"], "vst3": vh.VST, "uid": UID["vital"], "preset": str(pathlib.Path(args["vital"]).resolve()),
                           "component_bytes": len(comp), "controller_bytes": len(ctrl) if ctrl else 0,
                           "state_vs_preset": same(x0, x1), "state_vs_take": same(t, x1), "preset_name": vh.current(q).get("preset_name")}
        (out / "vital.component").write_bytes(comp)
        if ctrl: (out / "vital.controller").write_bytes(ctrl)
    if "serum" in args:
        S = P.os_; p = pedalboard.load_plugin(S.VST, plugin_name=S.PLUG)
        meta, ver, _ = S.xfer_unpack(S.get_chunk(p)); _, _, pobj = S.xfer_unpack(pathlib.Path(args["serum"]).read_bytes())
        S.put_chunk(p, S.xfer_pack(meta, ver, pobj)); x0 = P.render(p, notes); comp, ctrl = parts(p)
        q = pedalboard.load_plugin(S.VST, plugin_name=S.PLUG); put_component(q, comp); x1 = P.render(q, notes)
        t, _ = take(pathlib.Path(args["serum"]).with_name(f"{cid}-serum.wav"))
        report["serum"] = {"name": NAME["serum"], "vst3": S.VST, "uid": UID["serum"], "preset": str(pathlib.Path(args["serum"]).resolve()),
                           "component_bytes": len(comp), "controller_bytes": len(ctrl) if ctrl else 0,
                           "state_vs_preset": same(x0, x1), "state_vs_take": same(t, x1),
                           "shows": {k: q.parameters[k].string_value.strip() for k in ["filter_1_type", "filter_1_freq_hz", "env_2_decay", "mod_1_amount", "mod_2_amount", "a_wt_pos", "mono_toggle"]}}
        (out / "serum.component").write_bytes(comp)
        if ctrl: (out / "serum.controller").write_bytes(ctrl)
    for k in report: report[k]["preset_name"] = f"{card['name']} (Synth Templates)"
    json.dump(report, open(out / "plugins.json", "w"), indent=1)
    print(json.dumps(report, indent=1))


if __name__ == "__main__":
    main()
