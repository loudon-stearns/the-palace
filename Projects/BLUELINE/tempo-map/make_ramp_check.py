"""Write ramp-check/Ramp check.als: the one-click proof that the reader reads Live's ramp right.

demo-set.als ramps 96 to 150 bpm over bars 9 to 12. The reader assumes Live ramps tempo in a straight
line against beats, the way its tempo lane is drawn. The obvious rival is a straight line against
seconds. Over this ramp the two disagree by 96 ms at its end, and the whole drop after it sits 96 ms
apart: a clear flam, and a gap you can see on the grid.

So the Set carries one audio track holding ramp-check.wav with Warp off, laid at bar 1. Warp off
means Live plays it in plain seconds and cannot bend it to its own clock, so its clicks are a
measurement, not a copy. Two voices:

    left,  high (2 kHz)   every beat where the reader says it falls (a straight line in beats)
    right, low  (500 Hz)  every beat where the rival says it falls (a straight line in seconds)

Open the Set, switch on the metronome, press play. Through bars 1 to 8 both voices sit on Live's
click (nothing ramps there). From bar 9 they part. The voice still on Live's metronome through
bars 13 to 17 is the model Live uses; the waveform's left-channel spikes should also sit on the
grid lines there. If it is the left, the reader holds.

    python3 make_ramp_check.py          # writes ramp-check/ramp-check.wav and ramp-check/Ramp check.als
"""
import gzip, math, os, re, struct, sys, wave

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from tempo_map import TempoMap
from cut import beats_between

OUT = os.path.join(HERE, "ramp-check")
SHELLS = os.path.join(HERE, "..", "..", "Splice Instrument Forge", "workshop", "move-7-shells", "shells")
POINTEES = re.compile(r'<(AutomationTarget|[A-Za-z]*ModulationTarget|Pointee|ControllerTargets\.\d+) Id="(\d+)"')
SR = 48000
TAIL = 2.0                                   # seconds of silence after the end locator


def rival_seconds(tm, beat):
    """The rival model: within a ramp, tempo is a straight line against seconds, not beats.
    A ramp of B beats from v0 to v1 then lasts T = 120·B / (v0 + v1) s, and b(t) = v0·t/60 + (v1−v0)·t²/(120·T)."""
    t = 0.0
    for b0, v0, b1, v1 in tm.segs:
        end = min(beat, b1)
        if end <= b0:
            break
        db = end - b0
        if b1 == math.inf or abs(v1 - v0) < 1e-12:
            t += 60.0 * db / v0
        else:
            T = 120.0 * (b1 - b0) / (v0 + v1)
            a, b, c = (v1 - v0) / (120.0 * T), v0 / 60.0, -db     # a·t² + b·t + c = 0
            t += (-b + math.sqrt(b * b - 4 * a * c)) / (2 * a)
        if beat <= b1:
            break
    return t


def element(xml, tag, start=0):
    """Nesting-aware: the whole <tag …>…</tag> (or <tag … />) from start, as (begin, end)."""
    m = re.compile(r"<%s(?=[\s/>])" % tag).search(xml, start)
    if not m:
        return None
    depth, pos = 0, m.start()
    for t in re.compile(r"<(/?)%s(?=[\s/>])[^>]*?(/?)>" % tag).finditer(xml, pos):
        if t.group(1):
            depth -= 1
            if depth == 0:
                return m.start(), t.end()
        elif not t.group(2):
            depth += 1
        elif depth == 0:
            return m.start(), t.end()
    raise ValueError("unclosed <%s>" % tag)


def swap(xml, tag, text, within=None):
    lo, hi = within or (0, len(xml))
    s, e = element(xml, tag, lo)
    assert e <= hi, tag
    return xml[:s] + text + xml[e:]


def write_wav(tm, path):
    end = tm.sections[-1][0]
    n = int(math.ceil((tm.seconds_at(end) + TAIL) * SR))
    left, right = [0.0] * n, [0.0] * n
    for b, down in beats_between(tm, 0.0, end + 1e-6):
        for buf, t, f in ((left, tm.seconds_at(b), 2000.0), (right, rival_seconds(tm, b), 500.0)):
            s0, amp = int(round(t * SR)), (0.9 if down else 0.5)
            for i in range(int(0.025 * SR)):
                if s0 + i < n:
                    buf[s0 + i] += amp * math.sin(2 * math.pi * f * i / SR) * math.exp(-i / (0.004 * SR))
    with wave.open(path, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes(b"".join(struct.pack("<hh", int(max(-1, min(1, l)) * 32767), int(max(-1, min(1, r)) * 32767))
                               for l, r in zip(left, right)))
    return n


def audio_clip(wav_name, wav_abs, frames, seconds, beats):
    c = open(os.path.join(SHELLS, "AudioClip.xml"), encoding="utf-8").read().strip()
    c = re.sub(r'^<AudioClip Id="\d+" Time="[^"]+">', '<AudioClip Id="0" Time="0">', c)
    c = re.sub(r'<CurrentStart Value="[^"]*" />', '<CurrentStart Value="0" />', c, count=1)
    c = re.sub(r'<CurrentEnd Value="[^"]*" />', '<CurrentEnd Value="%r" />' % beats, c, count=1)
    # Warp off: Live keeps an unwarped clip's loop in seconds.
    c = swap(c, "Loop", "<Loop>\n<LoopStart Value=\"0\" />\n<LoopEnd Value=\"%r\" />\n<StartRelative Value=\"0\" />\n"
             "<LoopOn Value=\"false\" />\n<OutMarker Value=\"%r\" />\n<HiddenLoopStart Value=\"0\" />\n"
             "<HiddenLoopEnd Value=\"%r\" />\n</Loop>" % (seconds, seconds, seconds))
    c = re.sub(r'<Name Value="[^"]*" />', '<Name Value="ramp check: left = reader, right = rival" />', c, count=1)
    c = re.sub(r'<Color Value="-?\d+" />', '<Color Value="17" />', c, count=1)
    c = re.sub(r"<Envelopes>[\s\S]*?</Envelopes>", "<Envelopes>\n<Envelopes />\n</Envelopes>", c, count=1)
    c = re.sub(r'<FollowActionEnabled Value="true" />', '<FollowActionEnabled Value="false" />', c)
    c = re.sub(r'<IsWarped Value="[^"]*" />', '<IsWarped Value="false" />', c, count=1)
    st = os.stat(wav_abs)
    c = swap(c, "SampleRef", "<SampleRef>\n<FileRef>\n<RelativePathType Value=\"1\" />\n<RelativePath Value=\"%s\" />\n"
             "<Path Value=\"%s\" />\n<Type Value=\"2\" />\n<LivePackName Value=\"\" />\n<LivePackId Value=\"\" />\n"
             "<OriginalFileSize Value=\"%d\" />\n<OriginalCrc Value=\"0\" />\n<SourceHint Value=\"\" />\n</FileRef>\n"
             "<LastModDate Value=\"%d\" />\n<SourceContext />\n<SampleUsageHint Value=\"0\" />\n"
             "<DefaultDuration Value=\"%d\" />\n<DefaultSampleRate Value=\"%d\" />\n<SamplesToAutoWarp Value=\"0\" />\n"
             "</SampleRef>" % (wav_name, wav_abs, st.st_size, int(st.st_mtime), frames, SR))
    c = re.sub(r"<Onsets>[\s\S]*?</Onsets>", "<Onsets>\n<UserOnsets />\n<HasUserOnsets Value=\"false\" />\n</Onsets>", c, count=1)
    c = swap(c, "WarpMarkers", "<WarpMarkers>\n<WarpMarker Id=\"0\" SecTime=\"0\" BeatTime=\"0\" />\n"
             "<WarpMarker Id=\"1\" SecTime=\"%r\" BeatTime=\"%r\" />\n</WarpMarkers>" % (seconds, beats))
    c = re.sub(r"<SavedWarpMarkersForStretched>[\s\S]*?</SavedWarpMarkersForStretched>", "<SavedWarpMarkersForStretched />", c)
    c = re.sub(r'<SampleVolume Value="[^"]*" />', '<SampleVolume Value="1" />', c)
    c = re.sub(r'<MarkersGenerated Value="[^"]*" />', '<MarkersGenerated Value="false" />', c)
    c = c.replace('<IsSongTempoLeader Value="true" />', '<IsSongTempoLeader Value="false" />')
    assert '<IsWarped Value="false" />' in c and "<LoopOn Value=\"false\" />" in c
    return c


def write_set(tm, path, wav_abs, frames):
    xml = gzip.open(os.path.join(HERE, "demo-set.als"), "rt", encoding="utf-8").read()
    nxt = int(re.search(r'<NextPointeeId Value="(\d+)" />', xml).group(1))
    t = open(os.path.join(SHELLS, "AudioTrack.xml"), encoding="utf-8").read().strip()
    t = re.sub(r'^<AudioTrack Id="\d+"', '<AudioTrack Id="20"', t)
    ids = iter(range(nxt, nxt + 100000))
    t = POINTEES.sub(lambda m: '<%s Id="%d"' % (m.group(1), next(ids)), t)
    nxt = next(ids)
    t = re.sub(r'<EffectiveName Value="[^"]*" />', '<EffectiveName Value="ramp check" />', t, count=1)
    t = re.sub(r'<UserName Value="[^"]*" />', '<UserName Value="ramp check" />', t, count=1)
    t = re.sub(r"<Sends>[\s\S]*?</Sends>", "<Sends />", t)
    t = re.sub(r"<AutomationEnvelopes>[\s\S]*?</AutomationEnvelopes>", "<AutomationEnvelopes>\n<Envelopes />\n</AutomationEnvelopes>", t, count=1)
    seconds = frames / SR
    clip = audio_clip(os.path.basename(wav_abs), wav_abs, frames, seconds, tm.beat_at_seconds(seconds))
    s, e = element(t, "Sample")
    sample = t[s:e]
    a, b = element(sample, "ArrangerAutomation")
    arr = sample[a:b].replace("<Events />", "<Events>\n%s\n</Events>" % clip, 1)
    assert "<AudioClip " in arr
    t = t[:s] + sample[:a] + arr + sample[b:] + t[e:]
    xml = swap(xml, "Tracks", "<Tracks>\n%s\n</Tracks>" % t)
    xml = re.sub(r"<SendsPre>[\s\S]*?</SendsPre>", "<SendsPre />", xml)
    xml = re.sub(r'<NextPointeeId Value="\d+" />', '<NextPointeeId Value="%d" />' % nxt, xml, count=1)
    xml = re.sub(r'<SelectedDocumentViewInMainWindow Value="\d" />', '<SelectedDocumentViewInMainWindow Value="0" />', xml)
    got = [int(m.group(2)) for m in POINTEES.finditer(xml)]
    assert len(got) == len(set(got)) and max(got) < nxt, "pointee ids must be unique and below NextPointeeId"
    if os.path.exists(path):
        os.remove(path)
    with gzip.open(path, "wt", encoding="utf-8") as f:
        f.write(xml)
    return len(got)


def report(tm):
    print("  %-12s %10s %10s %8s" % ("beat", "reader s", "rival s", "apart"))
    for bar in (1, 5, 9, 10, 11, 12, 13, 17):
        b = tm.beat_of(bar, 1)
        r, v = tm.seconds_at(b), rival_seconds(tm, b)
        print("  bar %-8d %10.4f %10.4f %6.0f ms" % (bar, r, v, (r - v) * 1000))


if __name__ == "__main__":
    tm = TempoMap.from_set(os.path.join(HERE, "demo-set.als"))
    os.makedirs(OUT, exist_ok=True)
    wav = os.path.join(OUT, "ramp-check.wav")
    frames = write_wav(tm, wav)
    n = write_set(tm, os.path.join(OUT, "Ramp check.als"), wav, frames)
    print("ramp-check.wav: %.2f s stereo; Ramp check.als: one audio track, Warp off, %d pointees, all unique" % (frames / SR, n))
    report(tm)
