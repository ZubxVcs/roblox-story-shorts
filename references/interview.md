# The interview, before a single shot

Ask these up front, in order, one question per message. Every answer changes something downstream, and the ones asked late are the ones that cost a re-cut. If Karl says "you pick", take the recommended option and say which one you took, so a wrong guess is cheap to correct.

## 1. Is this a series or a one-off?

Series means episode 2 has to look like episode 1: same town, same cast, same caption colour, same narrator. Lock `cast.json` and `style.json` and never change them mid-series. One-off means you can experiment, but you still save the cast so a sequel exists.

## 2. Do the characters already exist?

If yes, ask what exists and where, then import and save before building:

- Roblox avatar or an uploaded model: bring it into Studio, or export FBX/GLB and import with the 3D Importer (see `references/blender-route.md` for the limits that make the import work).
- Blender model or a GLB in a project folder: drop it in `characters/`, name it `<character_id>.glb`, keep the proportions in `cast.json`.
- Roblox Creator Store prop or a Toolbox model: insert, save to the place, do not rebuild.

Ask also for the look source: which Roblox rig they want (R6 reads classic blocky, R15 bends better), whether they already have catalog accessories picked (hair, hats, glasses, clothes), and whether they have a Creator Store inventory to pull from. If they have nothing picked, choose assets from the Creator Store and log every asset id in `cast.json` and `assets/catalog.json`. Never approximate an accessory by modelling it.

Then save the character as something editable: a `characters/<id>.json` entry with the rig, the asset ids, the numeric proportions and the palette, plus a rendered front/side/back turnaround in `characters/ref/`. A character that only exists as a mesh in one .blend is not reusable; the JSON plus the reference renders are what make it editable in episode 2.

If no, start from the official R6 or R15 rig (fields in `references/blender-route.md`, asset sourcing in `references/set-building.md`), dress it with catalog accessories, and gate on the thumbnail test: the character must read at 200 px wide by silhouette plus one colour.

## 3. How many characters, and who is the narrator?

The genre is first person, so one of them is always the voice.

- One character: no branching, go.
- Two or more: ask which one narrates, and offer two or three story shapes that use the cast differently. For a narrator plus a threat, the shapes are usually "the narrator survives and explains", "the narrator is the threat", or "two narrators contradict each other". Let the story pick, not the template.
- More than three: cut the cast. A 2 minute short carries one protagonist and one or two supporting roles, and the rest become silhouettes in the crowd.

## 4. What story engine?

Offer three, from `references/video-deconstruction.md`:

1. The rule: one impossible rule stated as normal procedure, then the cost of breaking it.
2. The flaw: a creature or event that always gets one thing wrong, and the narrator finds the one it missed.
3. The place: an ordinary location with an impossible door in it, and the last shot moves the cast somewhere with different physics.

Ask for the town or the setting name if Karl has one. A named place is what makes episode 2 feel like the same channel.

## 5. Voice backend?

ElevenLabs for the final read with inline emotion tags, Google TTS in AI Studio for free natural voice with a style prompt, edge-tts for free drafts with no key. Full comparison, tags, costs and commands in `references/tts-backends.md`.

Recommended: build the episode on edge-tts, spend on ElevenLabs only when the cut is locked. Say that out loud before picking, so nobody is surprised by the bill.

## 6. Length and caption colour?

60 to 90 s for a hook test, 2 to 3 minutes for the genre standard. One caption colour per series, chosen once, from white, yellow or red. Yellow reads best on dark sets, white on bright ones.

## What to save after the interview

- `cast.json`, `style.json` in the project root
- `characters/<id>.json` plus `characters/ref/*_front|side|back.png`
- `board/shots.json` and `board/cues.json`
- `audio/vo_src/` raw takes, `audio/vo/` per-shot audio

Then run `scripts/new_project.py <dir> --title "..."` before any of that, so the folders and the JSON shape are already right.
