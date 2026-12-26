---
name: roblox-story-shorts
description: Make Roblox-style 3D story shorts in 9:16 end to end.
version: 1.4.0
author: Karl
license: MIT
metadata:
  hermes:
    tags: [roblox, blender, roblox-studio, machinima, vertical-video, storytelling]
    related_skills: [deskdive-desktop-agent, ytdlp-media-download, 9router-stt, windows-remote-automation]
---

# Roblox-style story shorts (9:16)

A production skill for the "In this town..." genre: blocky Roblox characters, one narrator, one impossible rule per sentence, word-by-word captions, 2 to 3 minutes at 1080x1920. It covers the whole run from interview to upload file, with two routes for the pixels and a voice step that works with or without money.

Use it when someone sends reference TikToks of this style and asks how they are made, asks for a Roblox story short, or wants a repeatable series pipeline.

## Hosts this runs on

Terminal edition: any agent that can read files and run shell commands, so Claude Code, Codex CLI, Antigravity, Gemini CLI, Cursor, OpenCode, Hermes. The Studio route also needs a desktop session and Studio's MCP server, which the same hosts can drive.

Plain chat (Claude in a browser, Gemini, ChatGPT, no tools) cannot run these scripts. For that, use the chat edition: it needs no files and no shell, it produces the script, board, image prompts and voice text for the human to paste elsewhere. Same method, fewer pixels.

## Start here, in this order

1. **Interview.** Six questions, answered before anything is built. `references/interview.md`. Do not skip this and start modelling: the answers decide cast, route, voice and length, and every one of them is expensive to change later.
2. **Scaffold.** `python3 scripts/new_project.py <dir> --title "ep01 the bell"`. Creates `cast.json`, `style.json`, `board/shots.json`, `board/cues.json`, `audio/vo/`, `scenes/`, `characters/`, `out/`. It never overwrites, so re-running it is safe.
3. **Script.** Write it before any shot exists. `templates/script-master.md` has the skeleton, a worked 220 word example and the caption segmentation rules.
4. **Board.** One row per narrated sentence in `board/shots.json`. `templates/example-board.json` is a finished 12 shot board for the example script, useful as a shape to copy.
5. **Cast.** Real rig (R6 or R15 from Studio's Rig Builder) dressed with catalog hair, clothes and accessories. `cast.json` stores the rig source and the asset ids. Gate: reads at 200 px wide by silhouette and one colour, and a Roblox player calls it a Roblox avatar, not a lookalike.
6. **Blockout.** Stand-in boxes with final cameras, stills tiled into one contact sheet. Fix framing here, never after texturing.
7. **Set build.** Replace every box with a real building: recessed windows with frames and sills, roof overhang, cornice, plinth, steps, silhouette breakers, shared PBR textures at real-world scale, shadows on, lit interiors. Rules and gates in `references/set-building.md`.
8. **Voice.** `scripts/tts.py`, backend picked at the interview. `references/tts-backends.md`.
9. **Captions and mix.** `scripts/captions.py`, then the delivery settings in this file.
10. **QA.** Muted first: the story must read from images alone. Then with sound. Then in the app on a phone, where the UI eats pixels.

Every stage ends on something the user can look at. Report at the script, at the cast sheet, and at the first cut, not at the end.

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

## Files in this package

- `SKILL.md` this file: run order, routes, delivery spec.
- `README.md` install and first-run checklist for a fresh agent.
- `references/interview.md` the six questions and what each answer changes.
- `references/video-deconstruction.md` genre DNA measured from four real references, per-video story engine and caption style, sampling and transcription recipes.
- `references/set-building.md` real asset sourcing, the five pass building ladder, PBR texture library rules, lighting and shadows, seven set gates.
- `references/blender-route.md` cast schema, blocky rigs, EEVEE render settings, Roblox FBX and R15 limits.
- `references/roblox-studio-route.md` built-in Studio MCP server, Moon Animator 2, Luau cutscene skeleton, post FX, OBS capture.
- `references/tts-backends.md` ElevenLabs vs Google vs edge-tts: tags, costs, commands, loudness.
- `references/sources.md` every claim with a status-checked link.
- `templates/script-master.md` script skeleton, worked example, caption segmentation, what to avoid.
- `templates/script-example.md` the worked script as plain narration lines, renderable as-is.
- `templates/example-board.json` finished 12 shot board for the example script.
- `scripts/new_project.py` scaffold a project folder.
- `scripts/tts.py` render narration with the chosen backend, tag stripping, retries.
- `scripts/captions.py` cue JSON to burned ASS captions, per-series colour, safe-area margin.
