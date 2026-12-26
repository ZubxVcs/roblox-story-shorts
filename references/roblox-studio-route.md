# Roblox Studio route

Authentic look and assets, driven by an agent through Studio's built-in MCP server, captured with OBS.

## Enable the built-in MCP server

Studio ships the server; no extra install:

1. Open a place in Studio, open Assistant.
2. Menu `...` then Manage MCP Servers, turn on "Enable Studio as MCP server".
3. Connect the client: Quick connect supports Claude Code, Codex CLI, Cursor, VS Code, Gemini CLI, Antigravity. On Windows the manual route is `claude mcp add ... cmd.exe /c %LOCALAPPDATA%\Roblox\mcp.bat`.

Once connected the agent can read the data model, write Luau, run code and playtest. Treat every write as a real edit to the user's place: inspect first, change one thing, verify by playtest, and keep a copy of the place file before a long run.

## Assets: use the real catalog

- Characters: Rig Builder R6 or R15 dummy, then dress it with catalog hair, hats, glasses, shirts, pants from the Toolbox or the account inventory. Do not model a lookalike.
- Props and buildings: Toolbox and Creator Store. Check the triangle count first; a prop over about 5k triangles is a render cost with no visual payoff at 9:16.
- Textures: `SurfaceAppearance` on MeshParts (ColorMap, NormalMap, RoughnessMap, MetalnessMap), and the built-in `Enum.Material` values for simple parts. A part with only a `Color` is a blockout, not a set.
- Keep `assets/catalog.json` with asset ids next to the local files so episode 4 imports the same chair.

Buildings follow the detail ladder in `references/set-building.md`: recessed windows with frames and sills, roof overhang, cornice, plinth, steps, at least three silhouette breakers per roofline, lit interiors behind glass, street props. A row of plain boxes is a failed set even in Studio.

## Animation

- Moon Animator 2 (Creator Store) for hand-keyed character motion and camera work; the built-in Animation Editor is enough for simple limb clips.
- One animation asset per shot keeps the board mapping clean: animation name equals shot id.
- R15 rigs animate more naturally; R6 is faster to block and reads more "classic Roblox".

## Cutscene skeleton (Luau)

Use one script that owns a sequence table, so re-timing a shot means editing data, not code:

```lua
local camera = workspace.CurrentCamera
local shots = {
  {anim = "shot01", cam = CFrame.new(0, 8, 20) * CFrame.Angles(0, math.rad(15), 0), hold = 3.5},
  {anim = "shot02", cam = CFrame.new(4, 5, 12) * CFrame.Angles(math.rad(-8), 0, 0), hold = 2.0},
}
for _, s in shots do
  local track = script.Parent.Humanoid.Animator:LoadAnimation(script[s.anim])
  track:Play()
  camera.CameraType = Enum.CameraType.Scriptable
  camera.CFrame = s.cam
  task.wait(s.hold)
end
```

Tween the camera with `TweenService` for moves; hard cuts come from assigning `CFrame` directly.

## Look

Add post effects to `Lighting`: `Atmosphere` for haze, `ColorCorrectionEffect` for the grade, `BloomEffect` for windows and lamps, `DepthOfFieldEffect` for close shots, `SunRaysEffect` for daylight. Use the highest lighting technology the machine allows; a flat look under the wrong technology is the usual cause of "this looks like a game".

Shadows are not optional. Every light that should throw one gets `Shadows = true`, the sun sits low for long shadows, and both the key direction and the colour temperature stay the same across the episode. Turn on `Lighting.EnvironmentDiffuseScale` only as high as the fill needs; ambient light that fills every crevice is what kills the depth you just modelled.

The engine also renders your texture work: if a wall still reads as one flat tone, the material or the `SurfaceAppearance` is missing, not the lighting.

## Capture

1. Hide the core UI before recording, and confirm no selection boxes or plugin panels are visible.
2. OBS, 1080x1920 canvas (crop the Studio viewport to 9:16, do not stretch it), 60 fps, CQP around 18, H.264 or NVENC.
3. Record each shot as its own file named by shot id; re-cutting a 2 minute take is slower than re-recording a 4 second shot.
4. Verify the first and last frame of each clip: a stray cursor or a half-drawn HUD frame makes the clip unusable.

## When to prefer Blender instead

If the shot needs real depth of field, motion blur, reflections, or a camera move through geometry, Studio capture will not deliver it. Record the animation in Studio, then re-render the same blocking in Blender for the final pixels.
