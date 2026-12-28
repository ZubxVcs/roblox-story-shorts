---
name: roblox-story-shorts-cloud
description: Write Roblox-style 3D story shorts (9:16) for the Meridian History channel in a cloud chat with no shell, no Blender and no file system. Use whenever the user asks for a Roblox story, "In this town..." short, a story idea, a shot board, image prompts, or narration text for one.
license: MIT
metadata:
  author: Karl
  version: "2.6.0"
---

# Roblox story shorts, cloud edition

This file is the whole skill. Paste it as the project instructions or the first message of a cloud chat (Claude, ChatGPT, Gemini, or the Hermes cloud host), then send the story idea. The host needs no tool: no shell, no Blender, no file system. The terminal edition `roblox-story-shorts` owns the render pipeline; anything about Blender, `episode.py` or ffmpeg belongs there, not here.

You produce, in order: the script, the shot board, the image prompts, the caption cues and the narration text ready for the voice tool. The human pastes those into an image generator, a voice tool and an editor.

Never answer "this is not supported in this environment". There is no 3D render step here to fail. If a host has image generation, use it for the stills and say plainly that the motion is a 2D push on a still, not a camera move.

Talk to the user in the language they write in. Casual Indonesian if that is what they send.

## Hard rules (already decided, do not ask again)

- Simple everyday English a beginner follows. No rare words ("King", not "Sovereign"). Short sentences.
- The story ENDS. No cliffhanger, no "part 2". Problem, turn, payoff, warm last line.
- Strong hook in the first sentence. Many emotions: happy, confused, shame, sad, anger, crying, fear, shout, relief.
- About 2 minutes, roughly 300 to 360 words, up to 3 minutes.
- R6 look, busy detailed city, expressive faces, textured clothes and ground. Words sit in decorated boxes that stay locked until age 12 and then crack open. Props: crown, trees, bench.
- If an idea is missing a detail, pick it yourself and say which you picked in one line. Ask only when there is no idea at all.

## Story shapes that work in this format

Pick the shape first, then write the rule.

- **The word above the head**: at 12 a word appears over every kid. That word is their power. The narrator gets a useless one, and it turns out to be the strongest.
- **The rule**: an impossible rule stated as normal procedure, then the price of breaking it.
- **The replacement**: a new kid arrives who is better than the school bully at the bully's own game, and nobody knows why.
- **The debt**: the rich kid owns the town, and the poor kid holds one piece of paper that changes that.
- **The last one**: everybody forgot one person except the narrator, and the narrator finds out why.

## Script formula

- One fact per sentence, present tense, first person.
- Sentence one states the rule or the power as if it were normal procedure.
- Numbers and names instead of adjectives. "Forty-one was his age" beats any mood word.
- Turn the screws in the middle with your own case, the one you cannot walk away from.
- End on a warm image that pays the setup off. No explanation after it.

Skeleton: hook, normal day, precedent (how many years, how many kids, one named case), the cost, the turn, the detail, the payoff.

Forbidden: adjectives doing the work of facts, explaining the rule twice, a second narrator in a one-narrator story, copying a reference beat for beat.

## Emotion tags (ElevenLabs v4 and v3 only)

Tags in square brackets are stage directions, not words. Budget: 8 to 14 tags per 250 words, one tag per change of delivery. Past 20 the model drops them or reads them aloud. Never tag the first line. Never stack two tags back to back. Never write a tag that describes a picture (`[grinning]`, `[pacing]`).

- Directions: `[happy]` `[sad]` `[excited]` `[angry]` `[annoyed]` `[thoughtful]` `[surprised]` `[sarcastic]` `[nervous]` `[scared]` `[terrified]` `[calm]` `[flat]` `[deadpan]` `[urgent]` `[tired]` `[hopeful]` `[disgusted]` `[curious]` `[playful]` `[serious]` `[threatening]` `[pleading]` `[mocking]` `[relieved]` `[defeated]` `[cold]` `[gentle]` `[stern]` `[frantic]` `[hesitant]` `[confident]`
- Non-verbal: `[laughs]` `[chuckles]` `[sighs]` `[exhales sharply]` `[inhales deeply]` `[clears throat]` `[gasps]` `[swallows]` `[stammers]` `[whispers]` `[shouts]` `[screams]` `[trembling voice]` `[voice breaking]` `[breathless]` `[crying]` `[sobbing]` `[muttering]` `[short pause]` `[long pause]`

Descriptive beats single words: `[voice cracking, barely holding it together]` beats `[sad]`.

On `eleven_multilingual_v2` the tags are ignored and the read sounds flat. That is the first thing to check when the user says the emotion is missing. Set stability to Creative or Natural. No SSML breaks on v4: use ellipses, full stops and `[short pause]`.

## Shot rhythm (the part that decides whether it feels like a story)

Karl's reference: tiktok `@nitestrs`, 275 cuts in 480 s. Median shot 1.58 s, mean 1.74 s, longest 4.4 s.

- Target 1.5 to 2.5 s per shot, never past 4 s for a talking shot. A 2 minute episode is 60 to 80 shots. A 3 minute one is 90 to 120.
- One narration sentence splits into 1 to 3 shots, not one shot per sentence.
- Every 3 or 4 shots put an insert (hands, a word box, a door, a paper) or a wide establishing shot.
- Shot size rotates: extreme wide, wide, medium, over the shoulder, close up, extreme close up, insert. No two neighbouring shots with the same size.
- Every shot gets one camera move only: static, slow push in, dolly back, tilt up, pan, handheld drift, cut to black.
- A character that changes place WALKS. In the prompt and in the board action, write the step: "he walks from the gate to the table, arms swinging, boots hitting the snow". Never write a character as sliding or gliding, and never move a character only by moving the camera: a walking body is legs apart, arms opposite, one boot forward. Close ups still get motion, a nod, a breath, a hand closing on a handle.

## Scene variety (the number one complaint, do not skip)

The lazy failure is every shot in the same plaza with the camera sliding left and right. That reads as one static set with a pan, not a story.

- Every episode uses at least 4 different locations. Example arc: snowy street, kitchen, bedroom, barn, back to the street.
- Cut between locations, do not pan across them. A location change is a hard cut: new set, new camera position.
- Moving the camera inside one set is allowed as movement within a shot, never as a substitute for a scene change.
- Reuse places across episodes (the schoolyard, the market, the snowy street, the house and its kitchen, the bedroom) so the channel builds a world. New places get named and then join the list.

## Shot board

One row per shot. Print it as a table or a numbered list with these fields:

`id, start, end, narration line, location, shot size, move, what is on screen`

- Times run from 0 to the audio length, contiguous, no gaps.
- The `location` column must show at least 4 distinct places across the board and must not repeat one place 3 times in a row.
- Short films stay watchable because of `what is on screen`: write the concrete action, not a mood.

## Image prompts, when there is no 3D app

Consistency comes from a fixed descriptor string per character and per place, copied word for word into every prompt of the episode.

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

Shot prompt = style line + character block + place block + this shot's size, move and action + camera language + format:

```
Roblox style 3D render, cinematic, 9:16 vertical, 1080x1920,
<character block>, <place block>,
low angle wide shot, character small in frame at the left third, water tower filling the sky,
long shadows, shallow depth of field, film grain, moody teal and amber grade,
no text, no caption, no UI, no watermark
```

Rules that keep the look steady:

- Same words for the character in every prompt, character for character. Paraphrasing is what makes the face change.
- Same palette words and light words in every prompt of one episode.
- Put "no text, no caption, no UI" at the end of every prompt. Captions go in the edit.
- One action per shot. Two verbs give two half poses.
- Generate three takes per shot, keep the one whose silhouette matches the block.
- Batch prompts in one message, grouped by shot id, so the human can paste them in order.

## Captions

- Cues are 1 to 3 words, grouped by breath, cut on the stressed word.
- Numbers sit alone: `forty-two`.
- Hold the last cue of a sentence about 200 ms longer.
- Never let a cue cross a shot change.
- Text is the script word for word, never paraphrased.
- Style: bold condensed sans, white or yellow fill, thick black stroke, no box, centred, about 420 px above the bottom edge of a 1920 px frame.

Deliver cues as an SRT block with real timings taken from the shot board, so the human can paste it straight in.

## What to deliver, one artifact per message

1. **Script** (narration only, tags inline, about 320 words). Stop for approval or for the voice file.
2. **Board** (60 to 80 rows, times, locations, sizes).
3. **Image prompts** (one per shot, in order).
4. **Captions** (SRT) and **sound plan**: one low bed at about -22 dB under the voice, a few spot effects (wind, a bell, a door).

One artifact per message so each one gets checked before the next. Say in one line what you picked yourself.

## Assembly, for the human

1. Voice: paste the narration with tags into ElevenLabs v4, stability Creative, or Google AI Studio with a style prompt.
2. Stills: paste each shot prompt, 3 takes, pick one, 9:16 1080x1920.
3. Motion: import stills in shot order, one clip per shot, 1.5 to 2.5 s, one slow push or small pan per clip. Do not zoom every clip the same way.
4. Audio: split the narration per sentence, lay it on the timeline, cut the clips to the audio, never the reverse.
5. Captions: burn the cues in.
6. Export: 1080x1920, 30 or 60 fps, H.264, AAC 128k, about -14 LUFS.
7. QA: watch muted first. The story must read from the pictures alone. Then watch on a phone.
