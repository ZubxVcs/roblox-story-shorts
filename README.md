# Roblox Story Shorts

**Direct, voice and deliver Roblox-style 9:16 story shorts from a single skill file.**

The "In this town..." genre: blocky Roblox avatars, one narrator, one impossible rule per sentence, word-by-word captions, 2 to 3 minutes of vertical video. This repo is the production method, packaged so an AI agent can run it end to end and so a plain chat model can drive the text half of it.

Two editions, one method:

| Edition | Runs in | Gives you |
|---|---|---|
| **Terminal** (root of this repo) | Claude Code, Codex CLI, Antigravity, Gemini CLI, Cursor, OpenCode, Hermes | Script, shot board, cast files, narration audio, burned captions, render settings, delivery file |
| **Chat** (`chat-edition/`) | Claude in a browser, Gemini, ChatGPT, anything without tools | Script, shot board, per-shot image prompts, voice-ready narration, caption cues, assembly steps |

## Demo

![Reference look](docs/demo/01-reference-look.jpg)

The target look: blocky Roblox avatars, custom low-poly monsters, detailed towns, cold night grade, warm window glow. Frames sampled from a reference short in the genre, used here as the style benchmark the skill is written against.

![Yellow caption variant](docs/demo/02-reference-look-yellow-captions.jpg)

The caption colour is a per-series choice, and it is the fastest way for a channel to look like four different channels. White reads on bright sets, yellow on dark ones. This frame also shows the third story engine: the flaw, where a creature always gets one thing wrong.

![Caption burn, real output](docs/demo/03-caption-burn-real-output.jpg)

Real output, not a mock: a 1080x1920 frame with the caption track burned in by `scripts/captions.py` and ffmpeg, using Archivo Black, a 6 px black stroke and a 420 px bottom margin so the platform UI never covers the text. The white cue is the reference short's own caption and the yellow cue is ours, both visible because the test ran over reference footage.

## What it actually solves

Most generator-made shorts fail in three specific ways. This repo is written against each one:

- **"Looks like Roblox" instead of Roblox.** The cast is a real R6 or R15 rig with catalog accessories imported by asset id. No blocky approximations built from primitives.
- **Flat-colour boxes instead of buildings.** Buildings are built in five passes: mass, articulation (recessed windows, frames, sills, lintels, door frame, threshold, roof overhang, cornice, plinth, steps), silhouette breakers, real PBR surfaces, and life (lit interiors behind glass, lamps, bins, bicycles, cracks, puddles).
- **No texture, no shadow.** A CC0 PBR library at one texel density, shared across the series, and every light that should cast a shadow does. Detail is invisible without light that separates planes.

Plus the parts that decide whether it feels produced: the script formula measured from four real shorts, the ElevenLabs audio tag system with a tag budget instead of tag spam, and caption cues cut on the stressed word.

## Quick start

```bash
# 1. install the caption font once
curl -sL -o ~/.fonts/ArchivoBlack-Regular.ttf \
  https://raw.githubusercontent.com/google/fonts/main/ofl/archivoblack/ArchivoBlack-Regular.ttf
fc-cache -f

# 2. scaffold a project
python3 scripts/new_project.py ~/projects/ep01 --title "ep01 the bell"

# 3. write the script (templates/script-master.md), then the board (templates/example-board.json)

# 4. draft narration free, no key needed
python3 scripts/tts.py --backend edge-tts --script script.md --out audio/vo/ep01.mp3

# 5. burn the captions
python3 scripts/captions.py board/cues.json out/cap.ass --color white
ffmpeg -y -i cut.mp4 -vf "ass=cap.ass" -c:v libx264 -crf 18 out.mp4
```

Then follow `SKILL.md`: interview, script, board, cast, blockout, set build, voice, animate, captions, QA. Ten stages, each one ends on something you can look at.

## Layout

```
SKILL.md                     the run order, routes, delivery spec, pitfalls
README.md                    this file
references/
  interview.md               six questions to ask before building anything
  video-deconstruction.md    genre DNA measured from four real shorts
  set-building.md            real assets, five-pass building detail, PBR textures, shadows
  blender-route.md           cast schema, rigs, EEVEE render, Roblox FBX and R15 limits
  roblox-studio-route.md     Studio MCP server, Moon Animator, Luau cutscene, OBS capture
  tts-backends.md            ElevenLabs vs Google vs edge-tts, tags, costs, loudness
  sources.md                 every claim with a status-checked link
templates/
  script-master.md           script skeleton, worked example, tag budget, caption rules
  script-example.md          the worked script as plain narration lines, renderable as-is
  example-board.json         finished 12-shot board for that script
scripts/
  new_project.py             scaffold a project folder
  tts.py                     three voice backends, tag stripping, retries, dialogue mode
  captions.py                cue JSON to burned ASS captions
chat-edition/
  SKILL.md                   self-contained, no tools needed
  starter-prompt.md          paste-ready opener, Indonesian and English
docs/demo/                   the images above
```

## Install as an agent skill

```bash
git clone https://github.com/ZubxVcs/roblox-story-shorts.git ~/.claude/skills/roblox-story-shorts
# or ~/.hermes/skills/roblox-story-shorts, or wherever your agent reads skills
```

The chat edition is a single file. Paste `chat-edition/SKILL.md` into the chat or into project instructions, then paste `chat-edition/starter-prompt.md` to begin.

## Downloads

Zipped, hosted on the author's own domain:

- Terminal edition: https://files.firjatu.my.id/roblox-story-shorts-terminal-v1.4.zip
- Chat edition: https://files.firjatu.my.id/roblox-story-shorts-chat-v1.0.zip

## What is verified, and what is not

Verified on a real box:

- `scripts/tts.py --backend edge-tts` rendered a 149 word script to 52.4 s of mono 24 kHz MP3, read back clean by ffprobe.
- `scripts/captions.py` plus ffmpeg burned captions onto a 1080x1920 frame (the demo image above), inside the safe area.
- Delivery settings produced H.264 High, yuv420p, 1080x1920, AAC 128k 44.1 kHz stereo with `moov` before `mdat`.
- `scripts/new_project.py` scaffolds every folder and file listed in `references/blender-route.md`.
- The ElevenLabs text-to-dialogue request shape reaches the API (answered 401 with a deliberately invalid key, which means the URL and payload were accepted).
- Every link in `references/sources.md` was status-checked.

Not verified here:

- ElevenLabs and Google TTS were never rendered with a real key on this machine. The code follows the documented request shapes and fails loudly instead of writing silence.
- No 3D render exists yet: the authoring box has 2 cores, no GPU and no Blender. Rendering is meant to run on a GPU machine or in Studio.
- The reference videos belong to their creators. They are quoted here as style benchmarks only.

## Credits

Style benchmarked from four public Roblox story channels on TikTok: @noobertrants, @yougplat, @jexario, @leostoryvault. Method borrows shape from Roblox's own Creator Hub docs (Studio MCP server, character bodies, export limits, lighting) and from open kits by aaksa, Harishisonline, yuzhang-zhong, MintCodes, EL4CTEO and Repex13. Texture libraries: Poly Haven and ambientCG, both CC0. Font: Archivo Black, SIL Open Font License.

## License

MIT. See `LICENSE`.
