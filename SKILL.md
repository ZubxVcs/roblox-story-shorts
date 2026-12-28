---
name: roblox-story-shorts
description: Make Roblox-style 3D story shorts in 9:16 end to end, from a one-line idea or a pasted script to simple-English narration with emotion tags, synced music and captions, a PNG preview, and a Windows RENDER.bat for Blender. Use whenever the user asks for a Roblox story, "In this town..." short, a new episode, sends a narration voice file for one, or just says a story idea for their channel, even without naming the skill.
license: MIT
metadata:
  author: Karl (workflow update from a full production run)
  version: "2.6.0"
---

# Roblox story shorts (9:16)

The user says an idea; you run the pipeline below without re-interviewing. Talk to the user in their language (casual Indonesian if that is what they write).

If you are starting a new episode, read `PROMPT.md` first: it is the short version of this skill with the rhythm numbers, the set list and the checkpoints.

## Host with no tools (cloud chat, phone, Claude or ChatGPT web)

If the host gives you no shell, no Blender and no file system, do NOT report the task as unsupported and do not stop. Switch to `chat-edition/SKILL.md` inside this folder and follow it: script, shot board, image prompts, caption SRT, sound plan, one artifact per message. Same rules, same rhythm numbers, same set names, only the pixels are made by the human with an image generator and an editor. Say in one line that you are running the cloud route. The same file is registered as its own skill, `roblox-story-shorts-cloud` (the loader indexes the nested `chat-edition/SKILL.md`), so on a tool-less host load that name directly.

## Defaults (already decided, do not ask again)

- Simple, everyday English a beginner can follow. No rare words ("King", not "Sovereign"). Short sentences.
- The story ENDS. No cliffhanger, no "part 2". Problem, turn, payoff, warm last line.
- Strong hook in sentence one; many emotions (happy, confused, shame, sad, anger, crying, fear, shout, relief).
- About 2 minutes (roughly 330-360 words), up to 3.
- Voice: ElevenLabs v4, stability about 30, 15-20 emotion tags. The user generates it.
- R6 look; busy detailed city; expressive faces; textured clothes and ground; words shown in decorated boxes that are locked until age 12 and then crack open; advanced 3D props (crown, trees, bench).
- Machine: Windows laptop, RTX 3050 4 GB, Blender 5.2.
- If an idea is missing something, choose it yourself and say so in one line. Ask only if there is no idea at all.

## Visual bar (required)

Read `references/style-guide.md` and view `references/style-approved.jpg` before building any preview. Check the new preview against that list, item by item, and fix failures before sending it.

## Building blocks

`templates/blocks.py` has one short example per element (building, textures, tree, bench, car and lamp, characters, word boxes, crown) plus set builders: `rumah_dalam` (house interior), `rumah_luar` (house exterior with yard and fence), `drumband` (marching band), `pasar` (market street), `kamar_tidur` (bedroom with bed, quilt, snowy window, lamp), `dapur` (kitchen with stove, pot, bowls, fridge), `jalan_salju` (snowy street with row houses, lamps, red banners), `kandang` (barn with hay and a `kuda` horse), `halaman_sekolah` (schoolyard with a SCHOOL sign, flagpole, fence, bench), `papan_tulis` (chalkboard insert), and insert props `sup` (soup bowl), `papan` (clipboard), `buku` (story book), `tv` (CRT). `engine.py` also has `snow(n)` and `snow_at(sp,t)` for falling snow. `references/blocks-catalog.jpg` shows how the element ones render; the set builders are newer and not in the catalog image yet. Treat them as starting points, not fixed sets: pick, recolor, resize and combine what the story needs. For something not in the list (forest, castle, classroom, beach), write a new builder at the same detail level, with textured materials, several layers and small details, and add it to `blocks.py`.

## Scene variety (the #1 complaint, do not skip)

The failure mode of a lazy episode is every shot being the same plaza with the camera sliding left and right. It reads as one static set with a pan, not a story. Rules:

- Every episode uses at least 4 DIFFERENT locations, each shot from a different angle of them. Example arc: snowy street -> kitchen -> bedroom -> barn -> back to the street. The board in `templates/example-board.json` alternates town plaza, schoolyard, living room and word-box inserts.
- Each shot function builds its own set at the top (`city(...)`, `rumah_dalam()`, `pasar()`, ...). `run()` already clears the scene between shots, so a shot that calls no set builder shows an empty void. Never let two neighbouring shots share the same set unless the story genuinely stays in one place.
- Cut between locations, do not pan across them. A location change is a hard cut: new shot function, new set, new camera position. Panning left-right within one set is allowed as camera movement inside a shot, not as a substitute for scene changes.
- When the user hands you a reference video or image, read it for its location list and cut rhythm first (which places it visits, how often it cuts), then mirror that in the shot board before writing any geometry.
- In the preview sheet, the shots you pick with `SHOTS=` must cover every location in the episode, so the variety is visible before the full render.
- `templates/example-board.json` and `examples/eraser/board.json` hold the same board: the eraser script cut into 68 shots of 1.3 to 2.2 s over 132.5 s, each with a `location` and the builder `set` to call. Copy that shape for a new episode.

## Shot rhythm (measured from the reference the user wants us to match)

Karl's reference: tiktok `@nitestrs`, 480 s, 275 cuts at scene threshold 0.35. Median shot 1.58 s, mean 1.74 s, p75 2.07 s, longest 4.4 s. Half a second to two seconds is the whole trick: the picture changes before a viewer can get bored with a set. Rules:

- Target 1.5 to 2.5 s per shot, never past 4 s for a talking shot. A 2 minute episode is therefore 60 to 80 shots, a 3 minute one 90 to 120. The old 22-shot episode is why it felt static.
- To time a tight board, reuse the caption SRT already in the project: accumulate its cues until the row reaches 1.5 to 2.2 s, at most 3 cues per row. On `examples/eraser` the 140 cues collapse to 68 rows with a 1.63 s median; then fill `location`, `set`, `size` and `action` by hand from the story beats.
- Do not block it as one shot per sentence. One sentence gets 1 to 3 shots; cut on a word, on a detail, on a reaction.
- For every location build 2 to 4 angles: a wide establishing shot, a medium, a close-up, and a prop insert. Same set builder, different `cam(...)` or `look(...)`.
- Every 3rd or 4th shot is an insert of a prop (bowl, clipboard, book, TV, note, clock, window) or a wide establishing shot. This is what makes the whole thing feel broad.
- Move between locations constantly: the reference visits a snowy street, a bakery kitchen, a hallway, two bedrooms, a barn and a doctor's exam in eight minutes, and cuts back and forth between them inside a single scene.
- Snow or any weather is cheap depth: `fl=snow(90)` outside the shot function, then `snow_at(fl,t)` inside `a(t)`.

A short shot function doing one location, one angle:

```python
def dapur_wide(d):
    dapur(); fl=snow(70)
    def a(t):
        snow_at(fl,t); push(t,d,(0,-8,3.0),(0,2.4,2.0),.05)
    return a
def dapur_sup(d):        # insert, same location family
    sup()
    def a(t): push(t,d,(0,-3.4,1.9),(0,0,.6),.08)
    return a
```

## Pipeline, with a stop at each checkpoint

1. **Script.** Write `naskah.txt` (see `examples/eraser/naskah.txt`, `templates/script-master.md` for tags; ignore its "do not resolve" advice). Deliver it. STOP: user sends the voice MP3.
2. **Listen.** `scripts/transcribe.py voice.mp3 seg.json`. Correct seg.json text to match the script (ASR mishears names). `scripts/srt.py seg.json teks_layar.srt`.
3. **Music.** Write `cues.json` from the seg.json times (one section per mood), then `scripts/music.py cues.json voice.mp3 audio.mp3`. Deliver audio.
4. **Preview.** New project folder: `cast.json`, `episode.py`; `scripts/make_textures.py cast.json tex`; copy `scripts/engine.py` in. Render key shots, picking at least one shot per location so the variety shows, with `SHOTS=1,4,7 PW=540 CPU=1 SP=36 blender -b --python-exit-code 1 -P episode.py -- cek` (split into calls under 5 minutes), tile into one labelled PNG, LOOK at it, fix, deliver. STOP: wait for approval.
5. **Package.** Check every shot (`-- cek`, low SP), look at the sheet, then `scripts/pack.py <project> out.zip`. Deliver the zip.

## Running the scripts on the Linux box (no GPU, no Blender)

Use the bundled interpreter that already has `pillow` and `numpy`, and put ffmpeg on PATH:

```bash
export PATH=$HOME/.hermes/tools/ffmpeg-9.0.1-linux-x64/bin:$PATH
PY=$HOME/.hermes/tools/python-3.14.9+20261021-linux-x64/bin/python3
```

Smoke test that proves the non-Blender half of any package update before you report it as working:

```bash
$PY scripts/make_textures.py examples/eraser/cast.json tex   # expect 21 PNGs (12 faces, 9 cloth)
$PY scripts/srt.py seg.json out.srt                          # expect 1 to 3 word cues
$PY scripts/music.py examples/eraser/cues.json voice.mp3 audio.mp3   # then measure, see below
$PY scripts/pack.py examples/eraser out.zip                  # expect zip with RENDER.bat + engine.py + tex/
ffmpeg -hide_banner -i audio.mp3 -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:"
```

`music.py` needs a voice track of matching length; a `-f lavfi -i sine=...:duration=N` file is enough to test mixing and ducking, and the integrated loudness should land near -14 LUFS.

`engine.py`, `episode.py` and `RENDER.bat` cannot be exercised here: there is no Blender and no GPU on the server. Say that plainly instead of implying the render path was tested.

### transcribe.py on a 2 core box

- First run downloads a 610 MB model archive and unpacks about 1.4 GB. Run it inside `~/.hermes/cache/scratch`, never `/tmp`: `/tmp` is a small tmpfs and the extraction dies with `Disk quota exceeded`, leaving a truncated `.onnx` that later fails as `Protobuf parsing failed`. Delete the model folder and extract again, do not debug the model.
- The model folder `sherpa-onnx-whisper-small.en/` must sit in the working directory; when it exists the script skips the download entirely.
- Expect roughly 8x slower than realtime on 2 cores (a 10.5 s clip took about 87 s). Run it in the background with notify, not in a 60 s foreground call.
- Whisper int8 with `num_threads=2` is the right trade here; fp32 weights are 3x bigger and slower with no practical gain for short narration.

## Writing episode.py

Copy `examples/eraser/episode.py` and change the cast, shot functions and SHOTS table (start, end, function, args; contiguous, ending at audio length). Each shot function builds its set once and returns `anim(t)`. `engine.py` gives: `char`, `W` (boxed word), `lockbar`, `pop`, `burst`/`sparks`, `bob`, `swing`, `arm`, `push`, `look`, `city`, `tree`, `bench`, `crown`, `sky`, `light`. Add new props or sets as functions rather than editing old ones. A new setting that is not a city needs its own builder.

## Character animation: nobody slides

The second complaint after scene variety: characters glide across the frame like a sticker on ice. The root cause is code that only moves `location` and never rotates a leg. Legs now hang from hip pivots (`LEGS`), same as arms (`ARMS`), so they can swing.

- Standing character: call `walk(r, t)` inside `a(t)` on every frame. Legs alternate, arms counter-swing, the root bobs a few centimetres.
- Moving from A to B: `stride(r, t, frm, to, dur, face=...)`. It walks the root along the line, locks the leg rhythm to the distance so the feet do not skate, and ends standing with the legs at zero.
- Gestures: `point(r, i, t, at, dur=1.4)` (0 right arm, 1 left arm), `nod(r, t)`, `shiver(r, t)` for cold, fear or crying, `arm(r, i, v)` for a fixed pose, `swing(r, t)` for a loose idle sway.
- Never write `r.location.x += ...` by hand. If a shot needs the character somewhere else, use `stride` with the real duration, or give the character a new starting position in a new shot.
- A close up still gets motion: `walk` with a small amplitude or a `nod`, otherwise the frame is a photo.
- `arm()` poses are absolute radians on the shoulder pivot: around -1.3 points an arm forward, +0.6 lifts it back. Keep the two arms out of phase so nobody looks like a T-pose.

Common traps: white word boxes with strong emission become unreadable; front buildings taller than about 12 units hide the sky; keep word boxes inside the frame width.

## Be honest about

- Characters are built to R6 proportions, not imported catalog assets. For real assets the user exports the rig from Studio as .obj (see references).
- The preview is Cycles; the .bat default is EEVEE and can look a bit different (option 4 is Cycles).
- Blender on the build machine may be older than 5.2, so the .bat and EEVEE path are untested there. Ask for the error text if it fails.
- You cannot listen to the music.

The sections below are background from the original skill. Where they conflict with the defaults above (interview, paid-voice routes, unresolved endings), the defaults win.

## Look: the part generators get wrong

Three failures kill these shorts, and all three come from skipping real assets:

1. **"Looks like Roblox" instead of Roblox.** Characters must be the real R6 or R15 rig with catalog accessories imported by asset id, never a blocky approximation built from primitives. A viewer who plays Roblox spots the fake in one frame.
2. **Flat-colour boxes.** A building is five passes: mass, articulation (recessed windows, frames, sills, lintels, door frame, threshold, roof overhang, cornice, plinth, steps, chimney, drainpipe), silhouette breakers (dormers, awning, sign, balcony, fence, wires, gutters), surface (real PBR materials, one per surface family, grime), and life (lit interiors behind glass, lamps, bins, bicycles, posters, cracks, puddles). No rounded corners on hard things, no unfixed flat colour on a wall.
3. **No texture, no shadow.** Pull CC0 PBR sets once into `assets/textures/<family>/` and reuse them at one texel density across the series; a 1K to 2K map is enough at 1080p. Every light that should cast a shadow does, the key direction is the same in every shot, and ambient occlusion sits on. Detail is invisible without light that separates planes.

Full rules, budgets and the seven set gates: `references/set-building.md`.

## Two routes, pick at the interview

| Route | What it gives | Cost |
|---|---|---|
| A. Blender (default) | Offline deterministic render, real camera moves, DOF, motion blur, cast rebuilt from JSON every episode, identical pixels across episodes | CPU/GPU time. Roblox assets have to be rebuilt or imported |
| B. Roblox Studio | Authentic avatars and Creator Store props, built-in MCP server so an agent can inspect, edit and playtest the place, animation reusable in-game | Capture is screen recording, so quality follows the host GPU. Animation is hand work |

Hybrid is legitimate and common: block and animate in Studio, rebuild the cast in Blender for the final pixels. Both routes share `cast.json`, `style.json` and `board/shots.json`, so pick one before building either.

Details: `references/blender-route.md` and `references/roblox-studio-route.md`.

## Voice: one script, three engines

`scripts/tts.py` speaks to ElevenLabs (best, paid, inline emotion tags), Google TTS in AI Studio (very good, free tier, style prompt) and edge-tts (free, no key, drafts only).

Emotion markers like `[nervous]` or `[whispers]` stay in the script for ElevenLabs and are stripped automatically for the other two, so there is exactly one master script to maintain.

Three things decide whether the read sounds acted or flat, in this order: the model (`eleven_v4` or `eleven_v3` reads tags, `eleven_multilingual_v2` does not), the stability (`--stability creative` is the default because this genre lives on delivery changes), and the tags themselves (audio directions and body sounds, never pictures). Tag budget for a 220 to 280 word script is 8 to 14, about one per two sentences; past 20 v4 starts ignoring or reading them aloud.

Two characters in one story go through `--dialogue` (ElevenLabs text-to-dialogue, up to 10 voices, 2,000 characters per request), so each voice hears the turns around it.

Build the episode on edge-tts. Spend on ElevenLabs only once the cut is locked. The most common wasted spend in this pipeline is re-recording narration after a re-cut.

Full tag vocabulary, the density table, costs, voice ids, the Google PCM conversion and the loudness targets: `references/tts-backends.md`.

## Captions and delivery, tested on a real box

`scripts/captions.py` turns cue JSON into an ASS track; ffmpeg burns it.

```bash
python3 scripts/captions.py board/cues.json out/cap.ass --color yellow --size 92
$FF -y -i cut.mp4 -vf "ass=cap.ass" -c:v libx264 -crf 18 cut_cap.mp4
```

- Font `Archivo Black`, one heavy weight, closest local match to the reference look. Install once:
  `curl -sL -o ~/.fonts/ArchivoBlack-Regular.ttf https://raw.githubusercontent.com/google/fonts/main/ofl/archivoblack/ArchivoBlack-Regular.ttf && fc-cache -f`
  Without it libass falls back to Nimbus Sans and the caption reads thin.
- `--margin-v 420` keeps the cue above the TikTok and Shorts UI band (bottom 320 px of 1920). Verified on a rendered 1080x1920 frame.
- Delivery, verified with ffprobe: `-c:v libx264 -profile:v high -pix_fmt yuv420p -crf 18 -c:a aac -b:a 128k -ar 44100 -ac 2 -movflags +faststart`. Then confirm `moov` sits before `mdat` inside the first MB, or the platform rejects the upload.

## Where the work runs

- Authoring, audio, captions and assembly: on the Linux box with ffmpeg.
- Rendering: on a Windows machine with a GPU (`desktop-jh7v4ql`, ASUS TUF), over SSH plus a scheduled task. The server is 2 cores, 2 GB RAM, no GPU, and Blender is not installed there, so a 2 minute 60 fps scene is not viable on it. Do not promise a render from the server.
- The Studio route needs an interactive desktop session. Drive it through a scheduled task or VNC, never a plain SSH shell: SSH lands in session 0, where desktop calls fail with `Access is denied`.
- Run longer renders detached (scheduled task writing an image sequence or a log), pull the frames back, assemble on the server.

## Consistency rules

- One `cast.json` and one `style.json` per series: palette hex, light mood, lens, caption font and colour, narrator voice. Changing any of these per episode is what makes a channel look like four different channels.
- Lock proportions numerically: height in studs, head scale, limb thickness, shoulder width. "Looks about right" drifts by episode three.
- Face is a decal texture with fixed eye and mouth heights, not a per-shot sculpt. That is what keeps a character recognisable when the camera changes.
- Reuse the same town. Add one new location per episode at most; the audience recognises the street before it remembers the plot.
- Save characters twice: `characters/<id>.json` for the numbers, `characters/ref/` renders for the look. A character that only exists inside one .blend is not editable in episode two.

## Pitfalls

- `transcribe.py` pulls a 610 MB whisper model archive (~1.4 GB unpacked) into the current directory on first run, so run it from a project folder on real disk with about 2 GB free: it deletes the archive after extracting, but on a small tmpfs the extract aborts partway and the leftover half-model fails later with `File doesn't exist` or `Protobuf parsing failed`, so wipe the model dir and extract again rather than retrying. Budget roughly 90 s per 10 s of audio on 2 cores, and still fix names in `seg.json` by hand afterwards.
- Word-level captions come from the script, not from ASR. ASR mangles names, and the caption is on screen for the whole shot.
- Reference downloads are usually 1080p60 HEVC. Per-timestamp `-ss` seeks re-decode from the start and crawl on a weak box; sample with one sequential pass instead, see `references/video-deconstruction.md`.
- Burn the captions in. Platform auto-captions ignore the styling and timing that make the format work.
- Keep text out of the bottom 320 px and the right edge. Both platform UIs cover them.
- Do not build a monster from default Roblox assets. The reference style uses custom elongated primitives, and the silhouette is the whole scare.
- A character modelled from primitives reads as a Roblox knockoff within one frame. Import the R6/R15 rig, then dress it with catalog accessories by asset id.
- Flat `Color` on walls and roofs is a blockout, not a set. Every surface family gets a PBR material at a shared texel density, and the texture library lives in `assets/textures/`.
- Rounded corners on a house, a kerb or a roof are a modelling error, not a style. Bevel at 0.02 to 0.05 with one or two segments catches light without melting the shape.
- No shadows means no depth. Every light that should throw one casts it, the key direction never changes mid-episode, and ambient occlusion stays on.
- edge-tts times out on its first websocket connection often. `tts.py` retries three times; a single error is not a broken install.
- ElevenLabs needs a voice id, not a voice name. Names 404 through the API.
- Never promise emotion tags on Google or edge-tts. They get stripped; use the style prompt on Google and a better take on edge-tts.
- Cite sources with a working URL when asked, and check the status code first. `blender.org/download` answers 403 to curl (bot block) while `docs.blender.org` answers 200.

## Testing a new set builder without Blender

The server has no Blender, so `templates/blocks.py` cannot be rendered there. Run a new builder once against a stub engine before shipping it, to catch what would otherwise only surface as a failed render on the laptop:

1. Read `templates/blocks.py`, cut everything from the `BLOCKS=` line onwards (that tail drives `bpy`), and `exec` the rest in a namespace that provides `math`, `random` and stub versions of the engine functions the builders call (`mat`, `brickmat`, `box`, `prim`, `char`, `text`, `tree`, `lamp`, `cam`, `light`, `day`, `bunting`, `empty`).
2. Copy the real signatures from `scripts/engine.py` into the stubs. `char(x,y,z=0,face=0,tx='c1',pants='2a3148',hair='4a2b18',mood='happy',arms=(0,0),kneel=False,s=1,extra=(),who='f',shoe='e8e8ee')`, `prim(kind,loc,m,scale=(1,1,1),parent=None,rot=(0,0,0),seg=24)`, `box(loc,size,m,bev=.05,parent=None,rot=(0,0,0))`, `light(kind,energy,color,loc=(0,0,10),rot=(0,0,0),size=4)`, `cam(pos,target,lens,focus,fstop=.35)`. Same shape as the real engine is the point: a builder that passes the stubs is wired correctly.
3. Assert inside the stubs: `loc`/`size`/`rot` are 3-number tuples, sizes positive, `prim` kind in `cyl, ball, cone, taper`, `char` mood in the engine's moods (`happy, joy, sad, scared, smug, angry`), `mat`/`brickmat` colours 6 hex chars, `light` kind in `SUN, AREA, POINT, SPOT`, `text` gets a string.
4. Call each new builder and print the call counts. A real set builder makes tens of `box`/`prim`/`mat` calls across several layers; a handful means it is still a blockout.
5. Finish with `python -m py_compile templates/blocks.py` for anything the stub run did not reach.

This catches syntax slips and argument-shape mistakes, such as a dropped paren or a 4-tuple where the engine expects a 3-tuple, in seconds. It proves nothing about lighting, framing or texture look, so keep telling the user a new builder is unrendered until a Blender pass runs on his laptop.

## Files in this package

- `SKILL.md` this file: run order, routes, delivery spec.
- `README.md` install and first-run checklist for a fresh agent.
- `PROMPT.md` the paste-in build prompt (Indonesian and English) with the hard rules, the work order and the pre-delivery checklist.
- `references/style-guide.md` plus `references/style-approved.jpg`: the look the user signed off on, as a pass or fail checklist.
- `references/blocks-catalog.jpg` how each block in `templates/blocks.py` renders.
- `references/interview.md` the six questions and what each answer changes.
- `references/video-deconstruction.md` genre DNA measured from four real references, per-video story engine and caption style, sampling and transcription recipes.
- `references/set-building.md` real asset sourcing, the five pass building ladder, PBR texture library rules, lighting and shadows, seven set gates.
- `references/blender-route.md` cast schema, blocky rigs, EEVEE render settings, Roblox FBX and R15 limits.
- `references/roblox-studio-route.md` built-in Studio MCP server, Moon Animator 2, Luau cutscene skeleton, post FX, OBS capture.
- `references/tts-backends.md` ElevenLabs vs Google vs edge-tts: tags, costs, commands, loudness.
- `references/sources.md` every claim with a status-checked link.
- `templates/script-master.md` script skeleton, worked example, caption segmentation, what to avoid.
- `templates/script-example.md` the worked script as plain narration lines, renderable as-is.
- `templates/example-board.json` and `examples/eraser/board.json` hold the same 68-row board for the eraser episode: one row per shot with `start`, `end`, `vo`, `location`, `set`, `size`, `move`, `action`. Copy its shape for a new episode and run `scripts/board_from_srt.py` to get the rows from a caption SRT.
- `templates/blocks.py` one short builder per element: building, textures, tree, bench, car and lamp, characters, word boxes, crown; plus the set builders `rumah_dalam`, `rumah_luar`, `drumband`, `pasar`, `kamar_tidur`, `dapur`, `jalan_salju`, `kandang`, `kuda`, `halaman_sekolah`, `papan_tulis`, and the insert props `sup`, `papan`, `buku`, `tv`.
- `examples/eraser/` one complete approved episode: `naskah.txt`, `cues.json`, `cast.json`, `episode.py`, `teks_layar.srt`. Copy `episode.py` for a new episode, and rewrite its 22 slow shots to the current cadence.
- `scripts/engine.py` the Blender helper library behind `episode.py`: `char`, `W`, `lockbar`, `pop`, `burst`, `city`, `tree`, `bench`, `crown`, `sky`, `light`, `snow`, `snow_at`, `setup_render`, `run`, plus the animation set `legs`, `walk`, `stride`, `point`, `nod`, `shiver`, `arm`, `swing`, `bob`. Legs and arms hang from hip and shoulder pivots (`LEGS`, `ARMS`), so `walk`/`stride` swing them; a character moved by editing `location` alone will slide.
- `scripts/make_textures.py` `cast.json` to face and cloth PNGs in `tex/`.
- `scripts/transcribe.py` voice MP3 to `seg.json`, offline, sherpa-onnx whisper small.en. It runs about 8x slower than realtime on the 2 core box, so a 2 minute clip costs ~17 minutes: when you only need the words, or the script already has a caption SRT, post the file to 9Router `/v1/audio/transcriptions` instead (see the 9router-stt skill) and take the timings from the existing `teks_layar.srt` via `scripts/board_from_srt.py`.
- `scripts/srt.py` `seg.json` to 1 to 3 word subtitles.
- `scripts/music.py` `cues.json` plus voice to a mixed, ducked `audio.mp3` around -14 LUFS.
- `scripts/pack.py` bundle a project into a Windows render zip with `RENDER.bat`.
- `scripts/board_from_srt.py <teks_layar.srt> [out.json] [--cap 2.4] [--cues 3]` groups caption cues into the 60 to 80 shot skeleton (`id, start, end, vo` plus empty `location, set, size, move, action`) and prints the median shot length. Grouping by the clock, never by sentence, is what produces the tight cadence; 140 cues land on 68 shots at 1.63 s median.
- `scripts/check_blocks.py` runs every builder in `templates/blocks.py` against stubbed engine functions and fails on an argument-shape slip in about a second, no Blender needed. Run it after any edit to `blocks.py`; a clean run still leaves the builder visually unrendered.
- `scripts/new_project.py` scaffold a project folder.
- `scripts/tts.py` render narration with the chosen backend, tag stripping, retries.
- `scripts/captions.py` cue JSON to burned ASS captions, per-series colour, safe-area margin.
- `assets/RENDER.bat` Windows menu: 1 check stills, 2 360p test, 3 1080p EEVEE, 4 1080p Cycles.
- `assets/BACA_DULU.txt` the plain three step readme that ships in the render zip.
- `chat-edition/SKILL.md` the cloud edition (v2.5.0): self-contained prompt-only skill for hosts with no tools, written to be zipped alone as `roblox-story-shorts-cloud`.

## Keeping the installed skill and the distributable in sync

Two copies exist: the installed skill (`~/.hermes/skills/roblox-story-shorts`) and the public repo (`~/homelab/roblox-story-shorts`, GitHub `ZubxVcs/roblox-story-shorts`). Edits must land in both.

1. Copy the changed files across (`skill_view` only shows the installed side; the repo side is plain files).
2. `git add -A`, commit with the version bump, `git push origin main`, confirm `git rev-parse HEAD origin/main` match.
3. Rebuild the download zip with Python `zipfile` (the box has no `zip` binary), walking the repo but skipping `.git` and `__pycache__`; never ship `__pycache__` left behind by `py_compile`.
4. Put the zip in `~/homelab/files/` (served at `https://files.firjatu.my.id/`), add the new row at the top of `~/homelab/files/index.html`, and move the old version under `Versi lama`. Ship a second zip for the cloud edition: `roblox-story-shorts-cloud-v<ver>.zip` holding exactly one entry, `roblox-story-shorts-cloud/SKILL.md`. Cloud chat uploaders reject bundles that carry .py/.bat/images, and the nested skill's own `name:` must stay `roblox-story-shorts-cloud` (not the parent name) or the loader cannot index it. Bump the version string in the nested file together with the parent.
5. Cloudflare caches zip responses for 4 hours (`max-age=14400`): the plain URL keeps serving the old bytes. Link it with `?v=2` in the index and in chat, or bump the filename, then verify with `curl -sI` that `content-length` matches the local file.
