#!/usr/bin/env python3
"""Build a burned-in word-level caption track (ASS) for a 9:16 short.

Input JSON: {"cues": [{"text": "in this town", "start": 0.0, "end": 1.2}, ...]}
Times are seconds, floats. One cue per on-screen group (1 to 3 words).

  python3 captions.py cues.json out.ass --color yellow
  ffmpeg -y -i in.mp4 -vf "ass=out.ass" -c:v libx264 -crf 18 -c:a copy out.mp4

Style is fixed to the genre: heavy sans, solid fill, thick black stroke, no box,
no shadow blur, sitting above the platform UI band (bottom 320 px of 1920).
"""
import argparse
import json

W, H = 1080, 1920
NAMED = {"white": "#FFFFFF", "yellow": "#FFD200", "red": "#FF3B30"}


def ass_color(hex_rgb: str, alpha: int = 0) -> str:
    h = hex_rgb.lstrip("#")
    r, g, b = h[0:2], h[2:4], h[4:6]
    return f"&H{alpha:02X}{b}{g}{r}".upper()


def tstamp(t: float) -> str:
    t = max(0.0, t)
    h = int(t // 3600)
    m = int(t % 3600 // 60)
    s = t % 60
    return f"{h}:{m:02d}:{s:05.2f}"


def build(cues, font, size, color, outline, margin_v, fade_ms, uppercase):
    head = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,{font},{size},{ass_color(color)},{ass_color(color)},{ass_color('#000000')},&H64000000,-1,0,0,0,100,100,0,0,1,{outline},0,2,60,60,{margin_v},1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    rows = []
    for c in cues:
        text = str(c["text"]).strip()
        if not text:
            continue
        if uppercase:
            text = text.upper()
        text = text.replace("{", "(").replace("}", ")")
        fx = f"{{\\fad({fade_ms},{fade_ms})}}" if fade_ms else ""
        rows.append(
            f"Dialogue: 0,{tstamp(c['start'])},{tstamp(c['end'])},Cap,,0,0,0,,{fx}{text}"
        )
    return head + "\n".join(rows) + "\n"


def main():
    p = argparse.ArgumentParser()
    p.add_argument("cues")
    p.add_argument("out")
    p.add_argument("--font", default="Archivo Black")
    p.add_argument("--size", type=int, default=96)
    p.add_argument("--color", default="white")
    p.add_argument("--outline", type=float, default=6)
    p.add_argument("--margin-v", type=int, default=420,
                   help="distance from the bottom edge; keep clear of the UI band")
    p.add_argument("--fade-ms", type=int, default=60)
    p.add_argument("--no-uppercase", action="store_true")
    a = p.parse_args()

    color = NAMED.get(a.color.lower(), a.color)
    cues = json.load(open(a.cues, encoding="utf-8"))["cues"]
    cues.sort(key=lambda c: c["start"])
    ass = build(cues, a.font, a.size, color, a.outline, a.margin_v,
                a.fade_ms, not a.no_uppercase)
    open(a.out, "w", encoding="utf-8").write(ass)
    print(f"{len(cues)} cues -> {a.out} ({a.font} {a.size}px {color})")


if __name__ == "__main__":
    main()
