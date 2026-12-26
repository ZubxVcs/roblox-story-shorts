---
name: roblox-story-shorts-chat
description: Chat-only edition. Write Roblox-style 3D story shorts without any tools.
version: 1.0.0
author: Karl
license: MIT
---

# Roblox story shorts, chat edition

This edition is for plain chat models: Claude in a browser, Gemini, ChatGPT, anything without a shell or file system. Nothing here needs a script to run. You get a finished script, a shot board, caption cues, image prompts and a voice-ready narration. The human pastes those into the image tool, the voice tool and the editor.

If your host can run code or read files, use the terminal edition instead: it renders for real and burns captions with ffmpeg.

## How to use this file

1. Paste this whole file as the first message of a new chat, or into the project instructions.
2. Answer the six questions below in one message.
3. Ask for the next artifact: script first, then board, then prompts, then voice text. One artifact per message, so each one can be checked before the next.

## The interview, before anything else

Ask all six at once, numbered, and stop. If the user says "you pick", take the default and say which you took.

1. Series or one-off? (default: one-off, but keep the cast so a sequel exists)
2. Do you have the characters already? Which Roblox rig, R6 or R15, and which catalog accessories (hair, hats, glasses, clothes)? If not, describe who they are and I pick.
3. How many characters, and which one narrates? With two or more, offer two or three story shapes that use them differently.
4. Which story engine:
   - the rule: an impossible rule stated as normal procedure, then the cost of breaking it
   - the flaw: a creature that always gets one thing wrong, and the narrator finds the one it missed
   - the place: an ordinary location with an impossible door in it
5. Voice backend: ElevenLabs (emotion tags, paid), Google TTS in AI Studio (style prompt, free tier), edge-tts (free, no emotion), or just give me the text (default).
6. Length and caption colour: 60 to 90 s or 2 to 3 minutes; white, yellow or red caption on black stroke.

## Script formula

180 to 280 words for two minutes. One fact per sentence, present tense, first person. Sentence one states the rule as if it were normal procedure. Numbers instead of adjectives. The last line cuts mid-action, no resolution.

Skeleton:

- Hook: "In this town, <rule stated as normal>."
- Life: what the rule looks like on a normal day, one concrete detail per sentence.
- Precedent: how many years, how many people, one named case.
- Stakes: what happens to the one who breaks it, flat tone.
- Turn: the narrator's own case, this time.
- Detail: one thing that is wrong, and the narrator noticing it a beat late.
- Cut.

Worked example, 149 words:

> In this town, the bell rings at seven and everybody stops walking.
> [flat] Not the church bell. The one in the water tower, and nobody has ever seen the rope.
> My grandmother says it started the year the mine closed. [exhales sharply] She says it is counting.
> Forty-one rings the year my uncle left. Forty-one was his age.
> [deadpan] Nobody talks about it at breakfast. You eat, you go to school, you come home before seven.
> [slower] Last Tuesday I was late. I was on the bridge when it started.
> I counted with it, because counting is what you do when you are scared.
> [whispers] Forty-two.
> [short pause] I am fifteen. My father is forty-two.
> I ran home and he was standing in the kitchen with his back to me, holding the door handle like he had forgotten which way it turned.
> [voice breaking] He did not turn around when I said his name.
> [trembling] The bell was still going.

Forbidden: adjectives doing the work of facts, explaining the rule twice, a resolved ending, copying a reference beat for beat.

## Emotion tags (ElevenLabs only)

Tags in square brackets are stage directions, not words. They only work on `eleven_v4` or `eleven_v3`. On `eleven_multilingual_v2` they are ignored, so the read sounds flat no matter how many you write. That is the first thing to check when a user says "emotion is missing".

Budget: 8 to 14 tags per 250 words, one tag per change of delivery. Past 20 the model drops them or reads them aloud.

- Directions: `[happy]` `[sad]` `[excited]` `[angry]` `[annoyed]` `[appalled]` `[thoughtful]` `[surprised]` `[sarcastic]` `[nervous]` `[scared]` `[terrified]` `[calm]` `[flat]` `[deadpan]` `[urgent]` `[tired]` `[hopeful]` `[disgusted]` `[curious]` `[playful]` `[serious]` `[threatening]` `[pleading]` `[mocking]` `[relieved]` `[defeated]` `[cold]` `[gentle]` `[stern]` `[frantic]` `[hesitant]` `[confident]`
- Non-verbal: `[laughs]` `[chuckles]` `[sighs]` `[exhales sharply]` `[inhales deeply]` `[clears throat]` `[gasps]` `[swallows]` `[stammers]` `[whispers]` `[shouts]` `[screams]` `[trembling voice]` `[voice breaking]` `[breathless]` `[crying]` `[sobbing]` `[muttering]` `[short pause]` `[long pause]`

Rules: never tag the first line, never stack two tags back to back, never tag a line that punctuation already carries, never write a tag that describes a picture (`[grinning]`, `[pacing]`). Descriptive tags beat single words: `[voice cracking, barely holding it together]` works better than `[sad]`.

In the voice tool, set stability to Creative or Natural. Robust ignores tags. No SSML breaks on v4 or v3: use ellipses, full stops and `[short pause]`.

## Shot board

One row per narrated sentence. No two neighbouring shots with the same size and angle. An insert (hands, object, paper) at least every third shot. One camera move per shot.

| id | line (the sentence) | size | move | what is on screen | caption cues |
|---|---|---|---|---|---|
| s01 | In this town, the bell rings at seven and everybody stops walking. | extreme wide | static | water tower over rooftops at dusk, street frozen mid step | in this town / the bell rings / at seven |
| s02 | Not the church bell. The one in the water tower. | close up | tilt up the tower legs | rusted ladder, no rope, camera climbing past where the rope should be | not the church bell / the one in the water tower |

Sizes to rotate: extreme wide, wide, medium, over the shoulder, close up, extreme close up, insert.
Moves: static, slow push in, dolly back, tilt up, pan, handheld drift, cut to black.

## Image prompts, when there is no 3D app

For each shot write one prompt. Consistency comes from a fixed descriptor string per character and per place, copied word for word into every prompt of the episode.

Character block, written once and reused exactly:

```
ROBLOX R6 avatar, blocky six part body, square head with stud on top, hard edges, no smooth shading,
skin #F5CD30, brown blocky hair (catalog style), black rectangular glasses, white shirt, black trousers,
height 5 studs, proportions 1:1 blocky
```

Place block, written once per location:

```
cold blue night, tiny town square, red brick two storey buildings with white window frames,
warm yellow light in every window, wet cobblestone, streetlamp, fog, cathedral tower behind the roofs
```

Shot prompt = style line + character block(s) + place block + this shot's size, move and action + camera language + format:

```
Roblox style 3D render, cinematic, 9:16 vertical, 1080x1920,
<character block>, <place block>,
low angle wide shot, character small in frame at the left third, water tower filling the sky,
long shadows, shallow depth of field, film grain, moody teal and amber grade,
no text, no caption, no UI, no watermark
```

Rules that keep the look consistent:

- Same words for the character in every prompt, character for character. Paraphrasing is what makes the face change.
- Same palette words and same light words in every prompt of an episode.
- Put "no text, no caption, no UI" at the end of every prompt; captions are added in the edit.
- One action per shot. Two verbs in a prompt gives two half-poses.
- Generate three takes per shot, keep the one where the silhouette matches the character block.

## Captions

Cues are 1 to 3 words, grouped by breath, cut on the stressed word. Numbers sit alone (`forty-two`). Hold the last cue of a sentence about 200 ms longer. Never let a cue cross a shot change. Text is the script word for word, never paraphrased.

In the editor (CapCut, DaVinci, ffmpeg), style: bold condensed sans, white or yellow fill, thick black stroke, no box, centred, sitting about 420 px above the bottom edge of a 1920 px frame so the platform UI does not cover it.

## Assembly, for the human

1. Voice: paste the narration (with tags) into ElevenLabs v4 with stability Creative, or run Google/AI Studio with a style prompt, or edge-tts for a draft.
2. Stills: paste each shot prompt, 3 takes, pick one. 9:16, 1080x1920.
3. Motion: import the stills in order, one clip per shot, 2 to 4 seconds, plus a slow push or a small pan per clip. Do not zoom every shot the same way.
4. Audio: the voice track decides clip length. Split the narration per sentence, lay it on the timeline, then cut the clips to the audio, not the reverse.
5. Sound: one low music bed at about -22 dB under the voice, a few spot effects (wind, a ring, a door).
6. Captions: burn the cues in.
7. Export: 1080x1920, 60 fps (30 is acceptable for stills), H.264, AAC 128k, around -14 LUFS.
8. QA: watch muted first. The story must read from the pictures alone. Then watch on a phone.

## What this edition cannot do

It cannot model, rig, animate or render 3D, and it cannot pick frames or run ffmpeg. It produces the script, the board, the prompts, the voice text and the cue timings; the human or the terminal edition does the pixels. If a chat host gives you image generation, use it for the stills and say plainly that the motion is a 2D push on a still, not a 3D camera move.
