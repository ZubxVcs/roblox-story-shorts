# Voice: three backends, one script

The narration is the spine of this format. A flat read kills a good board, so pick the backend at the interview stage, before a single shot is built.

`scripts/tts.py` speaks to all three. Emotion markers in square brackets are kept for ElevenLabs and stripped for the other two, so one master script feeds every engine.

## Pick one

| Backend | Quality | What it costs | Emotion control | Needs |
|---|---|---|---|---|
| ElevenLabs | Best in class, closest to the reference narrators | Paid per character. A 250 word read is cents on the starter tier | Audio tags, per-voice settings, multi-speaker dialogue | `ELEVENLABS_API_KEY`, a voice id from Voice Lab |
| Google (Gemini TTS in AI Studio) | Very good, natural, fewer voices | Free tier in AI Studio, then paid | One style prompt for the whole read, no inline tags | `GOOGLE_API_KEY` from AI Studio |
| edge-tts | Good enough for drafts and timing tests | Free, no key | None | `pip install edge-tts`, outbound access to the Edge speech websocket |

Build the whole episode on edge-tts. Spend on ElevenLabs only once the cut is locked. Re-recording narration after a re-cut is the most common wasted spend in this pipeline.

## Why a read comes out flat (read before adding tags)

Three causes, in the order they actually happen:

1. **Wrong model.** `eleven_multilingual_v2` does not read audio tags. Every `[nervous]` is ignored or spoken as a word. If the narration sounds like an audiobook while the script is full of directions, this is the cause, not the tag count. Tags need `eleven_v4` or `eleven_v3`.
2. **Stability too high.** High stability keeps the previous delivery no matter what the tag says. Tag-driven acting needs Creative or Natural.
3. **Tags that describe pictures.** `[standing]`, `[grinning]`, `[pacing]`, `[music]` are not audio directions and do nothing. `[nervous]`, `[shaky breath]`, `[sighs]` describe sound and work.

So on "is five tags too few": the count is not the problem, the wrong model is. Five good tags on v4 beat twenty tags on v2.

## ElevenLabs

### Models that read tags

| Model id | Use it for | Notes |
|---|---|---|
| `eleven_v4` | Default in `tts.py`, most emotionally expressive | Best tag obedience, 90+ languages |
| `eleven_v3` | Fallback, still expressive | Tag support started here, 70+ languages |
| `eleven_multilingual_v2` | Only for a language edge case or maximum stability | **Ignores audio tags**, keep the script clean if used |
| `eleven_v4_turbo` | Real time, about 100 ms | Below film-voice quality |

### Stability in plain terms

`--stability creative` (0.15) is the default in `tts.py`, because this genre lives on delivery changes. `natural` (0.45) is the safe middle. `robust` (0.85) suits long uninterrupted reads where boring beats a hallucination; it also flattens tags.

The cost of low stability is improvisation: an added breath, a swallowed comma, half an invented word. That is why takes get listened to before the edit, and why `--seed` exists.

### The tag system

Tags are **free-form natural-language instructions**, not a fixed menu. `[nervous]` and `[voice cracking, barely holding it together]` are both legal, and the longer one often works better because it says what to do instead of what to feel.

Two families:

**Directions**, how the line is delivered: `[happy]`, `[sad]`, `[excited]`, `[angry]`, `[annoyed]`, `[appalled]`, `[thoughtful]`, `[surprised]`, `[sarcastic]`, `[nervous]`, `[scared]`, `[terrified]`, `[calm]`, `[flat]`, `[deadpan]`, `[urgent]`, `[tired]`, `[hopeful]`, `[disgusted]`, `[curious]`, `[playful]`, `[serious]`, `[threatening]`, `[pleading]`, `[mocking]`, `[relieved]`, `[defeated]`, `[cold]`, `[gentle]`, `[stern]`, `[frantic]`, `[hesitant]`, `[confident]`, `[sympathetic]`.

**Non-verbal**, a sound the body makes: `[laughs]`, `[chuckles]`, `[sighs]`, `[exhales sharply]`, `[inhales deeply]`, `[clears throat]`, `[gasps]`, `[swallows]`, `[sniffs]`, `[yawns]`, `[stammers]`, `[whispers]`, `[shouts]`, `[screams]`, `[trembling voice]`, `[voice breaking]`, `[breathless]`, `[crying]`, `[sobbing]`, `[muttering]`, `[singing]`, `[imitating]`, `[short pause]`, `[long pause]`.

The official prompting guide names `[laughing]`, `[chuckles]`, `[sighs]`, `[clears throat]`, `[short pause]`, `[long pause]`, `[exhales sharply]`, `[inhales deeply]` as non-verbal examples, and `[happy]`, `[sad]`, `[excited]`, `[angry]`, `[whisper]`, `[annoyed]`, `[appalled]`, `[thoughtful]`, `[surprised]` as directions. Everything past that list is inference from the same rule: describe something audible.

### How many tags is right

| Words | Tags that land well | What it sounds like |
|---|---|---|
| 150 | 5 to 8 | One or two turns in the delivery, plus breath |
| 250 | 8 to 14 | Full acted read, still stable |
| 250+ | 15 to 20 | Drama heavy, expect re-rolls and check for invented words |
| 250 | 25+ | Model starts ignoring or stacking tags, or reading them aloud. Back off |

Rules that matter more than the count:

- One tag per beat, placed where the delivery changes. A tag every sentence gives a narrator with no memory of the last line.
- Never stack two tags back to back. `[sad][sighs]` is noise; `[sad]` and a beat later `[sighs]` is acting.
- Do not tag a line that punctuation already carries. `Forty-two.` needs no `[scared]`.
- Never tag the first line. The hook lands flat and confident; the fear comes later.
- Non-verbal tags outrank emotion words in this genre. One `[exhales sharply]` before a reveal does more than three `[scared]` in a row.
- A pause is a direction. `[short pause]` after a number buys the audience a beat for free.

### Pauses

v4 and v3 do not support SSML `<break>`. Use `[short pause]`, `[long pause]`, ellipses and full stops. Ellipses stretch the word before them, a full stop cuts. That is the whole toolkit and it is enough.

### Multi-speaker dialogue

Two characters read better through the dialogue endpoint than through two separate renders, because the model hears the turns around each line. `scripts/tts.py --dialogue` takes a JSON list of turns:

```json
[
  {"voice_id": "VOICE_ID_NARRATOR", "text": "[nervous] It rang again. Forty-two, dad."},
  {"voice_id": "VOICE_ID_FATHER", "text": "[flat] I know. [long pause] Don't answer it."}
]
```

```bash
python3 scripts/tts.py --backend elevenlabs --dialogue dialogue.json \
    --out audio/vo/ep01_dialogue.mp3 --model eleven_v4 --stability creative
```

Limits from the API reference: up to 10 distinct voices, summed text at or below 2,000 characters per request, output is nondeterministic so pass `--seed` when a take must reproduce. Each turn carries its own tags.

## Google (Gemini TTS in AI Studio)

Very good quality, fewer voices, and the only emotion lever is one style prompt for the whole read.

```bash
python3 scripts/tts.py --backend google --script script.md --out audio/vo/ep01.wav \
    --voice Kore --key $GOOGLE_API_KEY --style "frightened whisper, close mic, slow"
```

Write the style like a direction to an actor ("close mic, scared, holding it together"), not an adjective list. Tags in the script are stripped automatically, so the same master script works.

The API returns raw PCM inside JSON, not a file. `tts.py` decodes it, reads the sample rate from the mime type and wraps it with ffmpeg. By hand:

```bash
curl -s "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash-preview-tts:generateContent?key=$GOOGLE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"contents":[{"parts":[{"text":"Say in a frightened whisper: In this town, once a year, one kid plays a game against it."}]}],
       "generationConfig":{"responseModalities":["AUDIO"],
       "speechConfig":{"voiceConfig":{"prebuiltVoiceConfig":{"voiceName":"Kore"}}}}}' \
  | python3 -c "import sys,json,base64; d=json.load(sys.stdin); sys.stdout.buffer.write(base64.b64decode(d['candidates'][0]['content']['parts'][0]['inlineData']['data']))" \
  > raw.pcm
ffmpeg -y -f s16le -ar 24000 -ac 1 -i raw.pcm out.wav
```

## edge-tts

Free, no key, no emotion, and the right tool for timing a board before spending money.

The websocket drops the first connection often enough that one attempt reads as "TTS is broken". `tts.py` retries three times; a single error means nothing. Tested here: a 16 word line rendered to 4.27 s of mono 24 kHz MP3.

Voices worth trying in this genre:

- `en-US-GuyNeural` (default), plain documentary flat
- `en-US-AndrewNeural`, warmer, "a friend telling you what happened"
- `en-GB-RyanNeural`, colder, folk horror
- `--rate +8%` to `+12%` keeps short sentences moving; `--list-voices` for the rest

Never ship edge-tts audio. It is a draft engine; the compression is audible under music.

## After the read

1. Trim silence at head and tail, keep about 120 ms before the first word.
2. Split per shot from `board/shots.json` and the waveform, not fixed intervals. A shot ends where the sentence ends.
3. Loudness: -14 LUFS integrated, true peak under -1.5 dBTP.
4. Keep raw takes in `audio/vo_src/`. When one line lands badly you re-roll that line, not the episode.
5. Listen once at phone volume before the edit. A tag that reads as drama on headphones can read as a mistake on a speaker.
