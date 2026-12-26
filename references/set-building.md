# Set building: real assets, real detail, real light

A set made of plain boxes with a flat colour reads as a blockout no matter how good the camera or the grade is. That is the single most common complaint about generator-made shorts, and the fix is four habits, in this order: real assets, articulated geometry, real textures, honest light.

## 1. Assets come from Roblox, not from imagination

**Characters.** Use the real thing: the official R6 or R15 rig from Studio's Rig Builder, or an avatar exported from Studio, or a Roblox avatar baked out to FBX/GLB. R6 is the classic blocky look the references use: six parts, studs, hard edges, no bevels. R15 gives more joints for acting but reads less "classic Roblox". Pick one per series and never mix.

**Accessories.** Take them from the Creator Store / Toolbox, or from the account's own inventory. Hair, hats, glasses, backpacks, shirts and pants are catalog assets; import them instead of modelling a lookalike. Record the asset id next to the character in `cast.json`:

```json
{
  "id": "narrator",
  "rig": "R6",
  "rig_source": "studio-rig-builder",
  "accessories": [
    {"asset_id": 1234567, "name": "brown blocky hair", "slot": "hair"},
    {"asset_id": 7654321, "name": "thick glasses", "slot": "face"}
  ]
}
```

Two characters that share a hair mesh look like a family. Characters built separately from primitives look like clip art.

**Props.** Same rule: Toolbox and Creator Store, then check the triangle count before it enters the scene. A 20k triangle streetlamp is fine in Blender and painful in Studio, so prefer props under about 5k triangles and keep the whole set under roughly 150k to 250k triangles.

**Record the source.** `assets/catalog.json` maps every imported mesh or texture to its asset id and local file name, so a re-import in episode 4 gives the same chair, not a similar one.

## 2. The building detail ladder

A building is not one box. Build it in five passes and do not stop at pass one:

1. **Mass.** The bounding box. Blockout only, never in a final frame.
2. **Articulation.** Recess the windows 0.2 to 0.4 stud, add a frame, a sill and a lintel, a door with a frame and a threshold, a roof overhang, a cornice, a plinth at the base, steps, a chimney, a drainpipe.
3. **Silhouette breakup.** Dormers, an awning, a hanging sign, a balcony, a fence, power lines, gutters, a satellite dish. At least three elements must break the roofline, or the street reads as a row of rectangles.
4. **Surface.** Real materials, not viewport colours: brick wall, stone base, shingled roof, painted wood trim, glass. Different families of material on different parts of the same building. Grime at the base, a wet patch under the drainpipe.
5. **Life.** Warm interior rooms behind the glass (a lit room box with a chair silhouette is enough), plus street props: lamps with glow, bins, a bicycle against a wall, crates, posters, tyre marks, cracks, puddles.

Geometry rules that stop the "melted" look:

- Hard edges on hard things. No rounded corners on walls, roofs or kerbs. A bevel of 0.02 to 0.05 with one or two segments catches light without turning the shape soft.
- No n-gons on anything that gets exported. Quads and triangles only.
- Apply scale before texturing, or every texture stretches differently on each object.
- Box or cube projection UVs for tiling textures, then check for seams on the corners that face the camera.
- Nothing flat-coloured except deliberate accents (a sign, a door).

## 3. Textures and materials

Do not paint textures from scratch and do not rely on a colour swatch. Download CC0 PBR sets (albedo, normal, roughness, ambient occlusion) from Poly Haven or ambientCG once, and keep a shared library:

```
assets/
  textures/
    brick_red/      albedo.jpg  normal.jpg  rough.jpg  ao.jpg
    wood_planks/
    stone_wall/
    roof_shingle/
    asphalt/
    plaster/
  catalog.json
```

Rules that make a texture library pay off:

- One texel density for the whole set. Decide the tile's real size in studs (a brick tile is about 2 m, a plank about 1 m) and set the UV scale from the object's size, not by eye.
- One material per surface family, shared across buildings. A red brick wall in episode 1 and the same red brick wall in episode 5 use the same texture and the same scale.
- 1K to 2K maps are enough. 4K textures cost memory and render time and do not show at 1080p vertical once the camera moves.
- Roughness does most of the work. Barely-varied roughness is what makes CG look plastic, so keep the rough map and do not flatten it.
- In Blender: Principled BSDF with the albedo into base colour, the normal through a normal map node, roughness from the rough map. Check with the material preview before adding lights.
- In Studio: MeshParts with `SurfaceAppearance` (ColorMap, NormalMap, RoughnessMap, MetalnessMap); built-in `Enum.Material` values for simple parts.

## 4. Light and shadow

Detail is invisible without light that separates planes.

- Three sources minimum: a key (low sun or moon at a 15 to 30 degree angle for long shadows), a cool fill from the sky, and a practical at each light the scene claims to have (window, lamp, sign).
- Every light casts shadows. A light without a shadow is what flattens a wall.
- Contact darkening: ambient occlusion on, or a short-range AO pass mixed into the base colour, so corners and the base of every wall sit on the ground instead of floating.
- Depth separation: fog or atmosphere, then bloom on the emitters, then the grade. In that order, because fog in post looks like a filter.
- One key direction for the whole episode. Shadows that disagree between shots read as a set built by two people.
- Night shots want small bright practicals against a dark sky; day shots want one hard sun and readable shadow edges.
- Blender: EEVEE with raytracing enabled, shadow maps on the sun, AO on, film transparent off. Studio: `Lighting.Technology` at Future, Atmosphere, Bloom, ColorCorrection, DepthOfField for close shots, SunRays for daylight.

## 5. Gates before the set leaves blockout

1. Thumbnail test at 200 px wide: does it read as a street, not as boxes?
2. Any surface still flat-coloured that should have a material? Fix it or it is a blockout.
3. At least three silhouette elements above the roofline per building.
4. Every window either lit or reflecting something. A dead black rectangle is a hole.
5. Shadow direction consistent across all shots in the episode.
6. At 100% zoom: no stretched texels, no obvious tiling seam facing camera, no perspective skew from unapplied scale.
7. Interior visible behind glass where the script says someone is inside.

If any gate fails, the shot is still a blockout. Do not caption it, do not grade it, do not render it at 60 fps.
