# Genre DNA, measured from reference videos

Four reference shorts, all vertical, all 2 minutes plus, all broken down frame by frame and by transcript.

| Reference | Length | fps | Story engine | Caption style | Look |
|---|---|---|---|---|---|
| `tiktok.com/@noobertrants` | 161 s | 60 | One kid a year plays a game (chess) against the town monster | white bold, black stroke, lower third | Slender-like elongated monster, wooden interior, snowy town square |
| `tiktok.com/@yougplat` | 151 s | 60 | Skinwalkers on a farm, one detail always wrong | white bold, black stroke | Night farm, big moon, glowing windows, animal and family cast |
| `tiktok.com/@jexario` | 138 s | 60 | Something follows the narrator; voices | yellow bold, black stroke | Fog, dutch angles, colossal tripod silhouettes, red neon ground glow |
| `tiktok.com/@leostoryvault` | 148 s | 24 | Portal in a bedroom at 12:00 AM | white bold plus a red time/location tag | Theme-park castle, neon portal to a starfield, cosmic void |

What holds across all four:

| Aspect | Observed |
|---|---|
| Characters | Classic blocky Roblox avatars, decal faces, simple clothing textures; monsters are custom elongated low-poly rigs, not Roblox assets |
| Sets | Custom towns, farmhouses, bedrooms, theme-park exteriors; detailed props, warm window glow against cold night skies |
| Camera | Staged, no gameplay POV: low-angle monster shots, MCU reactions straight to lens, wide establishing shots, prop inserts, dutch tilt for dread |
| Text | One to three words at a time, bold sans with a black stroke, centred in the lower third; the colour varies per series, the stroke never does |
| Cut | A new shot every 1 to 2 s; one sentence spans 1 to 3 shots, so the picture changes mid-line |
| Audio | Single narrator, close mic, no music under the first line, low bed later |

Style is set per series, not per shot: one caption colour, one palette, one lens, one light mood. Choosing a new caption colour mid-series is the fastest way to make an episode look like a different channel.

## Narration formula

The opening sentence states an impossible rule as if it were normal procedure, then the narrator explains the rules of the world in short declarative sentences and closes mid-action.

Shape, with the role of each line:

1. Rule as premise: "In this town, once a year, one kid has to play a game against it."
2. Escalation by detail: rules carved in stone, it has never lost, this year it is me.
3. Stakes stated flatly: if it wins it eats you in front of everyone.
4. Proof by precedent: a hundred years, a hundred kids, one named example.
5. Cliffhanger: the named example is found in four seconds, cut.

The same skeleton carries the second reference: "In this town, skinwalkers always get one thing wrong", then three specific wrong details (knees backwards, two left hands), then the narrator's own unresolved case, then the fence rule that explains the set.

Rules that hold for scripts: no adjectives doing the work of facts, no dialogue, never explain the rule twice, name one character early so the audience has someone to lose.

A fourth engine, for the non-horror variant: an ordinary time stamp ("12:00 AM, bedroom") turns into an impossible object, and the last shot moves the cast into a place with different physics. Same sentence rhythm, no threat until the portal opens.


## Measuring cut rhythm with ffmpeg

Numbers beat impressions: run scene detection and read the shot-length distribution before trusting a reference's pacing.

```bash
FF=/home/karl/.hermes/tools/ffmpeg-9.0.1-linux-x64/bin/ffmpeg
# timestamps of every cut (threshold 0.35 suits fast-cut shorts)
$FF -hide_banner -i ref.mp4 -vf "select='gt(scene,0.35)',metadata=print:file=cuts.txt" -an -f null -
grep -c pts_time cuts.txt          # cut count
grep -o 'pts_time:[0-9.]*' cuts.txt | cut -d: -f2 | sort -n   # then diff neighbours in python for median/mean/p75
# one thumbnail per cut, tiled 20 to a sheet, for a vision pass over locations and shot types
$FF -hide_banner -loglevel error -i ref.mp4 -vf "select='gt(scene,0.35)',scale=200:356,tile=5x4" -fps_mode vfr sheet_%02d.jpg
```

- ffmpeg 9 dropped `-vsync`; use `-fps_mode vfr`, otherwise the tiling command errors out.
- 8 minutes of 720p yields 275 cuts and 14 sheets; look at 4 or 5 sheets spread across the video, not all of them, to list the locations and insert props.
- Quote the median and the share of shots under 2 s, not the mean alone: a handful of 4 s shots skews the mean.

## Sampling a reference video on a weak box

HEVC 1080p60 re-decodes from the nearest keyframe on every `-ss`, so six accurate seeks can take many minutes. Do one sequential pass and let ffmpeg drop frames:

```bash
FF=/home/karl/.hermes/tools/ffmpeg-9.0.1-linux-x64/bin/ffmpeg
# one pass, one frame every 24 s, small tiles
$FF -y -v error -i ref.mp4 -vf "fps=1/24,scale=360:-1" -frames:v 6 s_%d.jpg
$FF -y -v error -i s_%d.jpg -vf tile=3x2 -frames:v 1 sheet.jpg
```

One image per video is enough to read style, framing, sets and caption position. Read it with vision rather than guessing from the title.

## Narration extraction

Pull 20 s of audio and transcribe through 9Router (`gemini/gemini-3.8-flash` via `/v1/audio/transcriptions`); the transcript is what reveals the sentence rhythm, which no contact sheet shows:

```bash
$FF -y -v error -ss 0 -t 22 -i ref.mp4 -vn -ac 1 -ar 16000 a.wav
```

If the model answers 503 on load spikes, retry with `gemini/gemini-3.5-flash-lite`. Groq models through 9Router fail on multipart, see the 9router-stt skill.

## Caption look

Bold sans, white fill, 2 to 4 px black stroke, no box, no shadow blur, centred in the lower third above the platform UI. Present 1 to 3 words per cue, roughly in time with the voice, and let the last word of a sentence hold a beat longer than the others.


## Reference: `@nitestrs`, the long-form snowy town law short (8 minutes)

Measured with ffmpeg scene detection (`select=gt(scene,0.35)`), 480 s, 275 cuts.

| Metric | Value |
|---|---|
| Median shot | 1.58 s |
| Mean shot | 1.74 s |
| 75th percentile | 2.07 s |
| Longest shot | 4.4 s |
| Shots under 2 s | 176 of 275 |

Premise shape: "One sneeze and the whole town works for you, and your mom has to sit by your bed all day. It's the law." A made-up town law stated flat, then the narrator explains the price of using it, then the twist is a small object (a clipboard, a note, a bowl) that changes the meaning.

Locations visited inside 8 minutes, each with its own palette: snowy street with row houses and red banners, `COBBLE ST. KITCHEN` brick storefront and delivery hatch, bakery kitchen with range hood and soup pot, hallway with green front door, two bedrooms (blue plaid quilts), a barn with a blocky horse, a doctor's exam corner. Cut back and forth between the street and the bedroom every few seconds.

Shot types in the mix: wide establishing shot, medium, close-up reaction, over-the-shoulder, and prop inserts (soup bowl with a star crouton, clipboard form `SICK DAYS`, pinned note `SOUP IN THE POT. WEAR THE HAT`, book `BEDTIME STORIES`, a bread slice, a CRT TV).

Captions: single lowercase words, yellow fill, thick black outline, lower third. One or two words per shot, timed to a syllable.
