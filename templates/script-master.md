# Script template: the rule, the cost, the cut

The whole format lives in the first sentence and in how fast the sentences after it land. 180 to 280 words for a 2 minute short, one fact per sentence, first person, present tense.

Brackets are emotion markers. ElevenLabs reads them as directions, Google and edge-tts get them stripped automatically, so write once and never maintain two scripts.

> How `tts.py` reads a file: it speaks plain lines and ignores headings, blockquotes and everything inside ``` fences. The narration stays in plain lines, this file's fenced blocks are documentation, and `templates/script-example.md` is a plain narration file you can render as-is:
> `python3 scripts/tts.py --backend edge-tts --script templates/script-example.md --out audio/vo/full.mp3`

## Skeleton

```
In this town, [the rule, stated as normal procedure].

[What the rule looks like in daily life. One concrete detail per sentence.]
[Numbers and names, not adjectives: how many years, how many kids, whose brother.]
[What happens to the person who breaks it. Flat, no drama words.]

[The turn: the narrator's own case, this time.]
[One detail that is wrong, and the narrator noticing it a beat late.]
[Cut mid-action. Do not resolve.]
```

## Tag budget

Tags are directions, not decoration, and they only work on a model that reads them (`eleven_v4` or `eleven_v3`, never `eleven_multilingual_v2`). The count is a budget, not a target:

| Words | Tags | Shape |
|---|---|---|
| 150 | 5 to 8 | Two turns in the delivery plus two breaths |
| 220 to 280 | 8 to 14 | The sweet spot for this genre: about one tag every two sentences |
| 250+ | 15 to 20 | Drama heavy. Expect re-rolls and a hallucination check |
| 250 | 25+ | The model starts ignoring tags or reading them out loud |

How to spend it:

- One tag where the delivery actually changes, never one per sentence.
- Alternate a direction with a non-verbal: `[nervous]` then, a beat later, `[exhales sharply]`.
- Put the biggest non-verbal right before the turn. A breath before the reveal is worth three adjectives.
- Leave the first line untagged. Confidence first, fear later.
- Use `[short pause]` instead of punctuation tricks when a number needs air.

## Worked example (about 220 words, 13 tags)

```
In this town, the bell rings at seven and everybody stops walking.
[flat] Not the church bell. The one in the water tower, and nobody has ever seen the rope.
My grandmother says it started the year the mine closed. [exhales sharply] She says it is counting.
Forty-one rings the year my uncle left. Forty-one was his age.
[deadpan] Nobody talks about it at breakfast. You eat, you go to school, you come home before seven.
[slower] Last Tuesday I was late. I was on the bridge when it started.
I counted with it, because counting is what you do when you are scared.
[whispers] Forty-two.
[short pause] I am fifteen. My father is forty-two.
I ran home and he was standing in the kitchen with his back to me, holding the door handle like he had forgotten which way it turned.
[voice breaking] He did not turn around when I said his name.
[trembling] The bell was still going.
[long pause]
```

Why this holds up:

- First line is a rule, not a mood.
- Concrete numbers carry the dread. "Forty-one was his age" does more than any adjective.
- The turn is the narrator's own family, so the audience has someone to lose.
- The last three lines are images, no explanation, and it cuts on an unresolved action.
- Eight tags over 149 words: a direction at each turn of the delivery, a body sound where the fear lands, and pauses around the two numbers that matter.

## Light pass vs heavy pass

Same two lines, two budgets. Light is what a 150 word script looks like. Heavy is what the same moment looks like when the read still feels flat after the model and stability are correct.

```text
light:  [deadpan] Nobody talks about it at breakfast.
heavy:  [deadpan] Nobody talks about it at breakfast. [short pause] [quieter, like a secret] Not one word. [swallows]
```

Rules for the heavy pass, so it reads as acting instead of noise:

- One direction plus at most one body sound per line, never two tags adjacent.
- Add breath where the narrator would actually breathe: after a list, before a number, after a lie.
- `[quieter, like a secret]` beats `[quiet]`, because it describes the sound you want.
- Re-listen after every three tags. Past about 20 tags in 250 words the model starts dropping them and the read gets worse, not better.
- If the heavy pass sounds busy, cut tags rather than lowering stability further.

## Turning the script into captions

One cue per 1 to 3 words, grouped by breath, not by syllable. `board/cues.json` feeds `scripts/captions.py`.

Rules that matter:

- Cut the cue on the word the voice stresses, and let that word sit alone.
- Numbers get their own cue. "Forty-two." reads as a gut punch, "Forty-two rings" does not.
- Hold the last cue of a sentence about 200 ms longer than the others.
- Never let a cue cross a shot change. New shot, new cue.
- Caption text is the script word for word. Do not paraphrase in the cue; the mismatch between voice and text is what makes cheap shorts feel cheap.

## What to avoid

- Adjectives doing the work of facts. "An eerie silence" is a mood, "the birds stopped at six" is a fact.
- Explaining the rule twice. Say it once, then show the cost.
- Two narrators in a one-narrator story. If a second voice speaks, it has to be a character the plot needs, and it goes through the dialogue endpoint so the two reads hear each other.
- A resolved ending. The cut is the hook for the next episode.
- Copying a reference beat for beat. Take the shape, write a new rule, new place, new name.
- Tags on every line, or tags describing pictures (`[grinning]`, `[pacing]`). Neither does anything except make the take unstable.
