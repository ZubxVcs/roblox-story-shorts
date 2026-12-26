#!/usr/bin/env python3
"""Render the narration with whichever voice backend Karl picked.

    python3 scripts/tts.py --backend edge-tts  --script script.md --out audio/vo.mp3
    python3 scripts/tts.py --backend elevenlabs --script script.md --out audio/vo.mp3 \
        --voice <voice_id> --key $ELEVENLABS_API_KEY
    python3 scripts/tts.py --backend google    --script script.md --out audio/vo.wav \
        --voice Kore --key $GOOGLE_API_KEY --style "frightened whisper, close mic"

Emotion markers in square brackets, e.g. [nervous] or [whispers], are kept for
ElevenLabs (v3 audio tags) and stripped for every other backend, because neither
Google TTS nor edge-tts accepts inline tags. That means one master script feeds
all three backends: write the tags once, render what each engine can use.

Exit code 0 and a file that ffprobe can read means it worked; nothing else does.
"""
import argparse
import base64
import json
import os
import re
import shutil
import subprocess
import sys
import time
import urllib.request

TAG = re.compile(r"\[[^\]\n]{1,32}\]")
FFMPEG_CANDIDATES = [
    os.environ.get("FFMPEG"),
    "/home/karl/.hermes/tools/ffmpeg-9.0.1-linux-x64/bin/ffmpeg",
    shutil.which("ffmpeg"),
]


def strip_tags(text: str) -> str:
    clean = TAG.sub("", text)
    clean = re.sub(r"[ \t]{2,}", " ", clean)
    clean = re.sub(r"\n{3,}", "\n\n", clean)
    return clean.strip()


def read_script(path: str) -> str:
    """Narration only: headings, quotes, comments and fenced blocks are dropped.

    Fenced blocks are documentation (skeletons, examples, cue lists), so a
    template file can carry guidance next to the narration without it being
    read aloud. A plain script.md with bare narration lines works too.
    """
    raw = open(path, encoding="utf-8").read()
    lines = []
    in_fence = False
    for line in raw.splitlines():
        s = line.strip()
        if s.startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        if not s or s.startswith(("#", ">", "//", "<!--")):
            continue
        s = re.sub(r"^[-*]\s+", "", s)
        lines.append(s)
    return " ".join(lines)


def ffmpeg_bin() -> str:
    for c in FFMPEG_CANDIDATES:
        if c and (os.path.sep not in c or os.path.exists(c)):
            return c
    sys.exit("ffmpeg not found: set FFMPEG=<path>")


def run_edge_tts(text: str, out: str, voice: str, rate: str) -> None:
    exe = shutil.which("edge-tts")
    if not exe:
        sys.exit("edge-tts is not installed: pip install edge-tts")
    cmd = [exe, "--voice", voice, "--text", text, "--write-media", out]
    if rate:
        cmd += ["--rate", rate]
    # The Edge websocket drops the first connection often enough that a single
    # attempt reads as "TTS is broken". Two retries turn it into a slow render.
    last = None
    for attempt in range(3):
        try:
            subprocess.run(cmd, check=True, capture_output=True, timeout=180)
            if os.path.exists(out) and os.path.getsize(out) > 2000:
                return
        except subprocess.CalledProcessError as e:
            last = (e.stderr or b"").decode(errors="replace")[-300:]
        except subprocess.TimeoutExpired:
            last = "timeout after 180s"
        time.sleep(2 + attempt * 2)
    sys.exit(f"edge-tts failed after 3 tries: {last}")


def run_elevenlabs(text: str, out: str, voice: str, key: str, model: str,
                   stability: float, seed: int | None) -> None:
    url = (
        f"https://api.elevenlabs.io/v1/text-to-speech/{voice}"
        "?output_format=mp3_44100_128"
    )
    body = {
        "text": text,
        "model_id": model,
        # Low stability is what lets audio tags bend the delivery. High
        # stability reads every tag as decoration and the take comes out flat.
        "voice_settings": {
            "stability": stability,
            "similarity_boost": 0.8,
            "style": 0.55,
            "use_speaker_boost": True,
        },
    }
    if seed is not None:
        body["seed"] = seed
    req = urllib.request.Request(
        url, data=json.dumps(body).encode(),
        headers={"xi-api-key": key, "Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=300) as r, open(out, "wb") as f:
        shutil.copyfileobj(r, f)


def run_elevenlabs_dialogue(turns, out: str, key: str, model: str,
                            stability: float, seed: int | None) -> None:
    """Multi-speaker read: two or more voices in one pass, tags per turn."""
    url = "https://api.elevenlabs.io/v1/text-to-dialogue?output_format=mp3_44100_128"
    body = {
        "inputs": turns,
        "model_id": model,
        "settings": {"stability": stability},
    }
    if seed is not None:
        body["seed"] = seed
    req = urllib.request.Request(
        url, data=json.dumps(body).encode(),
        headers={"xi-api-key": key, "Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=300) as r, open(out, "wb") as f:
        shutil.copyfileobj(r, f)


def run_google(text: str, out: str, voice: str, key: str, model: str, style: str) -> None:
    prompt = f"{style}. {text}" if style else text
    url = (
        f"https://generativelanguage.googleapis.com/v1beta/models/{model}"
        f":generateContent?key={key}"
    )
    body = json.dumps(
        {
            "contents": [{"parts": [{"text": prompt}]}],
            "generationConfig": {
                "responseModalities": ["AUDIO"],
                "speechConfig": {
                    "voiceConfig": {"prebuiltVoiceConfig": {"voiceName": voice}}
                },
            },
        }
    ).encode()
    req = urllib.request.Request(
        url, data=body, headers={"Content-Type": "application/json"}
    )
    with urllib.request.urlopen(req, timeout=240) as r:
        payload = json.load(r)
    try:
        part = payload["candidates"][0]["content"]["parts"][0]["inlineData"]
    except (KeyError, IndexError):
        sys.exit(f"unexpected Google TTS response: {json.dumps(payload)[:400]}")
    raw = base64.b64decode(part["data"])
    mime = part.get("mimeType", "audio/L16;rate=24000")
    rate = 24000
    m = re.search(r"rate=(\d+)", mime)
    if m:
        rate = int(m.group(1))
    subprocess.run(
        [ffmpeg_bin(), "-y", "-v", "error", "-f", "s16le", "-ar", str(rate),
         "-ac", "1", "-i", "-", out],
        input=raw,
        check=True,
    )


STABILITY = {"creative": 0.15, "natural": 0.45, "robust": 0.85}


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--backend", choices=["edge-tts", "elevenlabs", "google"], required=True)
    p.add_argument("--script", default=None, help="plain narration file")
    p.add_argument("--dialogue", default=None,
                   help="JSON turns [{text, voice_id}] for ElevenLabs text-to-dialogue")
    p.add_argument("--out", required=True)
    p.add_argument("--voice", default=None)
    p.add_argument("--key", default=None, help="API key, or use ELEVENLABS_API_KEY / GOOGLE_API_KEY")
    p.add_argument("--model", default=None)
    p.add_argument("--rate", default="+8%", help="edge-tts speaking rate")
    p.add_argument("--style", default="", help="Google TTS style prompt")
    p.add_argument("--stability", choices=list(STABILITY), default="creative",
                   help="ElevenLabs: creative bends to tags, robust ignores them")
    p.add_argument("--seed", type=int, default=None, help="repeatable takes")
    p.add_argument("--keep-tags", action="store_true", help="keep [tags] for any backend")
    a = p.parse_args()

    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    stability = STABILITY[a.stability]

    if a.dialogue:
        if a.backend != "elevenlabs":
            sys.exit("--dialogue only works with ElevenLabs (text-to-dialogue)")
        key = a.key or os.environ.get("ELEVENLABS_API_KEY")
        if not key:
            sys.exit("ElevenLabs needs a key: --key or ELEVENLABS_API_KEY")
        turns = json.load(open(a.dialogue, encoding="utf-8"))
        if isinstance(turns, dict):
            turns = turns.get("inputs", turns.get("turns", []))
        if not turns or "voice_id" not in turns[0]:
            sys.exit("dialogue JSON must be a list of {text, voice_id} objects")
        chars = sum(len(t.get("text", "")) for t in turns)
        if chars > 2000:
            print(f"warning: {chars} characters, ElevenLabs trims above 2000", file=sys.stderr)
        run_elevenlabs_dialogue(turns, a.out, key, a.model or "eleven_v4", stability, a.seed)
        print(f"elevenlabs dialogue: {a.out} ({os.path.getsize(a.out) // 1024} KB, "
              f"{len(turns)} turns, {chars} chars)")
        return

    if not a.script:
        sys.exit("--script is required (or --dialogue for ElevenLabs)")
    text = read_script(a.script)
    if not text:
        sys.exit("script is empty after stripping headings")

    if a.backend == "elevenlabs":
        key = a.key or os.environ.get("ELEVENLABS_API_KEY")
        if not key:
            sys.exit("ElevenLabs needs a key: --key or ELEVENLABS_API_KEY")
        if not a.voice:
            sys.exit("ElevenLabs needs --voice <voice_id> (Voice Lab, not a name)")
        # tags carry the acting, so they stay in; v4 reads them, v2 ignores them
        run_elevenlabs(text, a.out, a.voice, key, a.model or "eleven_v4",
                       stability, a.seed)
    elif a.backend == "google":
        key = a.key or os.environ.get("GOOGLE_API_KEY")
        if not key:
            sys.exit("Google TTS needs a key: --key or GOOGLE_API_KEY")
        plain = text if a.keep_tags else strip_tags(text)
        run_google(plain, a.out, a.voice or "Kore", key,
                   a.model or "gemini-2.5-flash-preview-tts", a.style)
    else:
        plain = text if a.keep_tags else strip_tags(text)
        run_edge_tts(plain, a.out, a.voice or "en-US-GuyNeural", a.rate)

    size = os.path.getsize(a.out)
    if size < 2000:
        sys.exit(f"{a.out} is {size} bytes, that is not audio")
    print(f"{a.backend}: {a.out} ({size // 1024} KB, {len(text.split())} words)")


if __name__ == "__main__":
    main()
