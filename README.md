# roblox-story-shorts

A skill package for making Roblox-style 3D story shorts, vertical 1080x1920, 2 to 3 minutes, in the "In this town..." genre. Drop the folder into an agent's skills directory and it runs cold: script, voice timing, original music, burned captions, Blender scenes, and a Windows render zip.

Current version: **2.4.0**, rebuilt from a full production run of the episode in `examples/eraser/`.

## What is new in 2.4

- `PROMPT.md`: the paste-in build prompt, Indonesian and English. It carries the hard rules (1.5 to 2.5 s per shot, 60 to 80 shots for 2 minutes, 4+ locations with 2 to 4 angles each, an insert or wide establishing shot every 3rd or 4th row, no repeated size or move, sets to call, snow helpers, captions), the work order with checkpoints, the failure list from the old episodes, and a pre-delivery checklist.
- `SKILL.md` points a new episode at `PROMPT.md` first.

## What is new in 2.3

- Tight shot board for the eraser episode: 68 shots over 132.5 s, median 1.63 s, each row with `location`, the builder `set` to call, `size`, `move` and `action`. Lives in `templates/example-board.json` and `examples/eraser/board.json`.
- Two more set builders: `halaman_sekolah` (schoolyard with a SCHOOL sign, flagpole, fence, bench, trees) and `papan_tulis` (chalkboard insert with chalk).
- The board is the reference shape for new episodes: 1 to 3 shots per narration sentence, 4+ locations, prop insert or wide establishing shot every 3rd or 4th row.

## What is new in 2.2

- Shot rhythm taken from Karl's reference (`@nitestrs`, 480 s, 275 cuts): median shot 1.58 s, mean 1.74 s, longest 4.4 s. `SKILL.md` now asks for 1.5 to 2.5 s per shot, 60 to 80 shots for a 2 minute episode, 1 to 3 shots per narration sentence, 2 to 4 angles per location, and a prop insert or wide establishing shot every 3rd or 4th shot.
- Weather and winter sets: `kamar_tidur` (bedroom with quilt, snowy window, lamp), `dapur` (kitchen with stove, pot, bowls, fridge), `jalan_salju` (snowy street with row houses, lamps, red banners, snow piles), `kandang` (barn with hay, lantern and a horse), plus `kuda` (blocky horse).
- Insert props: `sup` (soup bowl), `papan` (clipboard), `buku` (story book), `tv` (CRT).
- `engine.py` gained `snow(n)` and `snow_at(sp, t)` for falling snow.
- `references/video-deconstruction.md` now documents the nitestrs reference in numbers.
- Scene variety minimum raised from 3 to 4 different locations per episode.

## What is new in 2.1

- Scene variety. The 2.0 engine had one set (`city`, the outdoor plaza), so every episode built from it was the same street with the camera panning left and right. `templates/blocks.py` now carries four set builders: `rumah_dalam` (house interior with table, sofa, TV, lamp, plant), `rumah_luar` (brick house facade, roof, door, windows, lawn, fence, trees), `drumband` (three rows of drummers, flag bearers, banner) and `pasar` (three market stalls with striped awnings, fruit, sellers and customers).
- `SKILL.md` has a new mandatory Scene variety section: at least 3 different locations per episode, each shot builds its own set, location changes are hard cuts not pans, references are read for their location list first, and the preview sheet must cover every location.
- `templates/example-board.json` gained a `location` field on every shot and the notes now require it.
- The four new set builders have not been rendered on a machine with Blender yet; `references/blocks-catalog.jpg` still shows the 2.0 element blocks.

## What is new in 2.0

- `scripts/engine.py`: the Blender library the approved episode was built with. Characters with expression decals and patterned clothes, brick and texture materials, a dense two layer city, word boxes with frames and lock bars, trees, benches, lamps, cars, crown, skylight presets, particles, camera, and the shot runner. The old advice was "read how, then model it"; now the code is in the box.
- `examples/eraser/`: the whole working episode, `naskah.txt`, `cues.json`, `cast.json`, `episode.py`, `teks_layar.srt`. A new episode is a copy of `episode.py` with a new cast and new shot functions.
- `templates/blocks.py` plus `references/blocks-catalog.jpg`: one builder per element, and a sheet showing how each one renders.
- `references/style-guide.md` plus `references/style-approved.jpg`: the look the user signed off on, as a pass or fail checklist next to a six panel render.
- `scripts/make_textures.py`: face and cloth PNGs from `cast.json`, no hand painting.
- `scripts/transcribe.py`: offline voice to `seg.json` with sherpa-onnx whisper small.en, then `scripts/srt.py` cuts it into 1 to 3 word subtitles.
- `scripts/music.py`: original score from `cues.json`, ducked under the voice, about -14 LUFS.
- `scripts/pack.py`: one command turns a project into a render zip with `RENDER.bat` and `BACA_DULU.txt` inside.
- `assets/RENDER.bat`: Windows menu, 1 check stills, 2 360p test, 3 1080p EEVEE, 4 1080p Cycles.

## What is in the box

```
roblox-story-shorts/
  SKILL.md                     run order, checkpoints, style gates, pitfalls
  README.md                    this file
  references/
    style-guide.md             pass or fail list before any preview is sent
    style-approved.jpg         six panel render the look was approved at
    blocks-catalog.jpg         how each element in blocks.py renders
    interview.md               six questions, what each answer changes
    video-deconstruction.md    genre DNA from four real reference shorts
    set-building.md            assets, five pass building detail, textures, shadows
    blender-route.md           cast schema, rigs, EEVEE render, Roblox FBX limits
    roblox-studio-route.md     Studio MCP server, Moon Animator, Luau cutscene, OBS
    tts-backends.md            ElevenLabs vs Google vs edge-tts
    sources.md                 every claim with a checked link
  examples/eraser/             one complete episode that rendered and was approved
  templates/
    script-master.md           script skeleton and worked example
    script-example.md          the example as plain narration lines
    example-board.json         12 shot board for that example
    blocks.py                  one short builder per element, plus four set builders
  scripts/
    engine.py                  Blender helper library
    make_textures.py           cast.json to tex/
    transcribe.py              voice to seg.json, offline
    srt.py                     seg.json to short subtitles
    music.py                   cues.json to score, mixed under voice
    pack.py                    project to Windows render zip
    new_project.py             scaffold
    tts.py                     narration, three backends
    captions.py                cue JSON to burned ASS captions
  assets/
    RENDER.bat                 Windows render menu
    BACA_DULU.txt              plain instructions shipped in the zip
  chat-edition/                prompt only edition for models without tools
```

## Requirements

- Python 3.10+, with `pillow` and `numpy` for the texture and music scripts.
- `ffmpeg` with libass, for captions and audio mixing.
- Blender 4.x or 5.x for `engine.py` and the renders. The Windows machine used for the approval run had an RTX 3050 4 GB and Blender 5.2.
- Optional: `ELEVENLABS_API_KEY` or `GOOGLE_API_KEY` for the paid voice backends, `edge-tts` for the free draft voice.
- `sherpa-onnx` for `transcribe.py`. The script installs it and downloads the whisper small.en model on first run.

## The pipeline

1. Script. Write `naskah.txt`. Stop, the user records or generates the voice MP3.
2. Listen. `python3 scripts/transcribe.py voice.mp3 seg.json`, fix names in the text, `python3 scripts/srt.py seg.json teks_layar.srt`.
3. Music. Write `cues.json` from the segment times, `python3 scripts/music.py cues.json voice.mp3 audio.mp3`.
4. Preview. New project folder with `cast.json`, `episode.py`, `tex/`, and `engine.py`. Render key shots, tile them into one labelled sheet, compare against `references/style-guide.md`, fix, deliver. Stop, wait for approval.
5. Package. `python3 scripts/pack.py <project> out.zip`, send the zip, the user runs `RENDER.bat` on the Windows machine.

## Running the checked example locally

```bash
python3 scripts/make_textures.py examples/eraser/cast.json tex
python3 scripts/music.py examples/eraser/cues.json voice.mp3 audio.mp3
python3 scripts/pack.py examples/eraser out.zip
```

## Cap and delivery

A finished file is 1080x1920 H.264 High, yuv420p, 24 or 60 fps, AAC 128k, `moov` before `mdat`, captions burned in, audio around -14 LUFS, and readable with the sound off. Captions stay out of the bottom 320 px and the right edge.

## Install

1. Copy the folder into a skills directory, for example `~/.hermes/skills/roblox-story-shorts/` or `~/.claude/skills/`.
2. Install the caption font once:
   ```bash
   curl -sL -o ~/.fonts/ArchivoBlack-Regular.ttf \
     https://raw.githubusercontent.com/google/fonts/main/ofl/archivoblack/ArchivoBlack-Regular.ttf
   fc-cache -f
   ```
3. Check the tools: `python3 --version` (3.10 or newer), `ffmpeg -version` (needs libass), `pip install pillow numpy`, `pip install edge-tts` only for the free draft voice.
4. Optional keys for the paid voices: `ELEVENLABS_API_KEY`, `GOOGLE_API_KEY`.

## What is verified, and what is not

Verified on the Linux build machine (2 cores, no GPU, no Blender):

- Every script compiles under Python 3.14.
- `make_textures.py` on `examples/eraser/cast.json` writes 21 PNGs (12 faces, 9 cloth).
- `music.py` on `examples/eraser/cues.json` with a 132.5 s voice track finished in 45 s, output measured -14.2 LUFS.
- `srt.py` turns a segment file into 1 to 3 word cues.
- `transcribe.py` on a 10.5 s English voice clip: whisper small.en int8 loaded and returned 3 correct segments with timings in 87 s on 2 cores. The first run downloads a 610 MB model archive (about 1.4 GB unpacked) into the working directory, so run it from a folder with enough disk.
- `pack.py` built a 22 scene zip with `RENDER.bat`, `engine.py`, `episode.py`, `cast.json`, `audio.mp3`, `teks_layar.srt` and `tex/`.

Not verified on this machine:

- `engine.py`, `RENDER.bat` and the Blender 5.2 EEVEE and Cycles presets: no GPU and no Blender on the server. The approval run happened on the Windows laptop; treat Blender versions below 5.2 as untested.
- Characters are built to R6 proportions from `engine.py`, not imported catalog meshes. If you need real catalog accessories, export the rig from Studio as described in `references/blender-route.md`.
- `music.py` output was measured, not listened to.

## What changed in 1.3

- New `references/set-building.md`: asset sourcing rules, the five pass building detail ladder, PBR texture library layout and texel density rules, lighting and shadow checklist, seven set gates.
- Cast now requires a real R6/R15 rig and catalog accessory asset ids; `cast.json` and the scaffold carry `rig`, `rig_source` and `accessories`.
- `scripts/new_project.py` also creates `assets/textures/`, `assets/models/` and `assets/catalog.json`.
- Studio route gained an Assets section (Toolbox, SurfaceAppearance, materials) and explicit shadow rules.
- Blender route: raytracing and ambient occlusion on, hands back to `set-building.md` for the set.

## Two things this package refuses to pretend

- Rendering does not happen on a 2 core, 2 GB box with no GPU. Send the render to a machine with a GPU (Blender EEVEE) or to Studio plus OBS capture.
- Emotion tags only work on ElevenLabs. Google takes a style prompt, edge-tts takes nothing, and `tts.py` strips the tags so a script never reads an instruction out loud.

## Credits and sources

The pipeline borrows shape from four public Roblox story channels (TikTok: @noobertrants, @yougplat, @jexario, @leostoryvault) and from open kits: Roblox's Studio MCP server docs, `aaksa/robloxanimax`, `Harishisonline/rblx-animates-skill`, `yuzhang-zhong/roblox-style-video`, `EL4CTEO/blender-skills`. Every link is listed with its HTTP status in `references/sources.md`.

MIT, see LICENSE.
