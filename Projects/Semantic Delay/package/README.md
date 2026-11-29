# Semantic Delay — the package

The plugin, with the helper installed on its own: the packaging move of the
plan, in its first form. Made 2026-11-19.

```bash
./make-package.sh                                    # → dist/Semantic Delay 0.1.0.zip (4.4 MB)
~/miniconda3/envs/soulx/bin/python test_package.py   # → proofs/package-0.1.0/report.json
```

## What is in the zip

| file | what it does |
|---|---|
| `Semantic Delay.vst3`, `.component` | the built, signed plugin, taken from `../plugin/build` (never rebuilt here) |
| `install-plugin.sh` | copies both into `~/Library/Audio/Plug-Ins` and clears a download quarantine |
| `install-helper.sh` | checks the soulx Python and the SoulX weights, copies the helper, and hands launchd a login agent (`com.LoudonLive.SemanticDelay.helper`) that runs it at every login and restarts it if it dies. `--status`, `--uninstall` |
| `helper/` | the helper's three Python files and its contract (RPC v0.2) |
| `READ ME.txt` | the three steps, for someone who has never seen the project |

The helper is not bundled with its Python: it runs in the existing soulx env
and the SoulX working copy, with the April patches. Bundling a Python runtime
waits until this is a product, as the plan says.

## Checked by

`test_package.py` meets the zip as a fresh install does, in scratch folders
with a test label and its own socket, so it never touches the real install.
On 2026-11-19 all thirteen checks passed: the zip unpacks; the plugin copies
and its signatures hold; the installer refuses, writing nothing, when the
model is missing; launchd starts the helper and the model loads on the GPU in
17.6 s; a 4 s phrase is sung through it (RTF 1.41 at 16 steps); killed hard,
launchd brings it back and it loads again in 23 s, singer intact; `--status`
sees it; `--uninstall` stops it and nothing answers afterwards.

## Gotchas

- **Installed for real on 2026-11-29**, on Loudon's INSTALL. The agent is in
  `~/Library/LaunchAgents/com.LoudonLive.SemanticDelay.helper.plist`, the helper
  in `~/Library/Application Support/Semantic Delay/helper`, the log in
  `~/Library/Logs/Semantic Delay/helper.log`. `prove_real_install.py` checked
  it (`proofs/real-install-2026-11-29/`): loaded on the GPU, one singer
  registered for good as `singer.soulx-example` (the SoulX example voice), a
  4 s phrase sung at RTF 1.58. `./install-helper.sh --uninstall` undoes it.
- **The palette has four voices since 2026-11-29**: `fill_palette.py` registered
  the other SoulX example voices (`singer.soulx-english`, `singer.soulx-demo`,
  `singer.soulx-target`) beside `singer.soulx-example`, cached their pitch on
  disk under `~/.local/share/semantic-delay/prompts`, and sang one phrase
  through each (`proofs/palette-2026-11-29/`). The plugin's Voice knob counts
  them in `prompts.list` order: 0 example, 1 english, 2 demo, 3 target. None is
  Loudon's voice yet; a 5-10 s dry recording of him, registered the same way,
  is the next singer.
- **Your own voice is one command since 2026-11-29**: `add_singer.py <recording>` (or
  `--record 12` for the mic, through ffmpeg) trims silence, refuses a clip that is
  short, silent or clipped, registers it for good, lists where the Voice knob finds
  it, and sings the test phrase back in it. Proven with a Kokoro stand-in
  (`singer.standin-spoken`, Voice position 4; `proofs/add-singer-2026-11-29/`).
  The contract has no `prompts.unregister`, so a singer is removed only by
  deleting its files under `~/.local/share/semantic-delay/prompts` and restarting
  the helper. `--record` is untested: this session has no microphone permission.
- **A fresh install has no singer.** The registry starts empty (three
  skeleton-era spirit files under `~/.local/share/semantic-delay/prompts` are
  skipped with a warning; they hold no audio). Register one over the RPC, as
  `prove_real_install.py` does, or the plugin has no voice to echo with.
- **Signed for this Mac only.** Ad hoc, arm64, not notarized. On another Mac
  the download quarantine is cleared by `install-plugin.sh`, but Gatekeeper
  may still refuse; a Developer ID signature is the fix when it ships.
- **A restart takes ~25 s.** launchd waits up to `ThrottleInterval` (30 s)
  between starts, then the model loads; echoes in that window are silent.
- **prompts.list entries carry `id`, not `prompt_id`.** `prompts.register`
  takes `prompt_id`; the list hands it back as `id`.
