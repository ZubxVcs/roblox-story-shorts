#!/usr/bin/env python3
"""Scaffold an episode folder so every run starts from the same shape.

    python3 scripts/new_project.py ~/projects/town-game --title "The Game"
    python3 scripts/new_project.py ~/projects/town-game --series   # reuses cast.json

Writes cast.json, style.json, board/shots.json, audio/vo/, scenes/, out/ and a
cues.json stub. Existing files are never overwritten, so a second run on a live
project only adds what is missing.
"""
import argparse
import json
import os

CAST = {
    "series": "",
    "locked": False,
    "characters": [
        {
            "id": "narrator",
            "display_name": "",
            "role": "protagonist",
            "rig": "R6",
            "rig_source": "studio-rig-builder",
            "accessories": [
                {"asset_id": 0, "name": "catalog hair", "slot": "hair"}
            ],
            "height_studs": 5.0,
            "head_scale": 1.0,
            "limb_thickness": 0.8,
            "shoulder_width": 2.0,
            "skin_hex": "#F5CD30",
            "hair_style": "blocky",
            "hair_hex": "#3B2A20",
            "top_hex": "#FFFFFF",
            "bottom_hex": "#2B2B2B",
            "accent_hex": "#FF3B30",
            "face": {"decal": "faces/neutral.png", "eye_y": 0.62, "mouth_y": 0.36},
            "silhouette_tag": "one prop or shape that reads at thumbnail size",
        }
    ],
}

STYLE = {
    "series": "",
    "aspect": "1080x1920",
    "fps": 60,
    "palette": ["#0B1026", "#FFD200", "#E23B3B", "#F2EFE6"],
    "light_mood": "night, one warm practical against a cold sky",
    "lens_mm": 35,
    "caption": {"font": "Archivo Black", "colour": "#FFFFFF", "stroke": 6, "margin_v": 420},
    "voice": {"backend": "edge-tts", "voice": "en-US-GuyNeural", "rate": "+8%"},
}

SHOTS = {
    "episode": "",
    "shots": [
        {
            "id": "s01",
            "vo": "In this town, once a year, one kid has to play a game against it.",
            "size": "wide",
            "move": "slow push in",
            "action": "town square at night, bunting, one kid alone",
            "caption": ["in this town", "once a year"],
            "sfx": "wind, distant door"
        }
    ],
}

CUES = {"cues": [{"text": "in this town", "start": 0.2, "end": 1.2}]}


def write(path, data):
    if os.path.exists(path):
        print(f"keep  {path}")
        return
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
        f.write("\n")
    print(f"new   {path}")


def main():
    p = argparse.ArgumentParser()
    p.add_argument("project")
    p.add_argument("--title", default="")
    p.add_argument("--series", action="store_true", help="keep an existing cast.json")
    a = p.parse_args()

    root = os.path.abspath(os.path.expanduser(a.project))
    for sub in ("board", "audio/vo", "scenes", "out", "characters", "faces",
                "assets/textures", "assets/models"):
        os.makedirs(os.path.join(root, sub), exist_ok=True)

    catalog = os.path.join(root, "assets/catalog.json")
    if not os.path.exists(catalog):
        with open(catalog, "w", encoding="utf-8") as f:
            json.dump({"note": "asset id to local file, so re-imports give the same chair",
                       "meshes": [], "textures": [], "accessories": []}, f, indent=2)
            f.write("\n")
        print(f"new   {catalog}")

    if a.title:
        CAST["series"] = a.title
        STYLE["series"] = a.title
        SHOTS["episode"] = a.title

    if a.series and os.path.exists(os.path.join(root, "cast.json")):
        print(f"keep  {root}/cast.json (series mode)"), 
    else:
        write(os.path.join(root, "cast.json"), CAST)
    write(os.path.join(root, "style.json"), STYLE)
    write(os.path.join(root, "board/shots.json"), SHOTS)
    write(os.path.join(root, "board/cues.json"), CUES)
    print(f"\nproject: {root}")


if __name__ == "__main__":
    main()
