# Blender route

Offline, deterministic, and the only route that keeps the exact same pixels across episodes once the cast and light rig are locked.

## Project layout

```
project/
  cast.json        # characters, locked proportions and palette
  style.json       # palette hex, light mood, lens, caption font
  board/shots.json # one row per narrated sentence
  audio/vo/        # per-shot voice takes
  scenes/          # one .blend per location, linked into the episode file
  out/
```

## Cast DNA (`cast.json`)

Fields that must be explicit per character, because these are what drift:

- `rig`: `R6` or `R15`, picked once per series. R6 reads as classic Roblox (six blocky parts, studs, hard edges); R15 bends more naturally.
- `rig_source`: where the mesh came from (`studio-rig-builder`, an exported avatar, a Creator Store bundle). Never a character assembled from primitives: that is what produces the "looks like Roblox but isn't" failure.
- `accessories`: catalog asset ids for hair, hat, glasses, backpack, plus the clothing ids, so a re-import in episode 4 brings back the same hair.
- `height_studs` (R15 body is about 5 studs, torso 2 studs tall, 1 stud is about 0.28 m)
- `head` scale, `limb_thickness`, `shoulder_width`
- `skin_hex`, `hair_style`, `hair_hex`, `top_hex`, `bottom_hex`, accent colour
- `face` decal path plus eye height and mouth height, so expressions stay put when the mesh changes
- `silhouette_tag`: the one prop or shape that identifies them at thumbnail size

Keep the JSON authoritative for proportions, palette and asset ids, so a re-run reproduces the same character instead of a variant. Build the character by importing the real rig and editing it, not by stacking blocks in a script.

## Rig and animation

- Blocky rigs: each limb parented at its joint (shoulder, hip, neck), no skinning needed. Rotate the parent, not the mesh.
- 4 to 5 second clips, one body action plus one camera move.
- Blockout with stand-in boxes first, render stills, tile into a contact sheet, fix framing, only then texture.
- Sets follow `references/set-building.md`: real assets, five pass detail ladder, shared texture library, shadows on.

## Render

- EEVEE, 1080x1920, 60 fps, H.264, `yuv420p`.
- Raytracing on, ambient occlusion on, shadow maps on the sun. A flat ambient render is the look people mean by "it looks like a game".
- Depth of field on the lens, not in post; a wide aperture separates a close character from a detailed set without extra geometry.
- Light the set with two or three practicals (window glow, street lamp) plus one cool fill; flat ambient is what makes the render read as gameplay instead of film.

```bash
blender -b episode.blend -o //out/frame_#### -F PNG -x 1 -a
```

Render on the Windows box, then assemble the image sequence with ffmpeg on the server.

## Handing assets back to Roblox

If the character or prop also has to exist in Studio, follow the Creator Hub limits:

- FBX: Apply Scalings = FBX Unit Scale, everything else 1.0, Path Mode Copy, Embed Textures, Add Leaf Bones off, Bake Animation off unless exporting a clip.
- glTF/GLB works and needs no scale tricks.
- One animation per exported file.
- 20,000 triangles per mesh maximum, one UV set inside 0 to 1, no zero-thickness geometry, no n-gons.
- R15 avatar bodies: 15 meshes suffixed `_Geo`, facing +Z up +Y, root at origin, at most 4 bone influences per vertex, torso budget 1,750 tris and each limb 1,248.
- Import through Studio's 3D Importer with the matching rig type; verify on an R6/R15 dummy from the Rig Builder before animating.
